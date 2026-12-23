---
title: Scaling
description: "Choose how many handlers to run, split Discord gateway shards across machines, and deploy Redis workers independently."
nav_order: 6
---

# Scaling

Start with `discord.Live` and `client.run`, as in the [ping bot](index.html#first-program). The client runs each shard in its own task, keeps state in memory and passes typed events to one handler.

You can scale the gateway and your handlers independently. If a slow database call makes commands queue up, [run more handlers](#handle-several-events-at-once). If one machine is doing too much gateway work, [divide the shards](#several-processes). If you want to deploy handlers while the gateway stays connected, [use Redis workers](#events-for-other-processes).

## Shards

Each shard opens a gateway connection for a subset of servers. Discord assigns servers by ID and sends direct messages to shard 0.

`Shards.Auto` is the default. At startup, the client asks Discord for its recommended shard count, checks the session start budget and schedules logins within Discord's concurrency limit. Use `Shards.Count(n)` to set a specific count. The count stays fixed until restart.

The client rejects configurations above 200 shards per process. Split larger configurations across [several processes](#several-processes) with `Shards.Range`. How much traffic a process can handle depends on event volume, cache settings and the work each handler does.

## Handle several events at once

`client.run` handles events in order. To process independent events concurrently, run `client.connect()` in one task and let several tasks pull from `client.next_event()`. Each calls the same `handle(client, event)` function as the starter bot.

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

This example limits concurrency to eight handlers. Two messages from one channel can finish out of order. If order matters, serialize work for that channel. For a slow slash command, [defer the reply](commands.html#answer-in-time) before starting the work.

## Several processes

For a bot with 16 shards, one process can run shards 0–7 and another can run 8–15. Give both the same `total` and assign each shard to exactly one process. These are the options for the second process.

```rust
fn part_two() -> discord.ClientOptions {
    discord.ClientOptions { intents: [.Guilds], shards: .Range { first: 8, count: 8, total: 16 } }
}
```

Both processes use the same bot token. Give them a shared store to coordinate session starts, REST request counts and rate-limit pauses. With the optional [`discord.redis` package](reference/discord-redis.html), replace `discord.Live` with the following providers. Use a Redis address reachable from every process.

```rust
provide { discord.Host, discord.redis.Live("redis://localhost:6379") } { .. }
```

If Redis becomes unavailable, REST clients continue enforcing their local limits. Shards wait up to a minute for the store to recover. If they still can't reserve a session start, the login fails with `Error.Store`.

## Event queues

When handlers fall behind, shards pause reads and keep sending scheduled heartbeats. They resume checking acknowledgments when reads continue.

| Buffer | Limit |
|---|---|
| Shared event queue | 1,024 events |
| Extra events held by a shard while collectors are active | 4,096 events per shard |
| Queued uncompressed frames | Reads pause at about 64 MiB across the client. In-flight frames and decoded objects take additional memory. |
| Collector history | Up to 10,000 events or about 64 MiB. A slow collector can miss older events. |

Use `ignore_events: ["TYPING_START"]` to skip unwanted dispatches before decoding. Skipped events also bypass collectors and caches. `READY`, `RESUMED`, `GUILD_CREATE` and `GUILD_DELETE` always pass through.

Check the boolean result of gateway commands such as `set_presence` and `request_guild_members`. A full queue, invalid member request, oversized command or shard owned by another process can return `false` while the rest of the bot continues running.

## Resume after a restart

With `resume_after_restart: true` and a persistent store, the client restores the bot identity and guild IDs and tries to resume the gateway session. Discord can require a fresh session. After a clean `stop()`, drain queued events with `next_event()` until it returns `.None`.

The saved sequence advances when the client receives an event. Your handler may still be processing it. A crash, outage or failed publish can lose or repeat events. Use the interaction or message ID to make writes idempotent.

## Events for other processes

Keep the gateway connections open while you roll out new commands or add workers. Gateway processes publish events to a Redis stream. Workers in the same consumer group divide the events among themselves and reply through REST.

### Gateway process

Set `raw: true` in `ClientOptions` to receive each dispatch as a name and JSON payload. Use one stream per bot and restrict Redis access to its keys. This example logs publish failures and moves on, so monitor the logs for gaps.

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

### Worker process

Create a client with the same token, but leave the gateway connection to the publisher. The worker decodes the event, calls your handler and acknowledges a successful delivery. If a request may already have succeeded, [check the outcome](errors.html) before retrying it.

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

- By default, an event becomes eligible for redelivery after 30 seconds without an acknowledgment. The limit is three attempts in total.
- Give each worker a unique name. `retry(delivery)` releases the local claim. A worker can reclaim that delivery after the idle timeout. Choose a timeout longer than the slowest handler.
- `max_open` bounds unacknowledged work per subscriber. `dropped()` counts exhausted deliveries retired by that subscriber. Save failed work separately if it must survive the retry limit.
- The publisher retains about 10,000 events by default. Workers that fall further behind can miss events.
- Give workers and gateway processes the same store, `intents` and `cache` settings so workers can read entries populated by the gateway.
- Keep `wait_for`, `fetch_members` and `set_presence` in a gateway process. They require an active connection.

## A proxy for requests

The shared store coordinates per-second counts, global pauses and route cooldowns. In-flight reservations and learned bucket aliases stay local. Use the same `rest.egress` across bots sharing a public IP.

If other programs use the same token, you can route requests through a proxy such as [nirn-proxy](https://github.com/germanoeich/nirn-proxy). Set `rest: discord.rest.Config { api_url: "http://localhost:8080/api/v10" }`. Plain HTTP requires [`discord.rest.ProxyHost`](reference/discord-rest.html#proxyhost) and sends the token unencrypted. Keep the proxy on the same machine or a private network.

## The cache

Choose which records the client updates from gateway events with `ClientOptions.cache`. The default selects guilds and channels. Enable the corresponding [intents](messages.html#intents) to receive those events.

| `cache` | Read it with | Needs the intent |
|---|---|---|
| `.Guilds` | `client.guild(id)`, with roles and emojis | `Guilds` |
| `.Channels` | `client.channel(id)` | `Guilds` |
| `.Members` | `client.member(guild, user)` | `GuildMembers` |
| `.Messages` | `client.message(channel, id)`, for an hour | those for the messages |
| `.VoiceStates` | `client.voice_state(guild, user)` | `GuildVoiceStates` |
| `.Presences` | `client.presence(guild, user)` | `GuildPresences` |

On a cache miss, the client queries Discord for the record. Presences are the exception and return `.None` on a miss. `client.guild_ids()` lists the servers on this process's shards even with caching disabled.

`fetch_members` returns matching chunks directly to the caller. They still update enabled caches and reach active collectors. They do not occupy the handler’s event queue, so a large response can complete while a handler waits. The returned vector takes memory proportional to the number of members. For individual `GuildMembersChunk` events in the main loop, use `client.request_guild_members` and check its boolean return value.

Guild removal invalidates older child entries. Temporary unavailability preserves membership. Synchronize worker clocks because expiry markers use wall time. Never authorize sensitive actions from the cache. Large guilds and member chunks are written in batches of 128 on a separate Redis connection.

The in-memory cache uses at most 64 MB, or 100,000 entries, and drops what was used least recently. To change that, provide `discord.store.Bounded(discord.store.Config { max_bytes: .. })` with `discord.Host` instead of `discord.Live`. `cache: []` turns it off.

## Your own store

Implement the seven operations of [`discord.store.Store`](reference/discord-store.html) to use another database. The basic operations are `get`, `set` and `delete`. Use `set_many` for independent cache writes. Make `set_if_absent`, `increment` and `increment_from` atomic across processes. The last one increments from the larger of the saved count and Discord’s reported count, preserving the original expiry.
