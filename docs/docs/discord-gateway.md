---
title: discord.gateway
description: "Reference for discord.gateway in Blood: one gateway shard with login, heartbeats and resuming."
nav_order: 4
nav_exclude: true
redirect_from: /reference/discord-gateway.html
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord.gateway

Guide: [The parts alone](../guides/parts.html)

Discord's gateway.

- [`Shard`](#shard) is one connection that reports events, and repairs itself.
- [`FakeGateway`](#fakegateway) stands in for Discord in tests.

Most bots use the `discord` package, whose client runs the shards.

**Contents:** [`FakeGateway`](#fakegateway), [`Fault`](#fault), [`MAX_COMMAND`](#max_command), [`Io`](#io), [`GATEWAY_URL`](#gateway_url), [`Config`](#config), [`Shard`](#shard), [`MemberRequest`](#memberrequest), [`MAX_WAITING`](#max_waiting)
{: .contents }

<h2 id="fakegateway">FakeGateway</h2>

```rust
pub struct FakeGateway {}  // private fields
```

Speaks Discord's side of the gateway: it greets, logs shards in, acknowledges heartbeats, replays what a
resuming shard has missed, and lets the bot into voice channels. It needs no network and no token.

```rust
let gateway = discord.gateway.FakeGateway.new()
defer gateway.close()
let shard = gateway.shard(discord.gateway.Config {})?
defer shard.close()
gateway.emit("MESSAGE_CREATE", r#"{"id":"1","channel_id":"2","author":{"id":"3","username":"ada"},"content":"hi"}"#)
```

<h3 id="fakegateway-new">FakeGateway.new</h3>

```rust
pub fn FakeGateway.new() -> FakeGateway
```

Makes a fake gateway.

<h3 id="fakegateway-share">FakeGateway.share</h3>

```rust
pub fn FakeGateway.share(f: FakeGateway) -> FakeGateway
```

A second handle to the same fake.

<h3 id="fakegateway-shard">FakeGateway.shard</h3>

```rust
pub fn FakeGateway.shard(f: FakeGateway, config: Config) -> Shard fails { discord.Error }
```

A shard that talks to this fake.

<h3 id="fakegateway-shard_at">FakeGateway.shard_at</h3>

```rust
pub fn FakeGateway.shard_at(f: FakeGateway, config: Config, number: u64) -> Shard fails { discord.Error }
```

A shard that has another number at this fake than for Discord. When a bot grows, its new shards count
from 1000, after that from 2000, and so on.

<h3 id="fakegateway-emit">FakeGateway.emit</h3>

```rust
pub fn FakeGateway.emit(f: FakeGateway, name: str, json: str, shard: u64 = 0)
```

Sends an event to a shard, as soon as it is logged in. `name` is Discord's, such as
`MESSAGE_CREATE`.

<h3 id="fakegateway-fail_with">FakeGateway.fail_with</h3>

```rust
pub fn FakeGateway.fail_with(f: FakeGateway, fault: Fault, shard: u64 = 0)
```

Makes something go wrong, after what was sent before.

<h3 id="fakegateway-sent">FakeGateway.sent</h3>

```rust
pub fn FakeGateway.sent(f: FakeGateway) -> Vec<str>
```

Every frame that shards sent, oldest first, as JSON.

<h3 id="fakegateway-said">FakeGateway.said</h3>

```rust
pub fn FakeGateway.said(f: FakeGateway, shard: u64) -> Vec<str>
```

What one shard sent.

<h3 id="fakegateway-close">FakeGateway.close</h3>

```rust
pub fn FakeGateway.close(move f: FakeGateway)
```

Frees the fake.

<h2 id="fault">Fault</h2>

```rust
pub enum Fault {
    /// Closes the connection with this code.
    Close(u64),
    /// The connection drops without a close frame.
    Break,
    /// Heartbeats aren't acknowledged any more, until the shard reconnects.
    GoSilent,
    /// Forgets the session, so that resuming fails.
    ForgetSession,
    /// The next connection can't be opened.
    RefuseConnection,
    /// Asks the shard to reconnect.
    AskToReconnect,
    /// Refuses the next login with this code, such as 4014 for an intent that isn't turned on.
    RefuseLogin(u64),
    /// Each frame that the shard sends takes this many milliseconds, as on a slow connection.
    SlowWrites(u64),
    /// The next voice channel doesn't let the bot in, as when it is full.
    RefuseVoice,
    /// The next connection opens, and Discord never says anything on it.
    NeverGreet,
    /// The next login or resume gets no answer, while heartbeats still do.
    IgnoreLogin,
}
```

What a [`FakeGateway`](#fakegateway) does wrong.

<h2 id="max_command">MAX_COMMAND</h2>

```rust
pub const MAX_COMMAND: u64 = 4096
```

The largest frame Discord accepts.

<h2 id="io">Io</h2>

```rust
pub bundle Io = {
    discord.store.Store, http.HostLookup, std.sys.Net, tls.Tls, std.sys.Poll, std.sys.Clock, std.sys.Random,
    std.sys.TlsRoots,
}
```

Everything a shard may use. Write `needs { discord.gateway.Io }` on functions that call one.

<h2 id="gateway_url">GATEWAY_URL</h2>

```rust
pub const GATEWAY_URL: str = "wss://gateway.discord.gg"
```

Where Discord's gateway is.

<h2 id="config">Config</h2>

```rust
pub struct Config {
    /// This shard's number, counted from 0.
    pub shard: u64 = 0,
    /// How many shards the bot has, over all processes.
    pub shards: u64 = 1,
    /// Which events to get.
    pub intents: Vec<discord.Intent> = [],
    /// What to show next to the bot's name from the start.
    pub presence: Option<discord.Presence> = .None,
    /// The `url` from `GET /gateway/bot`.
    pub url: str = GATEWAY_URL,
    /// How many shards may log in every five seconds, from `GET /gateway/bot`.
    pub max_concurrency: u64 = 1,
    /// How many logins a day Discord allows the bot, and how many of them it has already used.
    pub daily_logins: u64 = 1000,
    pub used_logins: u64 = 0,
    /// Milliseconds to the reset reported by `GET /gateway/bot`.
    pub reset_after_ms: u64 = 86_400_000,
    /// Keeps the session in the store when the shard closes, and continues it after a restart.
    /// Events that were already handled can then come again. Needs a store that outlives the
    /// process.
    pub resume_after_restart: bool = false,
    /// Asks Discord to compress events, which saves most of the traffic.
    pub compress: bool = true,
    /// Reports every event as `Event.Other`, without reading it. For a process that only hands events
    /// on, such as to `discord.redis.Publisher`. `Event.from_json` reads them later.
    pub raw: bool = false,
    /// Dispatch names to skip before decoding. Session and guild lifecycle events always pass.
    pub ignore_events: Vec<str> = [],
    /// If set, only these are read, and `READY` and `RESUMED`. The others arrive as `Event.Other`, with their JSON.
    pub needed: Option<Vec<str>> = .None,
    /// Above how many members, from 50 to 250, Discord only sends those of a server who are online.
    pub large_threshold: Option<u64> = .None,
}
```

What a [`Shard`](#shard) is, and how it connects.

<h2 id="shard">Shard</h2>

```rust
pub linear struct Shard {
    // private fields
}
```

One connection to the gateway, for a part of the bot's servers.

It logs in, sends heartbeats and reconnects by itself, all inside [`Shard.next_event`](#shard-next_event). Keep
calling that: Discord drops a shard that is silent for about a minute.

```rust
while true {
    let event = shard.next_event(1000)? ?? continue
    if event is .MessageCreate(m) { .. }
}
```

<h3 id="shard-new">Shard.new</h3>

```rust
pub fn Shard.new(token: std.Redacted<str>, config: Config) -> Shard fails { discord.Error }
```

Prepares a shard. It connects with the first call to [`Shard.next_event`](#shard-next_event).

<h3 id="shard-next_event">Shard.next_event</h3>

```rust
pub fn Shard.next_event(mut s: Shard, wait_ms: u64) -> Option<discord.Event> needs { Io } fails { discord.Error }
```

Waits for the next event, up to `wait_ms`. `.None` means nothing happened in that time. With 0 it only takes
what is there.

Broken connections aren't errors: they are reported as `Event.Disconnected`, and the shard
connects again. This fails only if that can't help, such as when Discord refuses the token.
After a failure the shard is of no more use.

<h3 id="shard-keep_alive">Shard.keep_alive</h3>

```rust
pub fn Shard.keep_alive(mut s: Shard) needs { Io }
```

Sends a heartbeat if one is due, without reading anything. For a bot that is too busy to take
the next event yet.

<h3 id="shard-request_guild_members">Shard.request_guild_members</h3>

```rust
pub fn Shard.request_guild_members(mut s: Shard, guild: discord.GuildId, request: MemberRequest = MemberRequest {}) fails { discord.Error }
```

Asks for members of a server. The answers are `Event.GuildMembersChunk`.

<h3 id="shard-request_soundboard_sounds">Shard.request_soundboard_sounds</h3>

```rust
pub fn Shard.request_soundboard_sounds(mut s: Shard, guilds: Vec<discord.GuildId>) fails { discord.Error }
```

Asks for the soundboard sounds of servers. The answers are `Event.SoundboardSounds`.

<h3 id="shard-request_channel_info">Shard.request_channel_info</h3>

```rust
pub fn Shard.request_channel_info(mut s: Shard, guild: discord.GuildId) fails { discord.Error }
```

Asks for the status of a server's voice channels, and since when they are in use. The answer is
`Event.ChannelInfo`.

<h3 id="shard-set_presence">Shard.set_presence</h3>

```rust
pub fn Shard.set_presence(mut s: Shard, presence: discord.Presence) fails { discord.Error }
```

Changes what people see next to the bot's name.

<h3 id="shard-send">Shard.send</h3>

```rust
pub fn Shard.send(mut s: Shard, json: str) fails { discord.Error }
```

Queues a gateway command, as JSON. It goes out during [`Shard.next_event`](#shard-next_event), no faster than
Discord allows.

<h3 id="shard-command_space">Shard.command_space</h3>

```rust
pub fn Shard.command_space(s: Shard) -> u64
```

Number of additional commands that fit in this shard's queue.

<h3 id="shard-take_waiting">Shard.take_waiting</h3>

```rust
pub fn Shard.take_waiting(mut s: Shard) -> Vec<str>
```

Takes back the commands that haven't been sent yet, to send them on another shard.

<h3 id="shard-take_store_error">Shard.take_store_error</h3>

```rust
pub fn Shard.take_store_error(mut s: Shard) -> Option<discord.store.Error>
```

How the store last failed since the previous call, if it did. Without it, the shard can't take its turn to
log in, and doesn't keep its session for a restart.

<h3 id="shard-last_frame_bytes">Shard.last_frame_bytes</h3>

```rust
pub fn Shard.last_frame_bytes(s: Shard) -> u64
```

Size in bytes of the most recent uncompressed gateway frame, for queue budgeting.

<h3 id="shard-latency_ms">Shard.latency_ms</h3>

```rust
pub fn Shard.latency_ms(s: Shard) -> Option<u64>
```

How long Discord took to acknowledge the last heartbeat, in milliseconds.

<h3 id="shard-is_ready">Shard.is_ready</h3>

```rust
pub fn Shard.is_ready(s: Shard) -> bool
```

True between Ready or Resumed and the next disconnect.

<h3 id="shard-close">Shard.close</h3>

```rust
pub fn Shard.close(move s: Shard) needs { Io }
```

Disconnects. The bot goes offline, unless the session is kept for a restart.

<h2 id="memberrequest">MemberRequest</h2>

```rust
pub struct MemberRequest {
    /// Those whose name starts with this. With an empty one and `limit` 0 it is everyone, which needs
    /// the `GuildMembers` intent.
    pub query: str = "",
    /// At most 100, unless `query` is empty.
    pub limit: u64 = 0,
    /// Up to 100 users, instead of `query`.
    pub user_ids: Vec<discord.UserId> = [],
    /// Also asks for their status. Needs the `GuildPresences` intent.
    pub presences: bool = false,
    /// Comes back in the answers, to tell them apart. At most 32 bytes.
    pub nonce: str = "",
}
```

Which members to ask for.

<h3 id="memberrequest-validate">MemberRequest.validate</h3>

```rust
pub fn MemberRequest.validate(request: MemberRequest) fails { discord.Error }
```

Check the request before enqueueing it on any shard.

<h2 id="max_waiting">MAX_WAITING</h2>

```rust
pub const MAX_WAITING: u64 = 1000
```

Maximum commands waiting on one connection.

{% endraw %}
