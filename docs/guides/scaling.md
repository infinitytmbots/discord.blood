---
title: Scaling
seo_title: Sharding, caching and Redis in Blood
description: "What a Discord bot in Blood keeps in memory, how many events it handles at once, and how to run it in several processes or with Redis."
parent: When you need more
nav_order: 6
redirect_from: /scaling.html
---

# Scaling

`discord.cli.run` is enough for most bots. Read on in one of these cases:

| | |
|---|---|
| The bot asks Discord for the same servers or members again and again | [Keep them in the cache](#the-cache) |
| The log says that events waited for a handler | [Handle more at once](#many-events-at-once) |
| One machine isn't enough for the connections | [Divide the shards](#several-processes) |
| You want to change commands without the bot going offline | [Workers behind Redis](#events-for-workers) |

The [scaled example](https://github.com/infinitytmbots/discord.blood/tree/main/examples/scaled) runs one bot in all of these forms.

## The cache

`ctx.client.guild(id)`, `ctx.client.member(guild, user)` and the like ask Discord each time, unless you enable the cache, which is filled from gateway events. Choose the kinds with `cache` in the options. By default, the bot keeps nothing.

| `cache` | Read it with | Needs the intent |
|---|---|---|
| `.Guilds` | `client.guild(id)`, with roles, emojis and stickers | `Guilds`, and `GuildExpressions` for emojis and stickers |
| `.Channels` | `client.channel(id)`, and `client.channels(guild)` for all channels of a server | `Guilds` |
| `.Members` | `client.member(guild, user)` | `GuildMembers` |
| `.Messages` | `client.message(channel, id)` | those for the messages |
| `.VoiceStates` | `client.voice_state(guild, user)`, and `client.voice_states(guild)` for everybody in voice | `GuildVoiceStates` |
| `.Presences` | `client.presence(guild, user)` | `GuildPresences` |

- The library asks for these intents, unless you [choose them yourself](events.html#all-events-or-your-own-choice).
- What isn't in the cache comes from Discord, except for presences and `voice_states`: Discord has no request for them.
- [`ctx.before()`](events.html#the-state-before-a-change) also needs the cache.
- Entries stay for a day after their last change, messages for an hour, and voice states for 30 days.
- Archived threads aren't kept. `client.channel(id)` asks Discord for them.
- `last_message_id` of a cached channel is from when Discord last sent the channel, because new messages don't change it. For the newest message, use `ctx.api().get_messages(channel, limit: 1)`.
- The cache can be stale. Don't base authorization for destructive actions on it alone.

### Who is in voice

`voice_states` is `.None` if the cache doesn't know, for example before Discord has sent the server. An empty list means that nobody is in voice:

```rust
/// How many people are in a voice channel. `.None` if the cache doesn't know.
fn count_in(ctx: discord.Context, guild: discord.GuildId, channel: discord.ChannelId) -> Option<u64>
    needs { discord.Io } {
    let all = ctx.client.voice_states(guild)?
    .Some(all.filter({ v => v.channel_id == .Some(channel) }).len())
}
```

For the channel that the bot itself is in, [`discord.voice.status(guild)`](voice.html) is enough.

### How much it takes

The cache in memory is compressed. It holds up to 64 MB or 100,000 entries, and drops what was used least recently. For another limit, provide `discord.store.Bounded(discord.store.Config { max_bytes: .. })` and `discord.Host` in place of `discord.Live`.

### What to keep of each kind

`cache_rules` leaves out parts, and says how long entries stay:

```rust
fn lean_cache() -> discord.Options {
    discord.Options {
        cache: [.Guilds, .Channels, .Messages]
        cache_rules: [
            .Guilds { without: [.Emojis, .Stickers] },
            .Channels { only: [.Name, .ParentId] },
            .Messages { keep_ms: .Some(600_000) },
        ]
    }
}
```

What you leave out looks as if Discord hadn't sent it: here, `client.guild(id)?.emojis` is empty, although the server has emojis. So leave out only what your bot never reads.

### Deciding about each item

A `discord.CacheFilter` is asked about everything that would go into the cache:

```rust
/// Keeps voice channels, and nothing about bots.
layer OnlyVoice: discord.CacheFilter {
    fn keeps(item: discord.CacheItem) -> bool {
        match item {
            .Channel(channel) => channel.kind is .GuildVoice,
            .Member { member, .. } => if member.user is .Some(user) { !user.bot } else { true },
            _ => true,
        }
    }
}
```

Provide it in `main`, inside the braces after `provide { discord.Live, .. }`:

```rust
provide { OnlyVoice } {
    discord.cli.run(lean_cache()) { ctx, event => try on_event(ctx, event) }
}
```


## Many events at once

The bot handles up to 32 events at once. If all 32 places are taken, the others wait, commands included, and Discord gives up on a command after three seconds. The log then says `/order waited 1200 ms for a handler`.

- If your functions mostly wait, such as for a database, raise `concurrency` in the options. Shards and places together can be 240, because each takes a thread.
- Use [buttons and forms](components.html) for questions, not `wait_for`, which keeps its place while it waits.

## A log of your own

What the bot prints goes through `discord.Observer`. To send it somewhere else, write an observer of your own:

```rust
layer Noted: discord.Observer needs { std.sys.Stdio } {
    fn observe(notice: discord.Notice) { std.sys.Stdio.eprintln("noticed: $notice") }
}
```

In `main`, put `provide { Noted } { .. }` inside the braces after `provide { discord.Live, .. }`, around `discord.cli.run`. It then takes the place of the one that prints. [All notices](../docs/discord.html#notice)

## Shards

A *shard* is one connection to Discord, which gets the events of some of the bot's servers. Direct messages go to the first one.

By default, the bot asks Discord how many it should have, and opens them all in one process, which can have up to 200. In the options, that is `shards: .Auto`. `.Count(n)` sets a number, which then stays.

### Growing

Discord allows 2,500 servers on a shard. With `.Auto`, the bot asks every 8 hours whether it needs more. When its shards are about 80% full, it connects a new, larger set next to the old one. Once all are ready, they take over. If one of them fails, the old ones stay.

- An event that arrives during the switch can be missed or come twice.
- From about 70 shards, a process hasn't enough threads for both sets. The old ones then stop first, and the bot misses what happens until the new ones are connected.

`reshard` in the options changes when this happens. `check_every_ms: 0` turns it off:

```rust
fn grow_early() -> discord.Options {
    discord.Options { reshard: discord.Reshard { check_every_ms: 3_600_000, at_percent: 60 } }
}
```

## Several processes

If one process isn't enough, each can run a part of the shards. For a bot with 16 shards, one process runs 0 to 7. These are the options of the second one:

```rust
fn part_two() -> discord.Options {
    discord.Options { intents: .Only([.Guilds]), shards: .Range { first: 8, count: 8, total: 16 } }
}
```

- All processes have the same token and the same `total`, and each shard runs in exactly one of them.
- They need a store that they share, to keep to Discord's limits together. With [`discord.redis`](../docs/discord-redis.html), write `discord.Host, discord.redis.Live(url)` in place of `discord.Live` in `main`. [Below](#events-for-workers) is what to add to `package.blood`.
- Give all of them the same `cache` and `cache_rules`, and keep their clocks right.
- Only one of them should [register the commands](registering.html).
- They can't grow while they run. The log says when it is time. Then restart all with a larger `total`.

If Redis fails, the bot goes on, and each process keeps to the limits for its own requests. Only a new login waits for Redis, and fails after a minute.

## Events for workers

Here, one process keeps the connection to Discord and passes every event on through Redis. Other processes, the *workers*, take the events, run your functions and answer. You can restart or add workers while the bot stays online.

Add two packages to `deps` in your [`package.blood`](setup.html#2-make-a-project):

```rust
Dep {
    name: "discord.brokers"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.7.1", path: "brokers" }
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
Dep {
    name: "discord.redis"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.7.1", path: "redis" }
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
```

They need one more grant:

```rust
Grant { source: .Blood, via: ["discord.redis", "redis"], caps: [.Clock, .Fs, .Net, .Random] }
```

In `main`, both kinds of process get the same layers in place of `discord.Live`: `discord.Host, discord.redis.Live(url), discord.redis.Broker(options)`, with `discord.brokers.Options { url: url.clone() }` as the options. `Live` is what they share, and `Broker` carries the events.

### Gateway process

```rust
/// Keeps the connection to the gateway, and passes events on to the workers.
fn gateway() needs { discord.Io, discord.brokers.Broker, std.sys.Env } fails { discord.Error } {
    let client = discord.Client.new(discord.cli.token()?, discord.Options { raw: true })?
    defer client.close()
    discord.brokers.forward(client)?
}
```

If Redis can't be reached, this tries for up to a minute, and then drops the events that it was sending. This process can't see which events the workers handle, so choose the intents yourself, with `intents: .Only([..])`.

### Worker process

A worker never connects to Discord's gateway. `on_event` is the same as in one process:

```rust
/// Handles events. There can be many of these.
fn worker() needs { discord.Io, discord.brokers.Broker, std.sys.Env } fails { discord.Error } {
    let client = discord.Client.new(discord.cli.token()?, discord.Options {})?
    defer client.close()
    discord.brokers.work(client) { ctx, event => try on_event(ctx, event) }?
}
```

- Give both kinds of process the same `cache` and `intents`.
- If several bots share a Redis, each needs a `prefix` of its own in the options.
- `wait_for`, `fetch_members`, `set_presence` and `ctx.before()` don't work in a worker.
- About 10,000 events are kept. Workers that fall further behind miss some.
- Whoever can write to this Redis can send your bot commands. Let only the bot use it.

The processes can also [send each other messages and questions](brokers.html), such as how many servers each one has.

### When a worker crashes

An event is done when your function has returned, also if it failed. If a worker crashes before that, another one gets the event after 30 seconds, up to three times in all. `retry_after_ms` in the options changes the time. It must be longer than your slowest function takes.

| The first worker crashed | A message or other event | A command, click or form |
|---|---|---|
| before your function ran | is handled by the next worker | stays unanswered, because Discord takes only one first answer |
| after your function wrote something | is handled again, so the write happens twice | isn't handled again |
| after your function returned | is handled again, if Redis hadn't heard of it yet | isn't handled again |

An event can also come twice without a crash. So make sure that nothing bad happens if a function runs twice for it: for example, save things under the id of the message.

## Resuming after a restart

With `resume_after_restart: true` and a store that outlives the program, such as Redis, the bot asks Discord for the events that it missed during a short restart. Discord can refuse, and then it starts anew. Events that were waiting when the program stopped can be lost, and some can come twice.

## A proxy for requests

If other programs use the same token, they can share a proxy that keeps to the limits for all of them, such as [nirn-proxy](https://github.com/germanoeich/nirn-proxy). Write `rest: discord.rest.Config { api_url: "http://localhost:8080/api/v10" }` into the options. For an address without `https`, also provide [`discord.rest.ProxyHost`](../docs/discord-rest.html#proxyhost). The token goes to the proxy unencrypted then, so keep it on the same machine or in a private network.

## Your own store

To use another database in place of Redis, write a layer for [`discord.store.Store`](../docs/discord-store.html). `set_if_absent` and `increment` must be atomic, because several processes call them at the same time.

Next: [Messages between processes](brokers.html)
