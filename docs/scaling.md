---
title: Scaling
description: "Choose how many handlers to run, split Discord gateway shards across machines, and deploy Redis workers independently."
parent: When you need more
nav_order: 4
---

# Scaling

`discord.run` is enough for most bots, up to many thousands of servers. It opens as many connections as Discord recommends, keeps what it must remember in memory, and calls your function for several events at once.

You can scale the gateway and your handlers independently. If slow database calls make commands queue up, [run more handlers](#many-events-at-once). If one machine is doing too much gateway work, [divide the shards](#several-processes). If you want to deploy handlers while the gateway stays connected, [use Redis workers](#events-for-workers). The [scaled example](https://github.com/infinitytmbots/discord.blood/tree/main/examples/scaled) runs one bot in all of these forms.

## Shards

Each shard opens a gateway connection for a subset of servers. Discord assigns servers by ID and sends direct messages to shard 0.

`Shards.Auto` is the default. At startup, the client asks Discord for its recommended shard count, checks the session start budget and schedules logins within Discord's concurrency limit. Use `Shards.Count(n)` to set a specific count. The count stays fixed until restart.

The client rejects configurations above 200 shards per process, or above 240 shards and handlers together. Split larger configurations across [several processes](#several-processes) with `Shards.Range`. How much traffic a process can handle depends on event volume, cache settings and the work each handler does.

## Many events at once

`discord.run` handles up to 32 events at once. `Options.concurrency` changes that.

- Events **start** in the order in which they arrive on each shard. They can **end** in any order, so two messages from one channel can be handled at the same time.
- With `concurrency: 1`, each waits for the one before it.
- If all handlers are busy, events wait, and commands too. Discord drops a command after three seconds without an answer. Call `ctx.defer_reply()?` before slow work, and raise the number if handlers mostly wait for something.

A handler takes a thread for as long as your function runs. Blood gives a process about 256 of them. In a test with small messages, a bot with 32 handlers used 36 MB of memory, and one with 128 used 93 MB.

## Several processes

For a bot with 16 shards, one process can run shards 0–7 and another can run 8–15. Give both the same `total` and assign each shard to exactly one process. These are the options for the second process.

```rust
fn part_two() -> discord.Options {
    discord.Options { intents: [.Guilds], shards: .Range { first: 8, count: 8, total: 16 } }
}
```

Both processes use the same bot token. Give them a shared store to coordinate session starts, REST request counts and rate-limit pauses. With the [`discord.redis` package](reference/discord-redis.html), replace `discord.Live` with the following providers. Use a Redis address reachable from every process: `provide { discord.Host, discord.redis.Live(url) }`.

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

## Events for workers

Keep the gateway connections open while you roll out new commands or add workers. One process holds the connections and passes every event into a Redis stream. Workers in the same group share the events among themselves, and answer through Discord's API. This needs the [`discord.redis`](reference/discord-redis.html) package. Add it to your [`package.blood`](setup.html#2-make-a-project):

```rust
Dep {
    name: "discord.redis"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.2.0", path: "redis" }
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
```

It needs one more grant:

```rust
Grant { via: ["discord.redis", "redis"], caps: [.Clock, .Fs, .Net, .Random] }
```

### Gateway process

With `raw: true`, the client passes events on without reading them.

```rust
/// Keeps the connection to the gateway, and passes events on to the workers.
fn gateway(url: str) needs { discord.Io, discord.redis.Io, std.sys.Env } fails { discord.Error } {
    let client = discord.Client.new(discord.token_from_env()?, discord.Options { raw: true })?
    defer client.close()
    let events = discord.redis.Publisher.new(url)
    defer events.close()
    events.forward(client)?
}
```

If Redis can't be reached, this waits for it, up to a minute for each event. The connection to Discord stays open meanwhile. An event that is given up is named on standard error.

### Worker process

The client in a worker never connects. The handler is the same as in one process.

```rust
/// Handles events. There can be many of these, each with a name of its own.
fn worker(url: str, name: str) needs { discord.Io, discord.redis.Io, std.sys.Env } fails { discord.Error } {
    let client = discord.Client.new(discord.token_from_env()?, discord.Options {})?
    defer client.close()
    let events = discord.redis.Subscriber.new(url, name)
    defer events.close()
    events.work(client) { ctx, command => try on_command(ctx, command) }?
}
```

- Provide `discord.redis.Live(url)` in both, so that they share rate limits and cooldowns.
- Give each worker a unique name. Use one stream per bot, and restrict Redis access to its keys.
- An event is acknowledged when your function has returned, also if it failed. If a worker crashes before that, another one gets the event after `retry_after_ms`, 30 seconds by default, up to three times in total. Choose a time longer than your slowest handler.
- A command, click or form is only handled once, even if it arrives twice. Other events can come twice after a crash or a broken connection, so make writes idempotent.
- `max_open` bounds unacknowledged work per subscriber. `dropped()` counts deliveries that were given up.
- The stream keeps about 10,000 events by default. Workers that fall further behind miss some.
- Give workers and gateway processes the same `intents` and `cache` settings, so that workers can read what the gateway has cached.
- `wait_for`, `fetch_members` and `set_presence` need the connection, so they don't work in a worker.

`Subscriber.next`, `ack` and `retry` do the same step by step.

## A proxy for requests

The shared store coordinates per-second counts, global pauses and route cooldowns. In-flight reservations and learned bucket aliases stay local.

If other programs use the same token, you can route requests through a proxy such as [nirn-proxy](https://github.com/germanoeich/nirn-proxy). Set `rest: discord.rest.Config { api_url: "http://localhost:8080/api/v10" }`. Plain HTTP requires [`discord.rest.ProxyHost`](reference/discord-rest.html#proxyhost) and sends the token unencrypted. Keep the proxy on the same machine or a private network.

## The cache

Choose which records the client updates from gateway events with `Options.cache`. The default selects guilds and channels. Enable the corresponding [intents](events.html) to receive those events.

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

Next: [Commands over HTTP](http-interactions.html)
