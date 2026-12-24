---
title: discord
description: "Reference for discord in Blood: running a bot, its commands, buttons and forms, and the fake for tests."
parent: Reference
nav_order: 1
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord

Guide: [Start here](../index.html) · [Cheat sheet](../cheat-sheet.html) · [Tests](../testing.html)

A Discord bot library.

Blood is pre-alpha, and its cryptography and TLS are unaudited, so this isn't for production yet.

- [`run`](#run) starts a bot and hands events to your function.
- [`Commands`](#commands), [`Components`](#components) and [`Modals`](#modals) describe commands, buttons and forms with enums.
- [`Context`](#context) answers them.
- [`Fake`](#fake) stands in for Discord, to test bots without a network.

The parts can be used alone: `discord.rest` is the HTTP API, and `discord.gateway` one event
connection.

**Contents:** [`Io`](#io), [`Live`](#live), [`Host`](#host), [`Options`](#options), [`Intents`](#intents), [`Cached`](#cached), [`Shards`](#shards), [`Client`](#client), [`shard_of`](#shard-of), [`Repliable`](#repliable), [`ReplyTarget`](#replytarget), [`IntoEmoji`](#intoemoji), [`CacheRule`](#cacherule), [`CacheItem`](#cacheitem), [`CacheFilter`](#cachefilter), [`ChoicesAttrs`](#choicesattrs), [`Choices`](#choices), [`options`](#options), [`Collector`](#collector), [`CommandsAttrs`](#commandsattrs), [`Menu`](#menu), [`Commands`](#commands), [`Events`](#events), [`commands`](#commands), [`Rules`](#rules), [`Mentionable`](#mentionable), [`FromOption`](#fromoption), [`FromTarget`](#fromtarget), [`ComponentsAttrs`](#componentsattrs), [`Components`](#components), [`CustomId`](#customid), [`custom_id`](#custom-id), [`InCustomId`](#incustomid), [`Picked`](#picked), [`Autocomplete`](#autocomplete), [`command_path`](#command-path), [`Context`](#context), [`IntoChoice`](#intochoice), [`Fake`](#fake), [`Said`](#said), [`ModalsAttrs`](#modalsattrs), [`Modals`](#modals), [`IntoModal`](#intomodal), [`InputOptions`](#inputoptions), [`FormInput`](#forminput), [`Register`](#register), [`Translation`](#translation), [`Registration`](#registration), [`translate`](#translate), [`Reshard`](#reshard), [`Refusal`](#refusal), [`Words`](#words), [`Failure`](#failure), [`run`](#run), [`exit_code`](#exit-code), [`token_from_env`](#token-from-env), [`Endpoint`](#endpoint), [`serve`](#serve), [`Web`](#web), [`try_out`](#try-out)

<h2 id="io">Io</h2>

```rust
pub bundle Io = { http.Client, discord.gateway.Io, std.tasks.Tasks, std.sys.Stdio, CacheFilter }
```

Everything a bot may use: Discord, the clock, random numbers and standard error. Write
`needs { discord.Io }` on functions that answer someone or call the client.

<h2 id="live">Live</h2>

```rust
pub bundle Live = { http.Client.Host, discord.store.Memory, CacheFilter.KeepAll }
```

The real thing, for `provide` in `main`. What the bot remembers is kept in memory.

<h2 id="host">Host</h2>

```rust
pub bundle Host = { http.Client.Host, CacheFilter.KeepAll }
```

[`Live`](#live) without a store, for use with another one, such as `discord.redis.Live(url)`.

<h2 id="options">Options</h2>

```rust
pub struct Options {
    /// Which events to get.
    pub intents: Intents = .Auto,
    /// How many events are handled at once. They start in the order in which they arrive, and may
    /// end in any. With 1, each waits for the one before it.
    ///
    /// Each takes a thread for as long as your function runs, and Blood gives a process about 256, of
    /// which every shard takes one too.
    pub concurrency: u64 = 32,
    /// Where to tell Discord about the commands when the bot starts. Only changes are sent.
    pub register: Register = .Global,
    /// When registering, also deletes the commands that Discord has and the bot doesn't.
    pub remove_other_commands: bool = false,
    /// What the bot says by itself, such as for a cooldown.
    pub words: Words = Words {},
    /// Commands and the bot's own words in other languages.
    pub translations: Vec<Translation> = [],
    /// Who may use what is `owner_only`, besides the app's owner, or the admins and developers of the
    /// team that owns it.
    pub owners: Vec<UserId> = [],
    pub shards: Shards = .Auto,
    /// How the bot adds shards while it runs.
    pub reshard: Reshard = Reshard {},
    /// What to show next to the bot's name from the start.
    pub presence: Option<discord.Presence> = .None,
    /// What to keep in the store, so that `guild`, `channel` and the like rarely ask Discord. Each kind
    /// needs an intent, which Intents.Auto adds: see Cached.
    pub cache: Vec<Cached> = [.Guilds, .Channels],
    /// How to keep a kind, if it shouldn't be whole or for a day. To decide about each item, provide a
    /// CacheFilter.
    pub cache_rules: Vec<CacheRule> = [],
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

How a bot behaves.

<h2 id="intents">Intents</h2>

```rust
pub enum Intents {
    /// What the bot's events and its cache need.
    ///
    /// The client looks at the variants of your enum: see Events. With `Event(discord.Event)` it can't
    /// tell which events you use, and asks for all that nobody has to turn on.
    ///
    /// The text of messages is included if it is turned on in the Developer Portal. If another intent
    /// that the bot needs is off there, the client stops and says which.
    Auto,
    /// These and no others.
    Only(Vec<Intent>),
}
```

Which events Discord sends. Interactions always arrive.

<h2 id="cached">Cached</h2>

```rust
pub enum Cached {
    /// Servers and roles need `Guilds`. Emoji and sticker changes also need `GuildExpressions`.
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
    /// As many as Discord recommends, all in this process, and more when the bot has grown: see
    /// Reshard. Right for almost every bot. One process can run 200.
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

A bot. [`run`](#run) makes one for you. Make it yourself if something else needs it, too:

```rust
let client = discord.Client.new(token, discord.Options { register: .Global })?
defer client.close()
client.run { ctx, command => try on_command(ctx, command) }?
```

Tasks can share one client.

<h3 id="client-new">Client.new</h3>

```rust
pub fn Client.new(token: std.Redacted<str>, options: Options) -> Client fails { discord.Error }
```

Makes a client for a bot's token. It connects with [`Client.run`](#client-run).

<h3 id="client-close">Client.close</h3>

```rust
pub fn Client.close(move c: Client)
```

Frees the client. Write `defer client.close()` right after making it.

<h3 id="client-for-each-event">Client.for_each_event</h3>

```rust
pub fn Client.for_each_event(c: Client, on: Event -> ()) needs { Io } fails { Error }
```

Connects, and calls `on` with one event after the other, in their order, until [`Client.stop`](#client-stop).

This is for passing events on, such as to `discord.redis.Publisher`. A bot that answers uses
[`Client.run`](#client-run). The connection is served by other tasks, so a slow `on` doesn't disturb it, but the
events after it wait.

Broken connections are repaired. This fails only if that can't help, such as when Discord refuses
the token.

<h3 id="client-connect">Client.connect</h3>

```rust
pub fn Client.connect(c: Client) needs { Io } fails { discord.Error }
```

Runs the shards until [`Client.stop`](#client-stop), or until one fails for good. Events are fetched with
[`Client.next_event`](#client-next-event), by as many tasks as you like.

[`Client.run`](#client-run) does both. A client connects once. Make a new one to connect again.

<h3 id="client-next-event">Client.next_event</h3>

```rust
pub fn Client.next_event(c: Client) -> Option<discord.Event>
```

Waits for the next event. `.None` once the client has stopped.

<h3 id="client-stop">Client.stop</h3>

```rust
pub fn Client.stop(c: Client)
```

Makes [`Client.run`](#client-run) return, after handling the events that are already waiting. The bot goes offline.

<h3 id="client-is-stopping">Client.is_stopping</h3>

```rust
pub fn Client.is_stopping(c: Client) -> bool
```

True after [`Client.stop`](#client-stop).

<h3 id="client-options">Client.options</h3>

```rust
pub fn Client.options(c: Client) -> view Options from { c }
```

What the client was made with.

<h3 id="client-user">Client.user</h3>

```rust
pub fn Client.user(c: Client) -> Option<discord.User>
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
pub fn Client.set_presence(c: Client, presence: discord.Presence) -> bool
```

Changes what people see next to the bot's name. As with the request methods,
false means a shard isn't running, the command is too large or a queue is full.

<h3 id="client-request-guild-members">Client.request_guild_members</h3>

```rust
pub fn Client.request_guild_members(c: Client, guild: discord.GuildId, request: discord.gateway.MemberRequest = discord.gateway.MemberRequest {}) -> bool
```

Asks for members of a server. They arrive as `Event.GuildMembersChunk`. See
[`Client.fetch_members`](#client-fetch-members) to wait for them.

<h3 id="client-request-soundboard-sounds">Client.request_soundboard_sounds</h3>

```rust
pub fn Client.request_soundboard_sounds(c: Client, guild: discord.GuildId) -> bool
```

Asks for a server's soundboard sounds. They arrive as `Event.SoundboardSounds`.

<h3 id="client-request-channel-info">Client.request_channel_info</h3>

```rust
pub fn Client.request_channel_info(c: Client, guild: discord.GuildId) -> bool
```

Asks for the status of a server's voice channels. It arrives as `Event.ChannelInfo`.

<h3 id="client-guild-ids">Client.guild_ids</h3>

```rust
pub fn Client.guild_ids(c: Client) -> Vec<discord.GuildId>
```

The servers that the bot is in, on the shards of this process.

<h3 id="client-send">Client.send</h3>

```rust
pub fn Client.send<M: discord.IntoMessage>(c: Client, channel: discord.ChannelId, message: M) -> discord.Message needs { Io } fails { discord.Error }
```

Sends a message to a channel: text, a `discord.Embed` or `discord.MessageOptions`.

<h3 id="client-reply">Client.reply</h3>

```rust
pub fn Client.reply<R: Repliable, M: discord.IntoMessage>(c: Client, to: R, message: M) -> discord.Message needs { Io } fails { discord.Error }
```

Replies to a message, or answers a command or click.

An interaction must be answered within 3 seconds, and only once. If the work takes longer, call
[`Client.defer_reply`](#client-defer-reply) first and [`Client.edit_reply`](#client-edit-reply) when it is done.

<h3 id="client-edit">Client.edit</h3>

```rust
pub fn Client.edit<M: discord.IntoEdit>(c: Client, message: discord.Message, edit: M) -> discord.Message needs { Io } fails { discord.Error }
```

Changes one of the bot's messages.

<h3 id="client-delete">Client.delete</h3>

```rust
pub fn Client.delete(c: Client, message: discord.Message) needs { Io } fails { discord.Error }
```

Deletes a message.

<h3 id="client-react">Client.react</h3>

```rust
pub fn Client.react<E: IntoEmoji>(c: Client, message: discord.Message, emoji: E) needs { Io } fails { discord.Error }
```

Reacts to a message.

<h3 id="client-defer-reply">Client.defer_reply</h3>

```rust
pub fn Client.defer_reply(c: Client, i: discord.Interaction, ephemeral: bool = false) needs { Io } fails { discord.Error }
```

Shows "thinking…", and gives you 15 minutes for [`Client.edit_reply`](#client-edit-reply). If the final answer
should only be visible to the user, `ephemeral` must be true here.

<h3 id="client-edit-reply">Client.edit_reply</h3>

```rust
pub fn Client.edit_reply<M: discord.IntoEdit>(c: Client, i: discord.Interaction, edit: M) -> discord.Message needs { Io } fails { discord.Error }
```

Changes the reply to an interaction, or fills in a deferred one.

<h3 id="client-delete-reply">Client.delete_reply</h3>

```rust
pub fn Client.delete_reply(c: Client, i: discord.Interaction) needs { Io } fails { discord.Error }
```

Deletes the answer to an interaction.

<h3 id="client-follow-up">Client.follow_up</h3>

```rust
pub fn Client.follow_up<M: discord.IntoMessage>(c: Client, i: discord.Interaction, message: M) -> discord.Message needs { Io } fails { discord.Error }
```

Sends another message after the reply.

<h3 id="client-update">Client.update</h3>

```rust
pub fn Client.update<M: discord.IntoEdit>(c: Client, i: discord.Interaction, edit: M) needs { Io } fails { discord.Error }
```

Answers a click by changing the message it was in.

<h3 id="client-defer-update">Client.defer_update</h3>

```rust
pub fn Client.defer_update(c: Client, i: discord.Interaction) needs { Io } fails { discord.Error }
```

Accepts a click without a visible answer.

<h3 id="client-show-modal">Client.show_modal</h3>

```rust
pub fn Client.show_modal(c: Client, i: discord.Interaction, modal: discord.Modal) needs { Io } fails { discord.Error }
```

Answers a command or click with a form.

<h3 id="client-respond">Client.respond</h3>

```rust
pub fn Client.respond(c: Client, i: discord.Interaction, choices: Vec<discord.Choice>) needs { Io } fails { discord.Error }
```

Answers an autocomplete interaction with up to 25 suggestions.

<h3 id="client-set-commands">Client.set_commands</h3>

```rust
pub fn Client.set_commands(c: Client, commands: Vec<discord.Command>) -> Vec<discord.Command> needs { Io } fails { discord.Error }
```

Replaces the bot's commands with these, everywhere.

<h3 id="client-set-guild-commands">Client.set_guild_commands</h3>

```rust
pub fn Client.set_guild_commands(c: Client, guild: discord.GuildId, commands: Vec<discord.Command>) -> Vec<discord.Command> needs { Io } fails { discord.Error }
```

Replaces the bot's commands in one server with these. Handy while you develop.

<h3 id="client-application-id">Client.application_id</h3>

```rust
pub fn Client.application_id(c: Client) -> discord.ApplicationId needs { Io } fails { discord.Error }
```

The bot's application id. Asks Discord if the bot isn't connected yet.

<h3 id="client-can-ban-member">Client.can_ban_member</h3>

```rust
pub fn Client.can_ban_member(c: Client, i: discord.Interaction, target: discord.UserId) -> bool needs { Io } fails { discord.Error }
```

Checks a guild interaction against current REST data before a ban. Defer the reply first.
Only a confirmed Unknown Member skips the target rank check. Both actors still need
Ban Members. A missing role or a tied rank denies the action.
Discord makes the final decision when the ban is submitted.

<h3 id="client-guild">Client.guild</h3>

```rust
pub fn Client.guild(c: Client, id: discord.GuildId) -> discord.Guild needs { Io } fails { discord.Error }
```

A server, from the cache or else from Discord.

<h3 id="client-channel">Client.channel</h3>

```rust
pub fn Client.channel(c: Client, id: discord.ChannelId) -> discord.Channel needs { Io } fails { discord.Error }
```

A channel or thread, from the cache or else from Discord.

<h3 id="client-member">Client.member</h3>

```rust
pub fn Client.member(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.Member needs { Io } fails { discord.Error }
```

A member of a server, from the cache or else from Discord.

<h3 id="client-message">Client.message</h3>

```rust
pub fn Client.message(c: Client, channel: discord.ChannelId, id: discord.MessageId) -> discord.Message needs { Io } fails { discord.Error }
```

A message, from the cache or else from Discord.

The cache also has messages that were deleted in the last hour, so that a bot can say what was in
them. It doesn't count reactions.

<h3 id="client-voice-state">Client.voice_state</h3>

```rust
pub fn Client.voice_state(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.VoiceState needs { Io } fails { discord.Error }
```

In which voice channel a user is, from the cache or else from Discord. Fails with `is_not_found`
if they are in none.

<h3 id="client-presence">Client.presence</h3>

```rust
pub fn Client.presence(c: Client, guild: discord.GuildId, user: discord.UserId) -> Option<discord.PresenceUpdate> needs { discord.store.Store }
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
pub fn Client.wait_for(c: Client, timeout_ms: u64, filter: discord.Event -> bool) -> Option<discord.Event> needs { std.sys.Clock }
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
pub fn Client.fetch_members(c: Client, guild: discord.GuildId, request: discord.gateway.MemberRequest = discord.gateway.MemberRequest {}, timeout_ms: u64 = 30_000) -> Vec<discord.Member> needs { std.sys.Clock } fails { discord.Error }
```

Asks for members of a server and waits for them. Without a `request` it is everyone, which needs
the `GuildMembers` intent, and which Discord allows once in 30 seconds for each server.

The client must be connected, and run the server's shard. `timeout_ms` is for each part of up to
1000 members. See `discord.rest` for `search_members` and `list_members`, which work without a
connection. Matching chunks go to the caller and any active collectors. To receive
chunks in the ordinary event loop instead, use [`Client.request_guild_members`](#client-request-guild-members).

<h3 id="client-context">Client.context</h3>

```rust
pub fn Client.context(c: Client, event: Event) -> Context from { c, event }
```

The context of an event, for tests and for handling events yourself. See [`Client.handle`](#client-handle).

<h3 id="client-intents">Client.intents</h3>

```rust
pub fn Client.intents(c: Client) -> Vec<Intent>
```

What the client asks Discord for, or has asked for if it is connected.

<h3 id="client-register">Client.register</h3>

```rust
pub fn Client.register(c: Client, commands: Vec<Command>, place: Register, remove_others: bool = false) -> Registration needs { Io } fails { Error }
```

Tells Discord about the bot's commands, but only if something differs from what it has.

```rust
let _ = client.register(discord.commands<Slash>(), .Global)?
```

Commands that aren't in the list stay, unless `remove_others` is true. People see a change at once,
though their app may have to be restarted.

<h3 id="client-shard-count">Client.shard_count</h3>

```rust
pub fn Client.shard_count(c: Client) -> u64
```

How many shards the bot has, over all of its processes.

<h3 id="client-run">Client.run</h3>

```rust
pub fn Client.run<A: Events, E: Failure + std.Show>(c: Client, on: (Context, A) -> Result<(), E>) needs { Io } fails { Error }
```

[`run`](#run) with a client of your own.

<h3 id="client-work">Client.work</h3>

```rust
pub fn Client.work<A: Events, E: Failure + std.Show>(c: Client, on: (Context, A) -> Result<(), E>) needs { Io }
```

Handles waiting events until the client stops, as many at once as `Options.concurrency` says.
[`Client.run`](#client-run) does this next to the connection.

<h3 id="client-prepare">Client.prepare</h3>

```rust
pub fn Client.prepare<A: Events>(c: Client) needs { Io } fails { Error }
```

Checks that `A` can work, and registers its commands if the options say so. [`Client.run`](#client-run) and
[`Client.serve`](#client-serve) do this first.

<h3 id="client-handle">Client.handle</h3>

```rust
pub fn Client.handle<A: Events, E: Failure + std.Show>(c: Client, event: Event, on: (Context, A) -> Result<(), E>) needs { Io }
```

Handles one event: reads it as `A`, checks its rules and calls `on`. [`run`](#run) does this for every
event. Call it yourself for events that arrive some other way.

This never fails. If `on` does, the person is told, and unless it was a refusal, the error goes to
standard error. To log elsewhere, catch the error in your own function.

<h3 id="client-owners">Client.owners</h3>

```rust
pub fn Client.owners(c: Client) -> Vec<UserId> needs { Io } fails { Error }
```

Who may use what is `owner_only`: the app's owner, or the owner, admins and developers of its team,
and those in [`Options`](#options). Asks Discord once.

<h3 id="client-serve">Client.serve</h3>

```rust
pub fn Client.serve<A: Events, E: Failure + std.Show>(c: Client, endpoint: Endpoint, on: (Context, A) -> Result<(), E>) needs { Io, std.sys.Net, std.sys.Poll } fails { Error }
```

[`serve`](#serve) with a client of your own. It returns after [`Client.stop`](#client-stop).

<h3 id="client-claim">Client.claim</h3>

```rust
pub fn Client.claim(c: Client, event: Event) -> bool needs { discord.store.Store } fails { Error }
```

Marks an interaction as taken. False if it was already, in any process that shares the store. Other
events can't be told apart, and are always new.

<h3 id="client-receive">Client.receive</h3>

```rust
pub fn Client.receive(c: Client, key: Verifier, req: http.Request) -> http.Response needs { discord.store.Store, std.sys.Clock }
```

Checks a request with an interaction, and puts it into the queue for [`Client.work`](#client-work). The answer goes to
Discord on its own, so the request gets status 202 at once.

<h3 id="client-check-login">Client.check_login</h3>

```rust
pub fn Client.check_login<A: Events>(c: Client) needs { Io } fails { Error }
```

Checks the token, the intents and the connection, and prints what it finds. It changes nothing on
Discord, and uses up one of the bot's daily logins for each shard. [`run`](#run) does this if the program is
started with `check`:

```sh
blood run -- check
```

A client connects once, so make a new one afterwards.

<h2 id="shard-of">shard_of</h2>

```rust
pub fn shard_of(guild: discord.GuildId, total: u64) -> u64
```

The shard that gets a server's events.

<h2 id="repliable">Repliable</h2>

```rust
pub trait Repliable { fn reply_target(x: Self) -> ReplyTarget; }
```

What can be replied to: a `discord.Message` or a `discord.Interaction`.

<h2 id="replytarget">ReplyTarget</h2>

```rust
pub enum ReplyTarget { Message { channel: discord.ChannelId, message: discord.MessageId }, Interaction(discord.Interaction) }
```

Where a reply goes.

<h2 id="intoemoji">IntoEmoji</h2>

```rust
pub trait IntoEmoji { fn into_emoji(x: Self) -> discord.Emoji; }
```

An emoji: a character such as `"👍"`, or a `discord.Emoji`.

<h2 id="cacherule">CacheRule</h2>

```rust
pub enum CacheRule {
    Guilds { without: Vec<GuildField> = [], only: Vec<GuildField> = [], keep_ms: Option<u64> = .None },
    Channels { without: Vec<ChannelField> = [], only: Vec<ChannelField> = [], keep_ms: Option<u64> = .None },
    Members { without: Vec<MemberField> = [], only: Vec<MemberField> = [], keep_ms: Option<u64> = .None },
    Messages { without: Vec<MessageField> = [], only: Vec<MessageField> = [], keep_ms: Option<u64> = .None },
    VoiceStates { without: Vec<VoiceStateField> = [], only: Vec<VoiceStateField> = [], keep_ms: Option<u64> = .None },
    Presences { without: Vec<PresenceField> = [], only: Vec<PresenceField> = [], keep_ms: Option<u64> = .None },
}
```

How to keep one kind of thing in the cache.

```rust
discord.Options {
    cache: [.Guilds, .Channels, .Messages],
    cache_rules: [
        .Guilds { without: [.Emojis, .Stickers] },
        .Channels { only: [.Name, .ParentId] },
        .Messages { keep_ms: .Some(600_000) },
    ],
}
```

- `without` leaves these fields out, and `only` leaves out all others. What is left out reads as if
  Discord hadn't sent it: `client.guild(id)?.emojis` is empty. What a thing is and where it belongs is always kept.
- `keep_ms` is how long an entry stays when nothing changes it. Without it, that is an hour for messages
  and a day for the rest.

<h2 id="cacheitem">CacheItem</h2>

```rust
pub enum CacheItem {
    Guild(Guild),
    Channel(Channel),
    Member { guild: GuildId, member: Member },
    Message(Message),
    VoiceState { guild: GuildId, state: VoiceState },
    Presence { guild: GuildId, presence: PresenceUpdate },
}
```

Something that could go into the cache.

<h2 id="cachefilter">CacheFilter</h2>

```rust
pub shareable service CacheFilter { fn keeps(item: CacheItem) -> bool }
```

Decides about each thing whether the cache keeps it. Write your own as a layer:

```rust
layer OnlyVoice: discord.CacheFilter {
    fn keeps(item: discord.CacheItem) -> bool {
        match item {
            .Channel(channel) => channel.kind is .GuildVoice,
            _ => true,
        }
    }
}
```

Provide it inside `discord.Live`: `provide { discord.Live } { provide { OnlyVoice } { discord.run { .. } } }`.
Something that is kept and then changes is asked about again, and forgotten if it isn't kept any more.
The client asks Discord for what the cache doesn't have.

<h3 id="cachefilter-keepall">CacheFilter.KeepAll</h3>

```rust
pub layer CacheFilter.KeepAll: CacheFilter
```

Keeps everything. [`Live`](#live) and [`Host`](#host) have it.

<h2 id="choicesattrs">ChoicesAttrs</h2>

```rust
pub struct ChoicesAttrs {
    /// What people read, if it isn't the variant's name.
    pub name: str = "",
    /// What Discord sends back, and what is kept in the ids of buttons, if it isn't the variant's
    /// name in lower case.
    pub value: str = "",
}
```

What `@discord.Choices(..)` can say about a variant.

<h2 id="choices">Choices</h2>

```rust
pub trait Choices {
    /// What to pick from.
    fn choices() -> Vec<Choice>;
    /// The choice with this value.
    fn from_value(value: str) -> Option<Self>;
    fn to_value(x: Self) -> str;
}
```

Makes an enum without fields a type for options, menus and forms, where people pick one of its
variants.

```rust
@derive(discord.Choices)
enum Unit { Minutes, Hours, @discord.Choices(name: "Whole days") Days }
```

<h2 id="options">options</h2>

```rust
pub fn options<T: Choices>() -> Vec<SelectOption>
```

The choices of `T` for a menu, in the order of its variants.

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
pub fn Collector.next(k: Collector, timeout_ms: u64, filter: discord.Event -> bool) -> Option<discord.Event> needs { std.sys.Clock }
```

Waits up to `timeout_ms` for an event that `filter` accepts, and skips the others. `.None` if
there was none, or if the client has stopped. The filter runs outside the shared lock.

<h3 id="collector-close">Collector.close</h3>

```rust
pub fn Collector.close(move k: Collector)
```

Stops collecting. Write `defer votes.close()` right after making it.

<h2 id="commandsattrs">CommandsAttrs</h2>

```rust
pub struct CommandsAttrs {
    /// What people type, if it isn't the variant's or field's name in lower case.
    pub name: str = "",

    /// Who may use the command. Discord hides it from the others, and the bot checks again, so that
    /// a server's admins can't open it to more people. Implies `guild_only`.
    pub permission: Permission = .Administrator,
    /// Like `permission`, for several: `"BanMembers | KickMembers"`.
    pub permissions: str = "",
    /// What the bot must be allowed to do in the channel.
    pub bot_permission: Permission = .Administrator,
    /// Like `bot_permission`, for several.
    pub bot_permissions: str = "",
    /// Only in servers.
    pub guild_only: bool = false,
    /// Only in direct messages with the bot.
    pub dm_only: bool = false,
    /// Only for the owner of the app, or the admins and developers of the team that owns it.
    pub owner_only: bool = false,
    /// How many seconds a person has to wait before using it again.
    pub cooldown: i64 = 0,
    /// Only for adults, in channels marked as such.
    pub nsfw: bool = false,
    /// People can also install the app for themselves, and use the command anywhere.
    pub user_install: bool = false,
    /// Puts the command in the menu of users or messages. The variant has one field for what it was
    /// used on: a User, Member or Message.
    pub menu: Menu = .User,
    /// Adds the commands of the enum in this variant to those of this one, instead of making them
    /// subcommands. So each file of a bot can have an enum of its own.
    pub flatten: bool = false,

    /// The least and the greatest number.
    pub min: i64 = 0,
    pub max: i64 = 0,
    /// How long a text may be.
    pub min_length: i64 = 0,
    pub max_length: i64 = 0,
    /// Asks the bot for suggestions while people type: see `discord.Autocomplete`.
    pub autocomplete: bool = false,
    /// Which kinds of channel to offer, such as `"GuildText | GuildVoice"`.
    pub channels: str = "",
    /// Which files to offer: `image`, `video`, `audio` or endings, as in `"image .pdf"`. Discord only
    /// looks at the name, so check what is in the file.
    pub file_types: str = "",
}
```

What `@discord.Commands(..)` can say about a command, on its variant, or about an option, on its field.

Everything is optional. The compiler refuses what Discord would refuse, and what makes no sense
for the type of the option.

<h2 id="menu">Menu</h2>

```rust
pub enum Menu { User, Message }
```

Where a command shows up, if it isn't a slash command.

<h2 id="commands">Commands</h2>

```rust
pub trait Commands {
    /// What to register with Discord.
    fn commands() -> Vec<Command>;
    /// The command someone used, or `.None` if it isn't in the enum. `level` is 0, or 1 and 2 for
    /// what is inside a command.
    fn read(data: CommandData, level: u64) -> Option<Self> fails { Error };
    fn rules(x: Self) -> Rules;
}
```

Makes an enum the bot's slash commands. Each variant is a command, its fields are the options, and
their comments are what people read:

```rust
@derive(discord.Commands)
enum Slash {
    /// Replies with Pong!
    Ping,
    /// Bans someone
    @discord.Commands(permission: .BanMembers)
    Ban {
        /// Who to ban
        who: discord.User,
        /// Shown in the audit log
        reason: Option<str>,
    },
}
```

An option is a `str`, `i64`, `u64`, `f64`, `bool`, `User`, `Member`, `Role`, `Channel`,
`Attachment`, [`Mentionable`](#mentionable), an id such as `UserId`, or an enum with [`Choices`](#choices). With
`Option<..>` people can leave it out.

A variant that holds another such enum, as in `Tag(Tag)`, is a command with subcommands. Do that
once more for a group. [`CommandsAttrs`](#commandsattrs) lists what else can be said.

<h2 id="events">Events</h2>

```rust
pub trait Events {
    /// What to register with Discord.
    fn commands() -> Vec<Command>;
    /// What the ids of its buttons, menus and forms start with, to find two that are the same.
    fn ids() -> Vec<str>;
    /// Whether it takes Autocomplete.
    fn completes() -> bool;
    /// Discord's names for the events it takes, besides interactions, or `*` for all of them.
    fn wants() -> Vec<str> { [] }
    /// Access checks while typing, before all required options are present.
    fn autocomplete_rules(data: CommandData, level: u64) -> Option<Rules>;
    /// The event as this type, or `.None` if it is something else.
    fn read(event: Event) -> Option<Self> fails { Error };
    fn rules(x: Self) -> Rules;
}
```

What a bot handles: an enum with [`Commands`](#commands), [`Components`](#components) or [`Modals`](#modals), or one that holds
several of them.

```rust
@derive(discord.Events)
enum Action {
    Command(Slash),
    Click(Click),
    Form(Form),
    Autocomplete(discord.Autocomplete),
    MessageCreate(discord.Message),
    GuildMemberAdd(discord.GuildMember),
}
```

A variant with the name of an `Event` takes that event. The client asks Discord for what they need:
see [`Intents`](#intents). `Event(discord.Event)` at the end takes everything else.

[`run`](#run) reads each event as this type and hands it to your function. The variants are tried from the
top, and what fits none of them is left out.

<h2 id="commands">commands</h2>

```rust
pub fn commands<A: Events>() -> Vec<Command>
```

The commands that an enum describes, to register them or to list them in a `/help`.

<h2 id="rules">Rules</h2>

```rust
pub struct Rules {
    pub guild_only: bool = false,
    pub dm_only: bool = false,
    pub owner_only: bool = false,
    /// What the person needs.
    pub permissions: Permissions = Permissions {},
    /// What the bot needs.
    pub bot_permissions: Permissions = Permissions {},
    /// How many seconds a person waits between uses.
    pub cooldown_s: u64 = 0,
}
```

What must hold before an interaction is handled. It comes from the attributes on the variant.

<h2 id="mentionable">Mentionable</h2>

```rust
pub enum Mentionable { User(User), Role(Role) }
```

A user or a role, for an option that takes either.

<h2 id="fromoption">FromOption</h2>

```rust
pub trait FromOption {
    fn option_type() -> OptionType;
    /// The only values to pick from, or none if any will do.
    fn choices() -> Vec<Choice>;
    /// The value of option `name`, which was given.
    fn from_option(data: CommandData, name: str) -> Self fails { Error };
}
```

A type that an option can have. Implement it to read your own, such as a duration from a text.

<h2 id="fromtarget">FromTarget</h2>

```rust
pub trait FromTarget { fn from_target(data: CommandData) -> Self fails { Error }; }
```

What a menu command can be used on: a `User`, `Member` or `Message`.

<h2 id="componentsattrs">ComponentsAttrs</h2>

```rust
pub struct ComponentsAttrs {
    /// What the id starts with, if it isn't the variant's name in lower case. Keep the old name here
    /// when you rename a variant, so that buttons in old messages still work.
    pub name: str = "",
    pub permission: Permission = .Administrator,
    pub permissions: str = "",
    pub bot_permission: Permission = .Administrator,
    pub bot_permissions: str = "",
    pub guild_only: bool = false,
    pub dm_only: bool = false,
    pub owner_only: bool = false,
    pub cooldown: i64 = 0,
}
```

What `@discord.Components(..)` can say about a variant. See [`CommandsAttrs`](#commandsattrs) for the rules.

<h2 id="components">Components</h2>

```rust
pub trait Components {
    /// The click. Fails if its id isn't one of the enum's.
    fn read(data: ComponentData) -> Self fails { std.NotFound };
    fn rules(x: Self) -> Rules;
}
```

Makes an enum the bot's buttons and menus. Each variant is one, and its fields are kept in the
`custom_id`, so that a click still means something after a restart, or in another process:

```rust
@derive(discord.Components)
enum Click {
    ConfirmBan { who: discord.UserId },
    Cancel,
    PickRoles { picked: Vec<discord.Role> },
}

discord.Button.new(.Danger, Click.ConfirmBan { who }, "Ban")
```

A field can be a `str`, `i64`, `u64`, `bool`, an id such as `UserId`, an enum with [`Choices`](#choices), or
an `Option` of these. An id has room for 100 characters. A `Vec` isn't kept: it is what people
picked in a menu.

**Whoever sees a button can click it**, and what is in the id can be read by anyone. Check who
clicked, with `permission` or in your code, and don't put secrets there.

<h2 id="customid">CustomId</h2>

```rust
pub trait CustomId { fn custom_id(x: Self) -> str; }
```

What a button or menu can have as its id: a text, or an enum with [`Components`](#components).

<h2 id="custom-id">custom_id</h2>

```rust
pub fn custom_id<I: CustomId>(x: I) -> str
```

The id for a button or menu, for the places that take a text:

```rust
discord.StringSelect { custom_id: discord.custom_id(Click.PickColor { picked: [] }), options: [..] }
```

<h2 id="incustomid">InCustomId</h2>

```rust
pub trait InCustomId {
    fn to_part(x: Self) -> str;
    /// `.None` if `to_part` can't have written this.
    fn from_part(move text: str) -> Option<Self>;
}
```

A type that can be kept in a `custom_id`.

<h2 id="picked">Picked</h2>

```rust
pub trait Picked { fn picked(values: Vec<str>, resolved: Resolved) -> Vec<Self> from {}; }
```

What people can pick in a menu of a message.

<h2 id="autocomplete">Autocomplete</h2>

```rust
pub struct Autocomplete {
    /// The command as people type it, such as `tag show`.
    pub command: str,
    /// The option they are in.
    pub option: str,
    /// What they have typed so far.
    pub text: str,
    /// Everything else they have filled in.
    pub data: CommandData,
}
```

Someone is typing in an option with `autocomplete`. Put it into your enum of [`Events`](#events) and
answer with `ctx.respond`.

<h2 id="command-path">command_path</h2>

```rust
pub fn command_path(data: CommandData) -> str
```

A command as people type it, without the slash.

<h2 id="context">Context</h2>

```rust
pub struct Context {
    pub client: view Client,
    pub event: view Event,
    // private fields
}
```

What happened, and the way to answer it.

```rust
fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Ping => ctx.reply("Pong!")?,
        .Report => {
            ctx.defer_reply()?
            ctx.reply(write_report()?)?
        },
    }
}
```

Discord wants the first answer to a command or click within 3 seconds, and only one. The context
remembers whether there was one, so that [`Context.reply`](#context-reply) always does the right thing. Its methods
return nothing. Those of `Context.client` with the same names return the message.

<h3 id="context-interaction">Context.interaction</h3>

```rust
pub fn Context.interaction(ctx: Context) -> view Interaction from { ctx } fails { Error }
```

The command, click or form. Fails for other events.

<h3 id="context-user">Context.user</h3>

```rust
pub fn Context.user(ctx: Context) -> view User from { ctx } fails { Error }
```

Who used the command, clicked, or wrote the message. Fails for events without a person.

<h3 id="context-guild-id">Context.guild_id</h3>

```rust
pub fn Context.guild_id(ctx: Context) -> GuildId fails { Error }
```

The server. Outside of one, the person is told that this only works there.

<h3 id="context-command">Context.command</h3>

```rust
pub fn Context.command(ctx: Context) -> Option<str>
```

The command as people type it, such as `ban` or `tag show`. `.None` for other events.

<h3 id="context-channel-id">Context.channel_id</h3>

```rust
pub fn Context.channel_id(ctx: Context) -> ChannelId fails { Error }
```

The channel. Fails for events that aren't a command, click, form or message.

<h3 id="context-reply">Context.reply</h3>

```rust
pub fn Context.reply<M: IntoMessage>(ctx: Context, message: M) needs { Io } fails { Error }
```

Answers a command, click or form with a message, or replies to a message.

After [`Context.defer_reply`](#context-defer-reply) this fills in the answer, and after an answer it adds another message.
The message is a text, an `Embed` or `MessageOptions`.

<h3 id="context-defer-reply">Context.defer_reply</h3>

```rust
pub fn Context.defer_reply(ctx: Context, ephemeral: bool = false) needs { Io } fails { Error }
```

Shows "thinking…", and gives you 15 minutes for [`Context.reply`](#context-reply). Call it first if the work may
take longer than 3 seconds. If only the person should see the answer, `ephemeral` must be true here.

<h3 id="context-edit-reply">Context.edit_reply</h3>

```rust
pub fn Context.edit_reply<M: IntoEdit>(ctx: Context, edit: M) needs { Io } fails { Error }
```

Changes the answer.

<h3 id="context-delete-reply">Context.delete_reply</h3>

```rust
pub fn Context.delete_reply(ctx: Context) needs { Io } fails { Error }
```

Deletes the answer.

<h3 id="context-follow-up">Context.follow_up</h3>

```rust
pub fn Context.follow_up<M: IntoMessage>(ctx: Context, message: M) needs { Io } fails { Error }
```

Sends another message after the answer.

<h3 id="context-update">Context.update</h3>

```rust
pub fn Context.update<M: IntoEdit>(ctx: Context, edit: M) needs { Io } fails { Error }
```

Changes the message with the button or menu that was used.

<h3 id="context-defer-update">Context.defer_update</h3>

```rust
pub fn Context.defer_update(ctx: Context) needs { Io } fails { Error }
```

Accepts a click without a visible answer, and gives you 15 minutes for [`Context.update`](#context-update).

<h3 id="context-show-modal">Context.show_modal</h3>

```rust
pub fn Context.show_modal<M: IntoModal>(ctx: Context, form: M) needs { Io } fails { Error }
```

Opens a form: a `Modal`, or an enum with [`Modals`](#modals). It must be the first answer.

<h3 id="context-respond">Context.respond</h3>

```rust
pub fn Context.respond<C: IntoChoice>(ctx: Context, choices: [C]) needs { Io } fails { Error }
```

Answers an [`Autocomplete`](#autocomplete) with up to 25 suggestions: texts, or `Choice`s with a value that differs
from what people read.

<h2 id="intochoice">IntoChoice</h2>

```rust
pub trait IntoChoice { fn into_choice(x: Self) -> Choice; }
```

What can be suggested: a text, or a `Choice`.

<h2 id="fake">Fake</h2>

```rust
pub struct Fake {
    // private fields
}
```

Discord without the network: a real [`Client`](#client) that is connected to a scripted server.

Commands are plain values, so a test can hand one to your function and look at the answer:

```rust
let fake = discord.Fake.new()?
defer fake.close()
on_command(fake.context(), .Ping)?
assert fake.reply().content == "Pong!"
```

[`Fake.run`](#fake-run) types the command instead, and goes the whole way: reading the options, checking the
rules, and telling the person about errors.

Rate limits, retries and reconnects run the same code as in production. `api` and `gateway` make
things go wrong, and `sent` has every request.

<h3 id="fake-new">Fake.new</h3>

```rust
pub fn Fake.new(options: Options = Options {}, strict: bool = false) -> Fake fails { discord.Error }
```

Makes a fake. With `strict`, a second first answer to one interaction fails with code 40060, as on Discord.

<h3 id="fake-close">Fake.close</h3>

```rust
pub fn Fake.close(move f: Fake)
```

Frees the fake. Write `defer fake.close()` right after making it.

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
pub fn Fake.message(f: Fake, content: str) -> discord.Event
```

The event of a person writing `content` in channel 100 of server 200.

<h3 id="fake-command">Fake.command</h3>

```rust
pub fn Fake.command(f: Fake, name: str, options: str = "[]") -> discord.Event
```

The event of that person using a slash command. `options` are as Discord sends them, such as
`[{"name":"text","type":3,"value":"hi"}]`.

<h3 id="fake-click">Fake.click</h3>

```rust
pub fn Fake.click<I: CustomId>(f: Fake, button: I, values: Vec<str> = []) -> Event
```

The event of that person clicking a button, or picking `values` in a menu. The button is an enum with
[`Components`](#components), or an id.

<h3 id="fake-submit">Fake.submit</h3>

```rust
pub fn Fake.submit<M: IntoModal>(f: Fake, form: M) -> Event
```

The event of that person sending a form with these values. Files are left out.

<h3 id="fake-allow">Fake.allow</h3>

```rust
pub fn Fake.allow(f: Fake, list: Vec<Permission>)
```

Gives the person these permissions, and no others. They have none at first.

<h3 id="fake-allow-bot">Fake.allow_bot</h3>

```rust
pub fn Fake.allow_bot(f: Fake, list: Vec<Permission>)
```

Gives the bot these permissions, and no others. It has all at first.

<h3 id="fake-leave-server">Fake.leave_server</h3>

```rust
pub fn Fake.leave_server(f: Fake)
```

Moves the person into direct messages with the bot.

<h3 id="fake-context">Fake.context</h3>

```rust
pub fn Fake.context(f: Fake) -> Context from { f }
```

A context to call your own function with, as if that person had used a command.

<h3 id="fake-handle">Fake.handle</h3>

```rust
pub fn Fake.handle<A: Events, E: Failure + std.Show>(f: Fake, event: Event, on: (Context, A) -> Result<(), E>) needs { Io }
```

Lets the bot handle an event, as [`Client.handle`](#client-handle) does.

<h3 id="fake-run">Fake.run</h3>

```rust
pub fn Fake.run<A: Events, E: Failure + std.Show>(f: Fake, typed: str, on: (Context, A) -> Result<(), E>) needs { Io } fails { Error }
```

Types a command and lets the bot handle it, from reading its options to telling the person about
errors:

```rust
fake.allow([.BanMembers])
fake.run("/ban who:@500 reason:spam") { ctx, command => try on_command(ctx, command) }?
assert fake.reply().content == "Banned user500."
```

Users, roles, channels and files are given by an id, and exist. This fails if Discord wouldn't let the
person send the command, or if [`run`](#run) would refuse to start.

<h3 id="fake-typing">Fake.typing</h3>

```rust
pub fn Fake.typing(f: Fake, typed: str) -> Event
```

The event of that person typing in the last option of a command, for [`Autocomplete`](#autocomplete).

<h3 id="fake-reply">Fake.reply</h3>

```rust
pub fn Fake.reply(f: Fake) -> Said
```

What the bot said last, or an empty text if it said nothing.

<h3 id="fake-form">Fake.form</h3>

```rust
pub fn Fake.form(f: Fake) -> Option<Modal>
```

The form that the bot opened last.

<h3 id="fake-suggestions">Fake.suggestions</h3>

```rust
pub fn Fake.suggestions(f: Fake) -> Vec<str>
```

The names that the bot suggested last.

<h2 id="said">Said</h2>

```rust
pub struct Said {
    pub content: str = "",
    pub embeds: Vec<Embed> = [],
    pub components: Vec<Component> = [],
    /// The names of the files that came with it.
    pub files: Vec<str> = [],
    /// Whether only the person sees it.
    pub ephemeral: bool = false,
}
```

What the bot said, as far as tests look at it.

<h2 id="modalsattrs">ModalsAttrs</h2>

```rust
pub struct ModalsAttrs {
    /// What the id starts with, if it isn't the variant's name in lower case.
    pub name: str = "",
    /// What is over the form, if it isn't the comment. At most 45 characters.
    pub title: str = "",
    pub permission: Permission = .Administrator,
    pub permissions: str = "",
    pub bot_permission: Permission = .Administrator,
    pub bot_permissions: str = "",
    pub guild_only: bool = false,
    pub dm_only: bool = false,
    pub owner_only: bool = false,
    pub cooldown: i64 = 0,

    /// Keeps the field in the form's `custom_id` instead of asking for it. The person can read it.
    pub state: bool = false,
    /// What is over the input, if it isn't the comment. At most 45 characters.
    pub label: str = "",
    /// Smaller text under the label.
    pub description: str = "",
    /// Shown until something is filled in.
    pub placeholder: str = "",
    /// Several lines of text instead of one.
    pub paragraph: bool = false,
    pub min_length: i64 = 0,
    pub max_length: i64 = 0,
    /// How many to pick or upload, for a `Vec`.
    pub min: i64 = 0,
    pub max: i64 = 0,
    /// Something must be picked, though the field is an `Option` or a `Vec`.
    pub required: bool = false,
    /// Which kinds of channel to offer, such as `"GuildText | GuildVoice"`.
    pub channels: str = "",
    /// Which files to offer: `image`, `video`, `audio` or endings, as in `"image .pdf"`.
    pub file_types: str = "",
}
```

What `@discord.Modals(..)` can say about a form, on its variant, or about an input, on its field.
See [`CommandsAttrs`](#commandsattrs) for the rules.

<h2 id="modals">Modals</h2>

```rust
pub trait Modals {
    /// The form that was sent. Fails with `std.NotFound` if its id isn't one of the enum's.
    fn read(data: ModalData) -> Self fails { std.NotFound, Error };
    fn rules(x: Self) -> Rules;
}
```

Makes an enum the bot's forms. Each variant is one, and its fields are the inputs:

```rust
@derive(discord.Modals)
enum Form {
    /// Report someone
    Report {
        @discord.Modals(state)
        who: discord.UserId,
        /// What happened?
        @discord.Modals(paragraph, max_length: 500)
        what: str,
    },
}

ctx.show_modal(Form.Report { who, what: "" })?
```

The form opens with the values you give it, and comes back as the same variant with what the person
wrote. An input is a `str`, a `bool` for a checkbox, an enum with [`Choices`](#choices) for a menu, or a
`User`, `Member`, `Role`, `Channel`, [`Mentionable`](#mentionable) or `Attachment` in an `Option` or
`Vec`. Discord allows five.

<h2 id="intomodal">IntoModal</h2>

```rust
pub trait IntoModal { fn into_modal(x: Self) -> Modal; }
```

What can be opened as a form: a `Modal`, or an enum with [`Modals`](#modals).

<h2 id="inputoptions">InputOptions</h2>

```rust
pub struct InputOptions {
    pub custom_id: str,
    pub required: bool = false,
    pub placeholder: str = "",
    pub paragraph: bool = false,
    pub min_length: Option<u64> = .None,
    pub max_length: Option<u64> = .None,
    pub min_values: u64 = 0,
    pub max_values: u64 = 1,
    pub channel_types: Vec<ChannelType> = [],
    pub file_types: Vec<str> = [],
}
```

What the attributes of an input say.

<h2 id="forminput">FormInput</h2>

```rust
pub trait FormInput {
    fn input(now: Vec<Self>, options: InputOptions) -> Component;
    fn sent(data: ModalData, custom_id: str) -> Vec<Self>;
}
```

A type that a form can ask for. It always handles a list, which has one value at most unless the
field is a `Vec`.

<h2 id="register">Register</h2>

```rust
pub enum Register {
    /// Nowhere. Do it yourself with Client.register.
    No,
    /// Everywhere.
    Global,
    /// In one server, for trying things out. They don't get in the way of the global ones, but if both are
    /// there, people see each command twice.
    Guild(GuildId),
}
```

Where to register the bot's commands when it starts.

<h2 id="translation">Translation</h2>

```rust
pub struct Translation {
    /// Such as `de` or `pt-BR`.
    pub locale: str,
    /// The names and descriptions of commands: see translate.
    pub commands: Map<str, str> = Map.new(),
    /// What the bot says by itself.
    pub words: Words = Words {},
}
```

The bot in another language.

<h2 id="registration">Registration</h2>

```rust
pub struct Registration {
    /// New or changed.
    pub changed: Vec<str> = [],
    pub removed: Vec<str> = [],
    /// Discord has them, and the bot doesn't. They were left alone.
    pub others: Vec<str> = [],
}
```

What [`Client.register`](#client-register) did, by the names of the commands.

<h2 id="translate">translate</h2>

```rust
pub fn translate(mut commands: Vec<Command>, t: Translation) fails { Error }
```

Fills in the names and descriptions of commands in another language. `Options.translations` does this
when the bot starts.

The keys are what people type: `ban` is the name of a command, `ban reason` of its option, and
`tag show name` of an option of a subcommand. Add `.description` for the description, and
`=value` for a choice, as in `mute unit=minutes`. A file with such a JSON object for each language
can be read with `std.json.decode`.

<h2 id="reshard">Reshard</h2>

```rust
pub struct Reshard {
    /// How often to ask Discord whether it is time. The default is 8 hours, and 0 never grows.
    pub check_every_ms: u64 = 28_800_000,
    /// How full the shards may get, in percent.
    pub at_percent: u64 = 80,
    /// How long new shards must go without news of another server before they count as ready.
    pub settle_ms: u64 = 5_000,
}
```

How a bot with `Shards.Auto` grows.

Discord allows 2500 servers on a shard. When the shards are nearly full, the client connects more of
them next to the old ones. The old ones go on until all new ones are ready. Then the new ones take over
at once. An event that arrives in that moment can be missed, or come twice.

If the process has too few threads for both, which is the case from about 70 shards, the old ones stop
first, and the bot misses what happens until the new ones are connected.

<h2 id="refusal">Refusal</h2>

```rust
pub enum Refusal {
    GuildOnly,
    DmOnly,
    OwnerOnly,
    /// What the person lacks.
    MissingPermissions(Vec<Permission>),
    /// What the bot lacks.
    BotMissingPermissions(Vec<Permission>),
    Cooldown { until: std.time.Timestamp },
    /// Discord still shows a command that the bot doesn't have.
    UnknownCommand,
    /// The handler failed. The reason is in the log, and not for everyone.
    Failed,
}
```

Why the bot itself says no.

<h2 id="words">Words</h2>

```rust
pub struct Words {
    pub guild_only: str = "This only works in a server.",
    pub dm_only: str = "This only works in direct messages.",
    pub owner_only: str = "Only the bot's owner can do this.",
    pub missing_permissions: str = "You need the permission {}.",
    pub bot_missing_permissions: str = "I need the permission {}.",
    pub cooldown: str = "Try again {}.",
    pub unknown_command: str = "This command isn't available any more.",
    pub failed: str = "Something went wrong.",
}
```

What the bot says when it refuses. `{}` is where the permissions or the time go.

<h3 id="words-say">Words.say</h3>

```rust
pub fn Words.say(w: Words, r: Refusal) -> str
```

The words for a refusal.

<h2 id="failure">Failure</h2>

```rust
pub trait Failure {
    /// What to tell the person, if nothing went wrong and the bot just says no. `.None` is a fault:
    /// it is logged, and the person reads that something went wrong.
    fn refusal(e: Self) -> Option<str>;
}
```

What a handler fails with. `Error` is one, and your own type can be, too:

```rust
impl discord.Failure for MyError {
    fn refusal(e: Self) -> Option<str> { match e { .Discord(d) => discord.Failure.refusal(d), _ => .None } }
}
```

<h2 id="run">run</h2>

```rust
pub fn run<A: Events, E: Failure + std.Show>(options: Options = Options {}, on: (Context, A) -> Result<(), E>) -> u8 needs { Io, std.sys.Env }
```

Runs a bot. It logs in with the token in the environment variable `DISCORD_TOKEN`, tells Discord about
your commands, and calls your function whenever someone uses one:

```rust
pub fn main() -> u8 {
    provide { discord.Live } {
        discord.run { ctx, command => try on_command(ctx, command) }
    }
}
```

The result is the program's exit status: 0 after [`Client.stop`](#client-stop), or 1 if going on is impossible, with
the reason on standard error. [`Options`](#options) go in front of your function:
`discord.run(discord.Options { .. }) { .. }`.

Up to `Options.concurrency` events are handled at once: they start in the order in which they arrive,
and a slow one doesn't hold up the others. Services of your own that your function uses must be
`shareable`.

A program that uses this can also be started with `try`, to use a command without Discord, or with
`check`, to test the login: see [`try_out`](#try-out) and [`Client.check_login`](#client-check-login).

<h2 id="exit-code">exit_code</h2>

```rust
pub fn exit_code(result: Result<(), Error>) -> u8 needs { std.sys.Stdio }
```

Turns a result into an exit status for `main`, and prints the error if there is one.

<h2 id="token-from-env">token_from_env</h2>

```rust
pub fn token_from_env() -> std.Redacted<str> needs { std.sys.Env } fails { Error }
```

The token in the environment variable `DISCORD_TOKEN`.

<h2 id="endpoint">Endpoint</h2>

```rust
pub struct Endpoint {
    /// From the app's page in the Developer Portal. It isn't secret.
    pub public_key: str,
    pub port: u16 = 8080,
    pub path: str = "/interactions",
    /// Listens on every address of the machine, as a container needs. Otherwise only programs on the same
    /// machine can connect, such as the server with the certificate in front.
    pub public: bool = false,
}
```

Where Discord sends interactions.

<h2 id="serve">serve</h2>

```rust
pub fn serve<A: Events, E: Failure + std.Show>(endpoint: Endpoint, options: Options = Options {}, on: (Context, A) -> Result<(), E>) -> u8 needs { Io, std.sys.Env, std.sys.Net, std.sys.Poll }
```

Runs a bot that gets its commands, clicks and forms over HTTP. It needs no connection to Discord's
gateway, and gets no other events. Everything else is as with [`run`](#run):

```rust
discord.serve(discord.Endpoint { public_key }) { ctx, command => try on_command(ctx, command) }
```

Then set the address, such as `https://example.com/interactions`, as **Interactions Endpoint URL** in
the Developer Portal. Discord needs `https://`, so put a server with a certificate in front.

Requests that Discord didn't sign are refused, and so is one that comes again. If several processes
share the work, give them a store that they share.

<h2 id="web">Web</h2>

```rust
pub layer Web(client: view Client, key: Verifier, move path: str): http.App needs { discord.store.Store, std.sys.Clock }
```

The endpoint as a part of your own web server. It puts what Discord sends into the client's queue, and
[`Client.work`](#client-work) handles it. See [`Client.receive`](#client-receive) to do the same in a route of your own.

<h2 id="try-out">try_out</h2>

```rust
pub fn try_out<A: Events, E: Failure + std.Show>(options: Options, words: Vec<str>, on: (Context, A) -> Result<(), E>) -> u8 needs { Io }
```

Uses one command without Discord and without a token, and prints what the bot says. [`run`](#run) does this
if the program is started with `try`:

```sh
blood run -- try "/roll sides:20"
```

The person has all permissions. Without a command, this lists them all. Everything else your function
does is real, such as writing to your database.

{% endraw %}
