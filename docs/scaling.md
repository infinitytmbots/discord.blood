---
title: Scaling
description: "Run a large Discord bot in Blood: what shards are, how to handle many events at once, several processes with Redis, workers, and the cache."
nav_order: 6
---

# Scaling

## Shards in simple words

A bot in 10,000 servers gets a lot of events. Discord doesn't send them all through one connection. It splits the servers into groups, and wants one connection for each. Such a connection is a **shard**.

- Which group a server is in follows from its id, so nobody has to keep a list.
- Direct messages always go to shard 0.
- Shards log in slowly, by default one every five seconds. Discord allows large bots more at once.

The client takes care of all that. `Shards.Auto` asks Discord how many shards it recommends, and runs them in one process. Each has a task of its own, so they don't slow each other down.

One process can run 200 shards, which is enough for 200,000 servers and more. Beyond that, use [several](#several-processes).

## Handle several events at once

`client.run` handles one event after the other. Shards stay connected meanwhile, but the events wait. To use several tasks, take the loop into your own hands:

```rust
fn run_wide(client: discord.Client) needs { discord.Io, std.sys.Stdio } fails { discord.model.Error } {
    let ended: Result<(), discord.model.Error> = scope {
        let shards = fork { client.connect()? }
        std.tasks.for_n_unordered(8, 8) { _ => work(client) }
        shards.join()
    }
    if ended is .Err(e) { fail e.clone() }
}

fn work(client: discord.Client) needs { discord.Io, std.sys.Stdio } {
    while client.next_event() is .Some(event) {
        if (try handle(client, event)) is .Err(e) { std.sys.Stdio.eprintln("$e") }
    }
}
```

Eight events are then handled at the same time, so two messages of one channel can overtake each other.

## Several processes

Give each process a part of the shards, with the same `total` everywhere:

```rust
fn part_two() -> discord.ClientOptions {
    discord.ClientOptions { intents: [.Guilds], shards: .Range { first: 8, count: 8, total: 16 } }
}
```

They share one bot, so they must agree on who logs in next, how many requests they send per second together, and which limits are used up. Provide a store that all of them reach:

```rust
provide { discord.Host, discord.redis.Live("redis://localhost:6379") } { .. }
```

`discord.redis` is a package of its own, in the folder `redis`. Bots that don't need it don't get it.

If Redis fails, requests continue with what each process knows. Logging in waits, and gives up after a minute, because too many logins make Discord reset the token.

## Resume after a restart

With `resume_after_restart: true` and a persistent store the client tries to continue the gateway session, including the bot identity and guild IDs. Discord can require a fresh session. A clean `stop()` keeps already queued events available to `next_event()`. Drain until it returns `.None`. The saved sequence tracks receipt, so a crash, outage or failed publish can lose or repeat events. Use the interaction or message ID to make writes idempotent.

The main channel holds 1,024 events. A shard can buffer up to 4,096 more while collectors are active. Shards pause reads around 64 MiB of queued uncompressed frames across the client. In-flight frames and decoded objects use additional memory. Collectors have a separate rolling log of up to 10,000 events or about 64 MiB. A slow collector can miss old events. During backpressure the shard keeps sending scheduled heartbeats. It resumes checking acknowledgments when it reads again.

Use `ignore_events: ["TYPING_START"]` to skip unneeded dispatches before decoding. Skipped dispatches also bypass collectors and caches. READY, RESUMED, GUILD_CREATE and GUILD_DELETE still run. Commands such as `set_presence` and `request_guild_members` return false when rejected. A full queue, invalid member request, oversized command or nonlocal shard leaves the rest of the bot running.

## Events for other processes

Restarting a bot with many shards takes a while, because Discord lets them log in slowly. If you deploy often, split the bot: one process keeps the connection, and workers handle the events. Workers can come and go.

Use one stream per bot and restrict Redis access to its keys. Both processes below use the same example application ID. The publisher uses `raw: true`. It logs publish failures and moves on, so the stream can have gaps. Monitor these failures.

```rust
fn forward(events: discord.redis.Publisher, event: discord.model.Event) needs { discord.redis.Io, std.sys.Stdio } {
    if event is .Other { name, json } {
        if (try events.publish(name, json)) is .Err(e) { std.sys.Stdio.eprintln("$e") }
    }
}
```

```rust
let events = discord.redis.Publisher.new(url, "discord:123:events")
defer events.close()
client.run { event => forward(events, event) }?
```

The worker uses REST without a gateway connection. It acknowledges successes and releases failed jobs for redelivery. For non-idempotent actions, reconcile uncertain outcomes before retrying.

```rust
fn handle_next(events: discord.redis.Subscriber, client: discord.Client) needs { discord.Io, discord.redis.Io, std.sys.Stdio } fails { discord.store.Error } {
    let delivery = events.next(5000)? ?? return
    let event = discord.model.Event.from_json(delivery.name, std.bytes.of_str(delivery.json))
    match (try handle(client, event)) {
        .Ok(_) => events.ack(delivery)?,
        .Err(e) => {
            std.sys.Stdio.eprintln("$e")
            events.retry(delivery)
        },
    }
}
```

```rust
let events = discord.redis.Subscriber.new(url, "worker-1", discord.redis.SubscriberOptions { stream: "discord:123:events" })
defer events.close()
while true { handle_next(events, client)? }
```

- Each event goes to one worker of a group. If a worker doesn't `ack` it within 30 seconds, another one gets it, up to three times. So an event can come twice.
- Give each worker a unique name. `retry(delivery)` releases the local claim. A worker can reclaim that delivery after the idle timeout. Choose a timeout longer than the slowest handler.
- `max_open` bounds unacknowledged work per subscriber. `dropped()` counts exhausted deliveries retired by that subscriber. Save failed work separately if it must survive the retry limit.
- The stream keeps about the last 10,000 events. If the workers fall further behind, they miss some.
- With the same store, `intents` and `cache` in all of them, workers can read what the first process keeps in the cache.
- `wait_for`, `fetch_members` and `set_presence` need the connection, so they don't work in a worker.

## A proxy for requests

Processes sharing a store coordinate logins, per-second counts, global pauses, route cooldowns and depleted routes. In-flight reservations and learned bucket aliases stay local. Use the same `rest.egress` across bots sharing a public IP. When the store fails, each client enforces only its local limits. If yours isn't the only program that uses the token, you can put a proxy such as [nirn-proxy](https://github.com/germanoeich/nirn-proxy) in front of Discord, and set `rest: discord.rest.Config { api_url: "http://localhost:8080/api/v10" }`. For an address with `http://`, provide `discord.rest.ProxyHost`: see the [reference](reference/discord-rest.html#proxyhost). The token then travels unencrypted, so the proxy must be on the same machine or in a private network.

## The cache

The client keeps what the option `cache` lists, and events keep it current:

| `cache` | Read it with | Needs the intent |
|---|---|---|
| `.Guilds`, on from the start | `client.guild(id)`, with roles and emojis | `Guilds` |
| `.Channels`, on from the start | `client.channel(id)` | `Guilds` |
| `.Members` | `client.member(guild, user)` | `GuildMembers` |
| `.Messages` | `client.message(channel, id)`, for an hour | those for the messages |
| `.VoiceStates` | `client.voice_state(guild, user)` | `GuildVoiceStates` |
| `.Presences` | `client.presence(guild, user)` | `GuildPresences` |

What isn't there is asked for, except for presences. `client.guild_ids()` always works. `client.fetch_members(guild)` gets everyone, or those you name.

`fetch_members` returns matching chunks directly to the caller. They still update enabled caches and reach active collectors. They do not occupy the handler’s event queue, so a large response can complete while a handler waits. The returned vector takes memory proportional to the number of members. For individual `GuildMembersChunk` events in the main loop, use `client.request_guild_members` and check its boolean return value.

Guild removal invalidates older child entries. Temporary unavailability preserves membership. Synchronize worker clocks because expiry markers use wall time. Never authorize sensitive actions from the cache. Large guilds and member chunks are written in batches of 128 on a separate Redis connection.

The in-memory cache uses at most 64 MB, or 100,000 entries, and drops what was used least recently. To change that, provide `discord.store.Bounded(discord.store.Config { max_bytes: .. })` with `discord.Host` instead of `discord.Live`. `cache: []` turns it off.

## Your own store

Implement the seven operations of [`discord.store.Store`](reference/discord-store.html) to use another database. The basic operations are `get`, `set` and `delete`. Use `set_many` for independent cache writes. Make `set_if_absent`, `increment` and `increment_from` atomic across processes. The last one increments from the larger of the saved count and Discord’s reported count, preserving the original expiry.
