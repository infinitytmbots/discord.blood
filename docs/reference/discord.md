---
title: discord
description: "Reference for discord in Blood: the client that most bots use, and its fake for tests."
parent: Reference
nav_order: 1
---

<!-- Written by .github/scripts/api_docs.py. Change the comments in the code instead. -->

{% raw %}

# discord

A Discord bot library.

Blood is pre-alpha, and its cryptography and TLS are unaudited, so this isn't for production yet.

- [`Client`](#client) connects a bot, reports events and answers them.
- [`Fake`](#fake) stands in for Discord, to test bots without a network.

The parts can be used alone: `discord.model` has the data types, `discord.rest` the HTTP API and
`discord.gateway` the event connection.

**Contents:** [`Io`](#io), [`Live`](#live), [`Host`](#host), [`ClientOptions`](#clientoptions), [`Cached`](#cached), [`Shards`](#shards), [`Client`](#client), [`shard_of`](#shard-of), [`Repliable`](#repliable), [`ReplyTarget`](#replytarget), [`IntoEmoji`](#intoemoji), [`Collector`](#collector), [`Fake`](#fake)

<h2 id="io">Io</h2>

```rust
pub bundle Io = { http.Client, discord.gateway.Io, std.tasks.Tasks }
```

Everything a bot may use. Write `needs { discord.Io }` on functions that call the client.

<h2 id="live">Live</h2>

```rust
pub bundle Live = { http.Client.Host, discord.store.Memory }
```

The real thing, for `provide` in `main`. What the bot remembers is kept in memory.

<h2 id="host">Host</h2>

```rust
pub bundle Host = { http.Client.Host }
```

[`Live`](#live) without a store, for use with another one, such as `discord.redis.Live(url)`.

<h2 id="clientoptions">ClientOptions</h2>

```rust
pub struct ClientOptions {
    /// Which events to get. Nothing arrives without them, except interactions.
    pub intents: Vec<discord.model.Intent> = [],
    pub shards: Shards = .Auto,
    /// What to show next to the bot's name from the start.
    pub presence: Option<discord.model.Presence> = .None,
    /// What to keep in the store, so that `guild`, `channel` and the like rarely ask Discord. Each kind
    /// needs an intent: see Cached.
    pub cache: Vec<Cached> = [.Guilds, .Channels],
    /// Continues where the bot left off after a restart. Needs a store that outlives the process,
    /// and a bot that can bear to see an event twice.
    pub resume_after_restart: bool = false,
    pub rest: discord.rest.Config = discord.rest.Config {},
    /// Asks Discord to compress events, which saves most of the traffic.
    pub compress: bool = true,
    /// Reports every event as `Event.Other`, without reading it. For a process that only hands events
    /// on, such as to `discord.redis.Publisher`.
    pub raw: bool = false,
    /// Skip these dispatch names before decoding, caching and collecting. Keep any used by
    /// your caches and collectors. Session and guild lifecycle events always pass.
    pub ignore_events: Vec<str> = [],
    /// Above how many members, from 50 to 250, Discord only sends those of a server who are online.
    pub large_threshold: Option<u64> = .None,
}
```

How a [`Client`](#client) behaves.

<h2 id="cached">Cached</h2>

```rust
pub enum Cached {
    /// Servers with their roles and emojis. Needs the `Guilds` intent.
    Guilds,
    /// Channels and threads. Needs the `Guilds` intent.
    Channels,
    /// Members that events have named. Needs the `GuildMembers` intent.
    Members,
    /// Messages of the last hour, as events have brought them.
    Messages,
    /// Who is in which voice channel. Needs the `GuildVoiceStates` intent.
    VoiceStates,
    /// Who is online. Needs the `GuildPresences` intent.
    Presences,
}
```

What a client can keep in the store.

<h2 id="shards">Shards</h2>

```rust
pub enum Shards {
    /// As many as Discord recommends, all in this process. Right for almost every bot. One process
    /// can run 200.
    Auto,
    /// This many, all in this process.
    Count(u64),
    /// Shards `first` to `first + count - 1` of `total`, while other processes run the rest. They
    /// need a store that they share.
    Range { first: u64, count: u64, total: u64 },
}
```

How the bot's servers are split over connections.

A shard is one connection that gets the events of some of the servers. Discord requires at least
one per 2500 servers.

<h2 id="client">Client</h2>

```rust
pub struct Client {
    // private fields
}
```

A bot.

```rust
let client = discord.Client.new(token, discord.ClientOptions { intents: [.GuildMessages, .MessageContent] })?
defer client.close()
client.run { event =>
    if (try handle(client, event)) is .Err(e) { std.sys.Stdio.eprintln("$e") }
}?
```

Tasks can share one client.

<h3 id="client-new">Client.new</h3>

```rust
pub fn Client.new(token: std.Redacted<str>, options: ClientOptions) -> Client fails { discord.model.Error }
```

Makes a client for a bot's token. It connects with [`Client.run`](#client-run).

<h3 id="client-close">Client.close</h3>

```rust
pub fn Client.close(move c: Client)
```

<h3 id="client-run">Client.run</h3>

```rust
pub fn Client.run(c: Client, on: discord.model.Event -> ()) needs { Io } fails { discord.model.Error }
```

Connects, and calls `on` with one event at a time, until [`Client.stop`](#client-stop).

The connection is served by other tasks, so a slow `on` doesn't disturb it, but the events after
it wait. Put the work into a function of your own, as Blood doesn't allow another closure inside
`on`. To handle several at once, use [`Client.connect`](#client-connect) and [`Client.next_event`](#client-next-event).

Broken connections are repaired. This fails only if that can't help, such as when Discord refuses
the token.

<h3 id="client-connect">Client.connect</h3>

```rust
pub fn Client.connect(c: Client) needs { Io } fails { discord.model.Error }
```

Runs the shards until [`Client.stop`](#client-stop), or until one fails for good. Events are fetched with
[`Client.next_event`](#client-next-event), by as many tasks as you like.

```rust
scope {
    let shards = fork { client.connect()? }
    std.tasks.for_n_unordered(8, 8) { _ => while client.next_event() is .Some(event) { handle(client, event) } }
    let _ = shards.join()
}
```

A client connects once. Make a new one to connect again.

<h3 id="client-next-event">Client.next_event</h3>

```rust
pub fn Client.next_event(c: Client) -> Option<discord.model.Event>
```

Waits for the next event. `.None` once the client has stopped.

<h3 id="client-stop">Client.stop</h3>

```rust
pub fn Client.stop(c: Client)
```

Makes [`Client.run`](#client-run) return, after the events that are already waiting. The bot goes offline.

<h3 id="client-user">Client.user</h3>

```rust
pub fn Client.user(c: Client) -> Option<discord.model.User>
```

The bot itself, once it has connected.

<h3 id="client-latency-ms">Client.latency_ms</h3>

```rust
pub fn Client.latency_ms(c: Client) -> Option<u64>
```

The time Discord takes to answer a heartbeat, on average over the shards. `.None` in the first
minute.

<h3 id="client-rest">Client.rest</h3>

```rust
pub fn Client.rest(c: Client) -> view discord.rest.Client from { c }
```

The HTTP API, for everything the client has no method for.

<h3 id="client-set-presence">Client.set_presence</h3>

```rust
pub fn Client.set_presence(c: Client, presence: discord.model.Presence) -> bool
```

Changes what people see next to the bot's name. As with the request methods,
false means a shard isn't running, the command is too large or a queue is full.

<h3 id="client-request-guild-members">Client.request_guild_members</h3>

```rust
pub fn Client.request_guild_members(c: Client, guild: discord.model.GuildId, request: discord.gateway.MemberRequest = discord.gateway.MemberRequest {}) -> bool
```

Asks for members of a server. They arrive as `Event.GuildMembersChunk`. See
[`Client.fetch_members`](#client-fetch-members) to wait for them.

<h3 id="client-request-soundboard-sounds">Client.request_soundboard_sounds</h3>

```rust
pub fn Client.request_soundboard_sounds(c: Client, guild: discord.model.GuildId) -> bool
```

Asks for a server's soundboard sounds. They arrive as `Event.SoundboardSounds`.

<h3 id="client-request-channel-info">Client.request_channel_info</h3>

```rust
pub fn Client.request_channel_info(c: Client, guild: discord.model.GuildId) -> bool
```

Asks for the status of a server's voice channels. It arrives as `Event.ChannelInfo`.

<h3 id="client-guild-ids">Client.guild_ids</h3>

```rust
pub fn Client.guild_ids(c: Client) -> Vec<discord.model.GuildId>
```

The servers that the bot is in, on the shards of this process.

<h3 id="client-send">Client.send</h3>

```rust
pub fn Client.send<M: discord.model.IntoMessage>(c: Client, channel: discord.model.ChannelId, message: M) -> discord.model.Message needs { Io } fails { discord.model.Error }
```

Sends a message to a channel: text, a `discord.model.Embed` or `discord.model.MessageOptions`.

<h3 id="client-reply">Client.reply</h3>

```rust
pub fn Client.reply<R: Repliable, M: discord.model.IntoMessage>(c: Client, to: R, message: M) -> discord.model.Message needs { Io } fails { discord.model.Error }
```

Replies to a message, or answers a command or click.

An interaction must be answered within 3 seconds, and only once. If the work takes longer, call
[`Client.defer_reply`](#client-defer-reply) first and [`Client.edit_reply`](#client-edit-reply) when it is done.

<h3 id="client-edit">Client.edit</h3>

```rust
pub fn Client.edit<M: discord.model.IntoEdit>(c: Client, message: discord.model.Message, edit: M) -> discord.model.Message needs { Io } fails { discord.model.Error }
```

Changes one of the bot's messages.

<h3 id="client-delete">Client.delete</h3>

```rust
pub fn Client.delete(c: Client, message: discord.model.Message) needs { Io } fails { discord.model.Error }
```

<h3 id="client-react">Client.react</h3>

```rust
pub fn Client.react<E: IntoEmoji>(c: Client, message: discord.model.Message, emoji: E) needs { Io } fails { discord.model.Error }
```

Reacts to a message.

<h3 id="client-defer-reply">Client.defer_reply</h3>

```rust
pub fn Client.defer_reply(c: Client, i: discord.model.Interaction, ephemeral: bool = false) needs { Io } fails { discord.model.Error }
```

Shows "thinking…", and gives you 15 minutes for [`Client.edit_reply`](#client-edit-reply). If the final answer
should only be visible to the user, `ephemeral` must be true here.

<h3 id="client-edit-reply">Client.edit_reply</h3>

```rust
pub fn Client.edit_reply<M: discord.model.IntoEdit>(c: Client, i: discord.model.Interaction, edit: M) -> discord.model.Message needs { Io } fails { discord.model.Error }
```

Changes the reply to an interaction, or fills in a deferred one.

<h3 id="client-delete-reply">Client.delete_reply</h3>

```rust
pub fn Client.delete_reply(c: Client, i: discord.model.Interaction) needs { Io } fails { discord.model.Error }
```

<h3 id="client-follow-up">Client.follow_up</h3>

```rust
pub fn Client.follow_up<M: discord.model.IntoMessage>(c: Client, i: discord.model.Interaction, message: M) -> discord.model.Message needs { Io } fails { discord.model.Error }
```

Sends another message after the reply.

<h3 id="client-update">Client.update</h3>

```rust
pub fn Client.update<M: discord.model.IntoEdit>(c: Client, i: discord.model.Interaction, edit: M) needs { Io } fails { discord.model.Error }
```

Answers a click by changing the message it was in.

<h3 id="client-defer-update">Client.defer_update</h3>

```rust
pub fn Client.defer_update(c: Client, i: discord.model.Interaction) needs { Io } fails { discord.model.Error }
```

Accepts a click without a visible answer.

<h3 id="client-show-modal">Client.show_modal</h3>

```rust
pub fn Client.show_modal(c: Client, i: discord.model.Interaction, modal: discord.model.Modal) needs { Io } fails { discord.model.Error }
```

Answers a command or click with a form.

<h3 id="client-respond">Client.respond</h3>

```rust
pub fn Client.respond(c: Client, i: discord.model.Interaction, choices: Vec<discord.model.Choice>) needs { Io } fails { discord.model.Error }
```

Answers an autocomplete interaction with up to 25 suggestions.

<h3 id="client-set-commands">Client.set_commands</h3>

```rust
pub fn Client.set_commands(c: Client, commands: Vec<discord.model.Command>) -> Vec<discord.model.Command> needs { Io } fails { discord.model.Error }
```

Replaces the bot's commands with these, everywhere.

<h3 id="client-set-guild-commands">Client.set_guild_commands</h3>

```rust
pub fn Client.set_guild_commands(c: Client, guild: discord.model.GuildId, commands: Vec<discord.model.Command>) -> Vec<discord.model.Command> needs { Io } fails { discord.model.Error }
```

Replaces the bot's commands in one server with these. Handy while you develop.

<h3 id="client-application-id">Client.application_id</h3>

```rust
pub fn Client.application_id(c: Client) -> discord.model.ApplicationId needs { Io } fails { discord.model.Error }
```

The bot's application id. Asks Discord if the bot isn't connected yet.

<h3 id="client-can-ban-member">Client.can_ban_member</h3>

```rust
pub fn Client.can_ban_member(c: Client, i: discord.model.Interaction, target: discord.model.UserId) -> bool needs { Io } fails { discord.model.Error }
```

Checks a guild interaction against current REST data before a ban. Defer the reply first.
Only a confirmed Unknown Member skips the target rank check. Both actors still need
Ban Members. A missing role or a tied rank denies the action.
Discord makes the final decision when the ban is submitted.

<h3 id="client-guild">Client.guild</h3>

```rust
pub fn Client.guild(c: Client, id: discord.model.GuildId) -> discord.model.Guild needs { Io } fails { discord.model.Error }
```

A server, from the cache or else from Discord.

<h3 id="client-channel">Client.channel</h3>

```rust
pub fn Client.channel(c: Client, id: discord.model.ChannelId) -> discord.model.Channel needs { Io } fails { discord.model.Error }
```

A channel or thread, from the cache or else from Discord.

<h3 id="client-member">Client.member</h3>

```rust
pub fn Client.member(c: Client, guild: discord.model.GuildId, user: discord.model.UserId) -> discord.model.Member needs { Io } fails { discord.model.Error }
```

A member of a server, from the cache or else from Discord.

<h3 id="client-message">Client.message</h3>

```rust
pub fn Client.message(c: Client, channel: discord.model.ChannelId, id: discord.model.MessageId) -> discord.model.Message needs { Io } fails { discord.model.Error }
```

A message, from the cache or else from Discord.

The cache also has messages that were deleted in the last hour, so that a bot can say what was in
them. It doesn't count reactions.

<h3 id="client-voice-state">Client.voice_state</h3>

```rust
pub fn Client.voice_state(c: Client, guild: discord.model.GuildId, user: discord.model.UserId) -> discord.model.VoiceState needs { Io } fails { discord.model.Error }
```

In which voice channel a user is, from the cache or else from Discord. Fails with `is_not_found`
if they are in none.

<h3 id="client-presence">Client.presence</h3>

```rust
pub fn Client.presence(c: Client, guild: discord.model.GuildId, user: discord.model.UserId) -> Option<discord.model.PresenceUpdate> needs { discord.store.Store }
```

Whether a user is online, and what they are doing. Only from the cache, because Discord can't be
asked. `.None` usually means offline.

<h3 id="client-collector">Client.collector</h3>

```rust
pub fn Client.collector(c: Client) -> Collector
```

Starts to collect events. They still reach [`Client.run`](#client-run) and [`Client.next_event`](#client-next-event) too.

<h3 id="client-wait-for">Client.wait_for</h3>

```rust
pub fn Client.wait_for(c: Client, timeout_ms: u64, filter: discord.model.Event -> bool) -> Option<discord.model.Event> needs { std.sys.Clock }
```

Waits up to `timeout_ms` for an event that `filter` accepts, such as the answer to a question or
a click on a button that was just sent. `.None` if there was none.

```rust
let answer = client.wait_for(60_000) { event => is_from(event, user) }
```

Events from before the call don't count. If something could happen between two calls, use
[`Client.collector`](#client-collector). Inside [`Client.run`](#client-run) this works too, but the bot does nothing else until
it returns.

<h3 id="client-fetch-members">Client.fetch_members</h3>

```rust
pub fn Client.fetch_members(c: Client, guild: discord.model.GuildId, request: discord.gateway.MemberRequest = discord.gateway.MemberRequest {}, timeout_ms: u64 = 30_000) -> Vec<discord.model.Member> needs { std.sys.Clock } fails { discord.model.Error }
```

Asks for members of a server and waits for them. Without a `request` it is everyone, which needs
the `GuildMembers` intent, and which Discord allows once in 30 seconds for each server.

The client must be connected, and run the server's shard. `timeout_ms` is for each part of up to
1000 members. See `discord.rest` for `search_members` and `list_members`, which work without a
connection. Matching chunks go to the caller and any active collectors. To receive
chunks in the ordinary event loop instead, use [`Client.request_guild_members`](#client-request-guild-members).

<h2 id="shard-of">shard_of</h2>

```rust
pub fn shard_of(guild: discord.model.GuildId, total: u64) -> u64
```

The shard that gets a server's events.

<h2 id="repliable">Repliable</h2>

```rust
pub trait Repliable { fn reply_target(x: Self) -> ReplyTarget; }
```

What can be replied to: a `discord.model.Message` or a `discord.model.Interaction`.

<h2 id="replytarget">ReplyTarget</h2>

```rust
pub enum ReplyTarget { Message { channel: discord.model.ChannelId, message: discord.model.MessageId }, Interaction(discord.model.Interaction) }
```

<h2 id="intoemoji">IntoEmoji</h2>

```rust
pub trait IntoEmoji { fn into_emoji(x: Self) -> discord.model.Emoji; }
```

An emoji: a character such as `"👍"`, or a `discord.model.Emoji`.

<h2 id="collector">Collector</h2>

```rust
pub struct Collector {}  // private fields
```

Sees every event from the moment it was made, as the bot's own handling does.

```rust
let votes = client.collector()
defer votes.close()
while votes.next(60_000) { event => is_vote(event, poll) } is .Some(vote) { .. }
```

Look at [`Client.wait_for`](#client-wait-for) if one event is enough.

<h3 id="collector-next">Collector.next</h3>

```rust
pub fn Collector.next(k: Collector, timeout_ms: u64, filter: discord.model.Event -> bool) -> Option<discord.model.Event> needs { std.sys.Clock }
```

Waits up to `timeout_ms` for an event that `filter` accepts, and skips the others. `.None` if
there was none, or if the client has stopped. The filter runs outside the shared lock.

<h3 id="collector-close">Collector.close</h3>

```rust
pub fn Collector.close(move k: Collector)
```

<h2 id="fake">Fake</h2>

```rust
pub struct Fake {
    // private fields
}
```

Discord without the network: a real [`Client`](#client) that is connected to a scripted server.

Hand its client and an event to your own code, and look at what was sent:

```rust
let fake = discord.Fake.new()?
defer fake.close()
handle(fake.client(), fake.message("!ping"))
assert fake.sent()[0].route == "POST /channels/100/messages"
```

Rate limits, retries and reconnects run the same code as in production. `api` and `gateway` make
things go wrong.

<h3 id="fake-new">Fake.new</h3>

```rust
pub fn Fake.new(options: ClientOptions = ClientOptions {}, strict: bool = false) -> Fake fails { discord.model.Error }
```

<h3 id="fake-close">Fake.close</h3>

```rust
pub fn Fake.close(move f: Fake)
```

<h3 id="fake-client">Fake.client</h3>

```rust
pub fn Fake.client(f: Fake) -> view Client from { f }
```

The client to hand to the code under test.

<h3 id="fake-api">Fake.api</h3>

```rust
pub fn Fake.api(f: Fake) -> view discord.rest.FakeApi from { f }
```

The HTTP side, to set answers with `reply`.

<h3 id="fake-gateway">Fake.gateway</h3>

```rust
pub fn Fake.gateway(f: Fake) -> view discord.gateway.FakeGateway from { f }
```

The gateway side, to send events with `emit` and break connections with `fail_with`.

<h3 id="fake-sent">Fake.sent</h3>

```rust
pub fn Fake.sent(f: Fake) -> Vec<discord.rest.SentRequest>
```

Every request the client made, oldest first.

<h3 id="fake-message">Fake.message</h3>

```rust
pub fn Fake.message(f: Fake, content: str) -> discord.model.Event
```

The event of a person writing `content` in channel 100 of server 200.

<h3 id="fake-command">Fake.command</h3>

```rust
pub fn Fake.command(f: Fake, name: str, options: str = "[]") -> discord.model.Event
```

The event of that person using a slash command. `options` are as Discord sends them, such as
`[{"name":"text","type":3,"value":"hi"}]`.

<h3 id="fake-click">Fake.click</h3>

```rust
pub fn Fake.click(f: Fake, custom_id: str, values: Vec<str> = []) -> discord.model.Event
```

The event of that person clicking a button, or picking `values` in a menu.

{% endraw %}
