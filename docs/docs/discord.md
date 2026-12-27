---
title: discord
description: "Reference for discord in Blood: running a bot, its commands, buttons and forms, and the fake for tests."
nav_order: 1
nav_exclude: true
redirect_from: /reference/discord.html
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord

Guide: [Start here](../guides/) · [Cheat sheet](../guides/cheat-sheet.html) · [Tests](../guides/testing.html)

A Discord bot library.

Blood is pre-alpha, and its cryptography and TLS are unaudited, so this isn't for production yet.

- `cli.run` starts a bot and hands events to your function.
- [`SlashCommand`](#slashcommand) makes a struct a command. [`Components`](#components) and [`Modals`](#modals) describe buttons and forms.
- [`Events`](#events) makes an enum the list of everything the bot handles.
- [`Context`](#context) answers, and [`Context.api`](#context-api) does everything else on Discord.
- [`Fake`](#fake) stands in for Discord, to test bots without a network.

The parts can be used alone: `discord.rest` is the HTTP API, and `discord.gateway` one event
connection.

**Contents:** [`Io`](#io), [`Live`](#live), [`Host`](#host), [`Options`](#options), [`Intents`](#intents), [`Cached`](#cached), [`Shards`](#shards), [`Client`](#client), [`shard_of`](#fn-shard_of), [`CacheRule`](#cacherule), [`CacheItem`](#cacheitem), [`CacheFilter`](#cachefilter), [`ChoicesAttrs`](#choicesattrs), [`Choices`](#choices), [`options`](#fn-options), [`Collector`](#collector), [`SlashCommandAttrs`](#slashcommandattrs), [`Menu`](#menu), [`SlashCommand`](#slashcommand), [`Events`](#events), [`commands`](#fn-commands), [`Rules`](#rules), [`Mentionable`](#mentionable), [`FromOption`](#fromoption), [`FromTarget`](#fromtarget), [`ComponentsAttrs`](#componentsattrs), [`Components`](#components), [`CustomId`](#customid), [`custom_id`](#fn-custom_id), [`InCustomId`](#incustomid), [`Picked`](#picked), [`Autocomplete`](#autocomplete), [`command_path`](#fn-command_path), [`Context`](#context), [`Answer`](#answer), [`ReplyOptions`](#replyoptions), [`IntoChoice`](#intochoice), [`Fake`](#fake), [`Said`](#said), [`ModalsAttrs`](#modalsattrs), [`Modals`](#modals), [`IntoModal`](#intomodal), [`InputOptions`](#inputoptions), [`FormInput`](#forminput), [`Outcome`](#outcome), [`Blocked`](#blocked), [`Invalid`](#invalid), [`Observer`](#observer), [`Unresharded`](#unresharded), [`Notice`](#notice), [`Register`](#register), [`Translation`](#translation), [`Registration`](#registration), [`translate`](#fn-translate), [`Reshard`](#reshard), [`Endpoint`](#endpoint), [`Web`](#web), [`VoiceServer`](#voiceserver), [`VoiceOptions`](#voiceoptions), [`discord`](#discord-cli-run)
{: .contents }

<h2 id="io">Io</h2>

```rust
pub bundle Io = { http.Client, discord.gateway.Io, std.tasks.Tasks, std.sys.Stdio, CacheFilter, Observer }
```

Everything a bot may use: Discord, the clock, random numbers and standard error. Write
`needs { discord.Io }` on functions that answer someone or call the client.

<h2 id="live">Live</h2>

```rust
pub bundle Live = { http.Client.Host, discord.store.Memory, CacheFilter.KeepAll, Observer.Log }
```

The real thing, for `provide` in `main`. What the bot remembers is kept in memory.

<h2 id="host">Host</h2>

```rust
pub bundle Host = { http.Client.Host, CacheFilter.KeepAll, Observer.Log }
```

[`Live`](#live) without a store, for use with another one, such as `discord.redis.Live(url)`.

<h2 id="options">Options</h2>

```rust
pub struct Options {
    /// Which events to get.
    pub intents: Intents = .Auto,
    /// How many events are handled at once. They are taken in the order in which they arrive, but one
    /// taken later can start or end first. With 1, each waits for the one before it.
    ///
    /// Each takes a thread for as long as your function runs, and Blood gives a process about 256, of
    /// which every shard takes one too.
    pub concurrency: u64 = 32,
    /// Where to tell Discord about the commands when the bot starts. Only changes are sent. Give this to one
    /// process of the bot only, or to none and call Client.register in a step of your own: two versions
    /// that both register undo each other's commands.
    pub register: Register = .No,
    /// When registering, also deletes the commands that Discord has and the bot doesn't.
    pub remove_other_commands: bool = false,
    /// The commands in other languages.
    pub translations: Vec<Translation> = [],
    pub shards: Shards = .Auto,
    /// How the bot adds shards while it runs.
    pub reshard: Reshard = Reshard {},
    /// What to show next to the bot's name from the start.
    pub presence: Option<discord.Presence> = .None,
    /// What to keep in the store, so that `guild`, `channel` and the like rarely ask Discord. Nothing, unless
    /// you say: then they ask Discord each time. Each kind needs an intent, which Intents.Auto adds: see
    /// Cached.
    pub cache: Vec<Cached> = [],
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

A bot. `cli.run` makes one for you. Make it yourself if something else needs it, too:

```rust
let client = discord.Client.new(token, discord.Options { register: .Global })?
defer client.close()
client.run { ctx, event => try on_event(ctx, event) }?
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

<h3 id="client-for_each_event">Client.for_each_event</h3>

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
[`Client.next_event`](#client-next_event), by as many tasks as you like.

[`Client.run`](#client-run) does both. A client connects once. Make a new one to connect again.

<h3 id="client-next_event">Client.next_event</h3>

```rust
pub fn Client.next_event(c: Client) -> Option<discord.Event>
```

Waits for the next event. `.None` once the client has stopped.

<h3 id="client-stop">Client.stop</h3>

```rust
pub fn Client.stop(c: Client)
```

Makes [`Client.run`](#client-run) return, after handling the events that are already waiting. The bot goes offline.

<h3 id="client-is_stopping">Client.is_stopping</h3>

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

<h3 id="client-latency_ms">Client.latency_ms</h3>

```rust
pub fn Client.latency_ms(c: Client) -> Option<u64>
```

The time Discord takes to answer a heartbeat, on average over the shards. `.None` in the first
minute.

<h3 id="client-api">Client.api</h3>

```rust
pub fn Client.api(c: Client) -> view discord.rest.Client from { c }
```

Everything a bot can ask of Discord, under the names that Discord's documentation has.

<h3 id="client-application_id">Client.application_id</h3>

```rust
pub fn Client.application_id(c: Client) -> discord.ApplicationId needs { Io } fails { discord.Error }
```

The bot's application id. Asks Discord if the bot isn't connected yet.

<h3 id="client-set_presence">Client.set_presence</h3>

```rust
pub fn Client.set_presence(c: Client, presence: discord.Presence) fails { discord.Error }
```

Changes what people see next to the bot's name, on every shard of this process. A change that hasn't gone
out yet is replaced by a newer one. Fails with `Error.NotSent` if no shard is running or the
command is too large.

<h3 id="client-request_guild_members">Client.request_guild_members</h3>

```rust
pub fn Client.request_guild_members(c: Client, guild: discord.GuildId, request: discord.gateway.MemberRequest = discord.gateway.MemberRequest {}) fails { discord.Error }
```

Asks for members of a server. They arrive as `Event.GuildMembersChunk`. See [`Client.fetch_members`](#client-fetch_members)
to wait for them. Fails with `Error.Invalid` for a request that Discord would refuse, and with
`Error.NotSent` if the server's shard isn't running here or has too many commands waiting.

<h3 id="client-request_soundboard_sounds">Client.request_soundboard_sounds</h3>

```rust
pub fn Client.request_soundboard_sounds(c: Client, guild: discord.GuildId) fails { discord.Error }
```

Asks for a server's soundboard sounds. They arrive as `Event.SoundboardSounds`.

<h3 id="client-request_channel_info">Client.request_channel_info</h3>

```rust
pub fn Client.request_channel_info(c: Client, guild: discord.GuildId) fails { discord.Error }
```

Asks for the status of a server's voice channels. It arrives as `Event.ChannelInfo`.

<h3 id="client-guild_ids">Client.guild_ids</h3>

```rust
pub fn Client.guild_ids(c: Client) -> Vec<discord.GuildId>
```

The servers that the bot is in, on the shards of this process.

<h3 id="client-guild">Client.guild</h3>

```rust
pub fn Client.guild(c: Client, id: discord.GuildId) -> discord.Guild needs { Io } fails { discord.Error }
```

A server, from the cache or else from Discord. Both have the same parts: what a [`CacheRule`](#cacherule) leaves
out of the cache is also left out of what Discord sends.

<h3 id="client-channel">Client.channel</h3>

```rust
pub fn Client.channel(c: Client, id: discord.ChannelId) -> discord.Channel needs { Io } fails { discord.Error }
```

A channel or thread, from the cache or else from Discord, with the same parts either way.

<h3 id="client-member">Client.member</h3>

```rust
pub fn Client.member(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.Member needs { Io } fails { discord.Error }
```

A member of a server, from the cache or else from Discord, with the same parts either way.

<h3 id="client-message">Client.message</h3>

```rust
pub fn Client.message(c: Client, channel: discord.ChannelId, id: discord.MessageId) -> discord.Message needs { Io } fails { discord.Error }
```

A message as it is now, from the cache or else from Discord, with the same parts either way. The cache
doesn't count reactions. For one that was deleted, see [`Client.deleted_message`](#client-deleted_message).

<h3 id="client-deleted_message">Client.deleted_message</h3>

```rust
pub fn Client.deleted_message(c: Client, channel: discord.ChannelId, id: discord.MessageId) -> Option<discord.Message> needs { Io }
```

What a message said that was deleted while it was in the cache, for an hour unless a [`CacheRule`](#cacherule) says
otherwise. Discord doesn't keep it.

<h3 id="client-voice_state">Client.voice_state</h3>

```rust
pub fn Client.voice_state(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.VoiceState needs { Io } fails { discord.Error }
```

In which voice channel a user is, from the cache or else from Discord, with the same parts either way.
Fails with `is_not_found` if they are in none.

<h3 id="client-presence">Client.presence</h3>

```rust
pub fn Client.presence(c: Client, guild: discord.GuildId, user: discord.UserId) -> Option<discord.PresenceUpdate> needs { Io }
```

Whether a user is online, and what they are doing. Only from the cache, because Discord can't be
asked. `.None` usually means offline.

<h3 id="client-collector">Client.collector</h3>

```rust
pub fn Client.collector(c: Client) -> Collector
```

Starts to collect events. They still reach [`Client.run`](#client-run) and [`Client.next_event`](#client-next_event) too.

<h3 id="client-wait_for">Client.wait_for</h3>

```rust
pub fn Client.wait_for(c: Client, timeout_ms: u64, filter: discord.Event -> bool) -> Option<discord.Event> needs { std.sys.Clock }
```

Waits up to `timeout_ms` for an event that `filter` accepts, such as the answer to a question or
a click on a button that was just sent. `.None` if there was none.

```rust
let answer = client.wait_for(60_000) { event => is_from(event, user) }
```

Events from before the call don't count. If something could happen between two calls, use
[`Client.collector`](#client-collector).

In a handler this works too, but the handler keeps one of the `Options.concurrency` places while it waits.
When as many people as there are places are being asked something, the bot handles nothing else until one
of them answers. For questions to many people, describe the buttons with [`Components`](#components) instead: their ids
remember what they are about, so nothing has to wait.

<h3 id="client-fetch_members">Client.fetch_members</h3>

```rust
pub fn Client.fetch_members(c: Client, guild: discord.GuildId, request: discord.gateway.MemberRequest = discord.gateway.MemberRequest {}, timeout_ms: u64 = 30_000) -> Vec<discord.Member> needs { std.sys.Clock } fails { discord.Error }
```

Asks for members of a server and waits for them. Without a `request` it is everyone, which needs
the `GuildMembers` intent, and which Discord allows once in 30 seconds for each server.

The client must be connected, and run the server's shard. `timeout_ms` is for each part of up to
1000 members. `get_members` and `search_members` of `ctx.api()` work without a connection. Matching chunks go to the caller and any active collectors. To receive
chunks in the ordinary event loop instead, use [`Client.request_guild_members`](#client-request_guild_members).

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
let _ = client.register(discord.commands<Bot>(), .Global)?
```

Commands that aren't in the list stay, unless `remove_others` is true. People see a change at once,
though their app may have to be restarted.

<h3 id="client-shard_count">Client.shard_count</h3>

```rust
pub fn Client.shard_count(c: Client) -> u64
```

How many shards the bot has, over all of its processes.

<h3 id="client-run">Client.run</h3>

```rust
pub fn Client.run<A: Events, E: std.Show>(c: Client, on: (Context, A) -> Result<(), E>) needs { Io } fails { Error }
```

Connects to Discord and calls your function for every event until [`Client.stop`](#client-stop). `cli.run` does
this for a program of its own. Up to `Options.concurrency` events are handled at once: they are
taken in the order in which they arrive, and a slow one doesn't hold up the others. Services of your own
that your function uses must be `shareable`.

<h3 id="client-work">Client.work</h3>

```rust
pub fn Client.work<A: Events, E: std.Show>(c: Client, on: (Context, A) -> Result<(), E>) needs { Io }
```

Handles waiting events until the client stops, as many at once as `Options.concurrency` says.
[`Client.run`](#client-run) does this next to the connection.

<h3 id="client-prepare">Client.prepare</h3>

```rust
pub fn Client.prepare<A: Events>(c: Client) needs { Io } fails { Error }
```

Checks that `A` and the options can work, and only then registers the commands if the options say so.
The [`Observer`](#observer) hears what changed. [`Client.run`](#client-run) and [`Client.serve`](#client-serve) do this first.

<h3 id="client-handle">Client.handle</h3>

```rust
pub fn Client.handle<A: Events, E: std.Show>(c: Client, event: Event, on: (Context, A) -> Result<(), E>) -> Outcome<E> needs { Io }
```

Handles one event: reads it as `A`, checks its [`Rules`](#rules) and calls `on`. [`Client.work`](#client-work) does this for
every event. Call it yourself for events that arrive some other way.

It never answers by itself. What became of the event is the result, and the [`Observer`](#observer) hears about
all that wasn't handled. If a rule doesn't hold, or the event can't be read, `on` gets the
`Blocked` or `Invalid` variant of `A` if it has one, with the same context.

<h3 id="client-serve">Client.serve</h3>

```rust
pub fn Client.serve<A: Events, E: std.Show>(c: Client, endpoint: Endpoint, on: (Context, A) -> Result<(), E>) needs { Io, std.sys.Net, std.sys.Poll } fails { Error }
```

Gets commands, clicks and forms over HTTP instead of the gateway, and calls your function for each until
[`Client.stop`](#client-stop). The bot gets no other events. Set the address, such as `https://example.com/interactions`,
as **Interactions Endpoint URL** in the Developer Portal. Discord needs `https://`, so put a server with
a certificate in front.

Requests that Discord didn't sign are refused, and so is one that comes again. If several processes
share the work, give them a store that they share. `cli.serve` does this for a program of its own.

<h3 id="client-claim">Client.claim</h3>

```rust
pub fn Client.claim(c: Client, event: Event) -> bool needs { discord.store.Store, std.sys.Clock, std.sys.Random } fails { Error }
```

Marks an interaction as taken. False if it was already, in any process that shares the store. Other
events can't be told apart, and are always new.

<h3 id="client-receive">Client.receive</h3>

```rust
pub fn Client.receive(c: Client, key: Verifier, req: http.Request) -> http.Response needs { discord.store.Store, std.sys.Clock, std.sys.Random, Observer }
```

Checks a request with an interaction, and puts it into the queue for [`Client.work`](#client-work). The answer goes to
Discord on its own, so the request gets status 202 at once.

<h3 id="client-join_voice">Client.join_voice</h3>

```rust
pub fn Client.join_voice(c: Client, guild: GuildId, channel: ChannelId, options: VoiceOptions = VoiceOptions {}) -> VoiceServer needs { std.sys.Clock } fails { Error }
```

Lets the bot into a voice channel, or moves it there from another one of the server, and returns where the voice
server is. The package `discord.voice` does this for you, and plays sound: this is for a voice connection of
your own.

Discord doesn't say why it lets a bot in or not. If the channel is full, or the bot doesn't have the `Connect`
permission, this fails with `Error.Network` after `timeout_ms`. A bot that was in another channel stays there.

The client must be connected, and needs the `GuildVoiceStates` intent.

<h3 id="client-leave_voice">Client.leave_voice</h3>

```rust
pub fn Client.leave_voice(c: Client, guild: GuildId) fails { Error }
```

Takes the bot out of the voice channel that it is in. `discord.voice.leave` does this too, and ends the call.

<h2 id="fn-shard_of">shard_of</h2>

```rust
pub fn shard_of(guild: discord.GuildId, total: u64) -> u64
```

The shard that gets a server's events.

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

Provide it inside `discord.Live`: `provide { discord.Live } { provide { OnlyVoice } { discord.cli.run { .. } } }`.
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
    /// Sends a number instead. Then all variants need one, and the option is a whole number for Discord.
    pub number: i64 = 0,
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

<h2 id="fn-options">options</h2>

```rust
pub fn options<T: Choices>() -> Vec<SelectOption>
```

The choices of `T` for a menu, in the order of its variants.

<h2 id="collector">Collector</h2>

```rust
pub struct Collector {
    // private fields
}
```

Sees every event from the moment it was made, as the bot's own handling does.

```rust
let votes = client.collector()
defer votes.close()
while votes.next(60_000) { event => is_vote(event, poll) } is .Some(vote) { .. }
```

Look at [`Client.wait_for`](#client-wait_for) if one event is enough.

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

<h2 id="slashcommandattrs">SlashCommandAttrs</h2>

```rust
pub struct SlashCommandAttrs {
    /// What people type, if it isn't the name of the struct or field in lower case.
    pub name: str = "",

    /// Who can use the command at first. Discord hides it from the others, and a server's admins can change
    /// that for a role, a person or a channel. Discord knows no such rule for a subcommand, so over the struct
    /// of one it is the bot that checks. Implies `guild_only`.
    pub permission: Permission = .Administrator,
    /// Like `permission`, for several: `"BanMembers | KickMembers"`.
    pub permissions: str = "",
    /// Only in servers.
    pub guild_only: bool = false,
    /// Only in direct messages with the bot.
    pub dm_only: bool = false,
    /// Only for adults, in channels marked as such.
    pub nsfw: bool = false,
    /// People can also install the app for themselves, and use the command anywhere.
    pub user_install: bool = false,
    /// Puts the command in the menu of users or messages. The struct has one field for what it was
    /// used on: a User, Member or Message.
    pub menu: Menu = .User,

    /// The least and the greatest number. The default of the option has to fit, too.
    pub min: i64 = 0,
    pub max: i64 = 0,
    /// How long a text may be, and the default of the option.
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

What `@discord.SlashCommand(..)` can say about a command, over its struct or enum, or about an option, over its
field.

Everything is optional. The compiler refuses what Discord would refuse, and what makes no sense
for the type of the option.

<h2 id="menu">Menu</h2>

```rust
pub enum Menu { User, Message }
```

Where a command shows up, if it isn't a slash command.

<h2 id="slashcommand">SlashCommand</h2>

```rust
pub trait SlashCommand {
    /// What to register with Discord.
    fn command() -> Command;
    /// The options that someone has filled in, or `.None` if they used a subcommand that isn't in the enum.
    /// `level` is 0 for a command, and 1 or 2 for what is inside one.
    fn read(data: CommandData, level: u64) -> Option<Self> fails { Invalid };
    /// What the bot checks, which leaves out the permissions of a whole command: see SlashCommandAttrs.permission.
    fn rules(x: Self, level: u64) -> Rules;
    /// The rules while someone is typing, when not all options are there yet.
    fn typing(data: CommandData, level: u64) -> Rules;
}
```

Makes a struct a slash command. Its fields are the options, and the comments are what people read:

```rust
/// Bans someone
@derive(discord.SlashCommand)
@discord.SlashCommand(permission: .BanMembers)
struct Ban {
    /// Who to ban
    who: discord.User,
    /// How many days of messages to delete
    @discord.SlashCommand(max: 7)
    days: u64 = 0,
    /// Shown in the audit log
    reason: Option<str>,
}
```

An option is a `str`, `i64`, `u64`, `f64`, `bool`, `User`, `Member`, `Role`, `Channel`,
`Attachment`, [`Mentionable`](#mentionable), an id such as `UserId`, or an enum with [`Choices`](#choices). People can leave out
those with a default or with `Option<..>`.

An enum that holds such structs is a command with subcommands, which are called like its variants:

```rust
/// Notes of this server
@derive(discord.SlashCommand)
enum Note { Show(ShowNote), Write(WriteNote) }
```

A variant can hold another such enum, for a group. [`SlashCommandAttrs`](#slashcommandattrs) lists what else can be said.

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
    fn read(event: Event) -> Option<Self> fails { Invalid };
    /// Puts an event that a variant takes as it is, such as `MessageCreate(discord.Message)`, into `out`. False if it
    /// isn't one. Nearly all events come this way, because what Events.read returns is copied several times.
    fn fill(_event: Event, mut _out: Option<Self>) -> bool { false }
    fn rules(x: Self) -> Rules;
    /// The variant that holds a Blocked, if there is one.
    fn blocked(_why: Blocked) -> Option<Self> { .None }
    /// The variant that holds an Invalid, if there is one.
    fn invalid(_why: Invalid) -> Option<Self> { .None }
}
```

What a bot handles: an enum that lists its commands, which are types with [`SlashCommand`](#slashcommand), its
[`Components`](#components) and [`Modals`](#modals), and the events it wants.

```rust
@derive(discord.Events)
enum Bot {
    Ban(Ban),
    Note(Note),
    Click(Click),
    Form(Form),
    Autocomplete(discord.Autocomplete),
    MessageCreate(discord.Message),
    GuildMemberAdd(discord.Member),
}
```

A variant with the name of an `Event` takes that event. The client asks Discord for what they need:
see [`Intents`](#intents). `Event(discord.Event)` at the end takes everything else.

`cli.run` reads each event as this type and hands it to your function. The variants are tried from the
top, and what fits none of them is left out.

<h2 id="fn-commands">commands</h2>

```rust
pub fn commands<A: Events>() -> Vec<Command>
```

The commands that an enum describes, to register them or to list them in a `/help`.

<h2 id="rules">Rules</h2>

```rust
pub struct Rules {
    pub guild_only: bool = false,
    pub dm_only: bool = false,
    /// What the person needs.
    pub permissions: Permissions = Permissions {},
}
```

What must hold before an interaction is handled. It comes from the attributes, and has only what the bot
checks: see [`Blocked`](#blocked).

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
    fn from_option(data: CommandData, name: str) -> Self fails { Invalid };
}
```

A type that an option can have. Implement it to read your own, such as a duration from a text, and fail
with `Invalid.Refused` for a value that won't do.

<h2 id="fromtarget">FromTarget</h2>

```rust
pub trait FromTarget { fn from_target(data: CommandData) -> Self fails { Invalid }; }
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
    pub guild_only: bool = false,
    pub dm_only: bool = false,
}
```

What `@discord.Components(..)` can say about a variant. See [`SlashCommandAttrs`](#slashcommandattrs) for the rules.

<h2 id="components">Components</h2>

```rust
pub trait Components {
    /// The click. Fails with `std.NotFound` if its id isn't one of the enum's, and with Invalid if it is,
    /// but the rest of the id or what was picked can't be read, as with a button of an older version of the bot.
    fn read(data: ComponentData) -> Self fails { std.NotFound, Invalid };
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

<h2 id="fn-custom_id">custom_id</h2>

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
    /// Without a `:`, which separates the parts.
    fn to_part(x: Self) -> str;
    /// `.None` if `to_part` can't have written this.
    fn from_part(move text: str) -> Option<Self>;
}
```

A type that can be kept in a `custom_id`.

<h2 id="picked">Picked</h2>

```rust
pub trait Picked {
    /// What `values` stand for. `name` is the menu's, for Invalid.Outdated.
    fn picked(name: str, values: Vec<str>, resolved: Resolved) -> Vec<Self> from {} fails { Invalid };
}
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

<h2 id="fn-command_path">command_path</h2>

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
fn Report.run(_: Report, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.defer_reply()?
    ctx.reply(write_report())?
}
```

The context answers the person. [`Context.api`](#context-api) does everything else on Discord.

Discord wants the first answer to a command or click within 3 seconds, and only one. The context
remembers whether there was one, so that [`Context.reply`](#context-reply) always does the right thing, and refuses
what Discord would refuse before anything is sent. [`Context.answer`](#context-answer) says what Discord has been told,
and [`Context.sent`](#context-sent) the message that the bot sent or changed. Only one task at a time should use it.

<h3 id="context-api">Context.api</h3>

```rust
pub fn Context.api(ctx: Context) -> view discord.rest.Client from { ctx }
```

Everything a bot can ask of Discord besides answering, such as `ctx.api().ban_member(guild, user)?`.

<h3 id="context-interaction">Context.interaction</h3>

```rust
pub fn Context.interaction(ctx: Context) -> view Interaction from { ctx } fails { Error }
```

The command, click or form. Fails for other events.

<h3 id="context-user">Context.user</h3>

```rust
pub fn Context.user(ctx: Context) -> view User from { ctx } fails { Error }
```

Who used the command, clicked, wrote the message, joined or left. Fails for events without a person.

<h3 id="context-guild_id">Context.guild_id</h3>

```rust
pub fn Context.guild_id(ctx: Context) -> GuildId fails { Error }
```

The server. Fails outside of one: put `guild_only` on the command, or ask the event itself.

<h3 id="context-before">Context.before</h3>

```rust
pub fn Context.before(ctx: Context) -> Option<CacheItem>
```

What the cache had of the server, channel, member, message, voice state or presence that this event has
changed or taken away:

```rust
.MessageUpdate(now) => if ctx.before() is .Some(.Message(old)) {
    log("${old.content} is now ${now.content}")
},
```

After a change to a role, an emoji or a sticker it is the whole server. `.None` if the cache had nothing, if
`Options.cache` doesn't have the kind, and in a process that gets its events from Redis. The cache itself
can't tell: when your function runs, it knows this change and maybe later ones.

<h3 id="context-command">Context.command</h3>

```rust
pub fn Context.command(ctx: Context) -> Option<str>
```

The command as people type it, such as `ban` or `tag show`. `.None` for other events.

<h3 id="context-channel_id">Context.channel_id</h3>

```rust
pub fn Context.channel_id(ctx: Context) -> ChannelId fails { Error }
```

The channel. Fails for events that aren't a command, click, form or message.

<h3 id="context-answer">Context.answer</h3>

```rust
pub fn Context.answer(ctx: Context) -> Answer
```

What Discord has been told so far.

<h3 id="context-sent">Context.sent</h3>

```rust
pub fn Context.sent(ctx: Context) -> Option<MessageId>
```

The id of the message that the latest [`Context.reply`](#context-reply), [`Context.edit_reply`](#context-edit_reply) or [`Context.update`](#context-update)
sent or changed, if Discord said which. It costs no request of its own:
`ctx.api().get_response(ctx.interaction()?)?` asks for the first answer.

<h3 id="context-reply">Context.reply</h3>

```rust
pub fn Context.reply<M: IntoMessage>(ctx: Context, message: M, options: ReplyOptions = ReplyOptions {}) needs { Io } fails { Error }
```

Answers a command, click or form with a message, or replies to a message.

After [`Context.defer_reply`](#context-defer_reply) this fills in the answer, and after an answer it adds another message.
The message is a text, an `Embed` or `MessageOptions`. Whether only the person sees it is
`ephemeral`, or the same bit in `MessageOptions.flags`.

<h3 id="context-defer_reply">Context.defer_reply</h3>

```rust
pub fn Context.defer_reply(ctx: Context, options: ReplyOptions = ReplyOptions {}) needs { Io } fails { Error }
```

Shows "thinking…", and gives you 15 minutes for [`Context.reply`](#context-reply). Call it first if the work may
take longer than 3 seconds. If only the person should see the answer, `ephemeral` must be true here.

<h3 id="context-edit_reply">Context.edit_reply</h3>

```rust
pub fn Context.edit_reply<M: IntoEdit>(ctx: Context, edit: M) needs { Io } fails { Error }
```

Changes the answer.

<h3 id="context-delete_reply">Context.delete_reply</h3>

```rust
pub fn Context.delete_reply(ctx: Context) needs { Io } fails { Error }
```

Deletes the answer.

<h3 id="context-update">Context.update</h3>

```rust
pub fn Context.update<M: IntoEdit>(ctx: Context, edit: M) needs { Io } fails { Error }
```

Changes the message with the button or menu that was used. Do this before [`Context.reply`](#context-reply), or call
[`Context.defer_update`](#context-defer_update) first: once the bot has answered with a message of its own, Discord only lets it change
that one.

<h3 id="context-defer_update">Context.defer_update</h3>

```rust
pub fn Context.defer_update(ctx: Context) needs { Io } fails { Error }
```

Accepts a click without a visible answer, and gives you 15 minutes for [`Context.update`](#context-update).

<h3 id="context-show_modal">Context.show_modal</h3>

```rust
pub fn Context.show_modal<M: IntoModal>(ctx: Context, form: M) needs { Io } fails { Error }
```

Opens a form: a `Modal`, or an enum with [`Modals`](#modals). It must be the first answer.

<h3 id="context-respond">Context.respond</h3>

```rust
pub fn Context.respond<C: IntoChoice>(ctx: Context, choices: [C]) needs { Io } fails { Error }
```

Answers an [`Autocomplete`](#autocomplete) with up to 25 suggestions of up to 100 characters: texts, or `Choice`s with a
value that differs from what people read. Discord refuses more.

<h2 id="answer">Answer</h2>

```rust
pub enum Answer {
    /// Nothing yet. Discord waits 3 seconds for the first answer.
    Waiting,
    /// "Thinking…", for everyone or only for the person.
    Deferred { ephemeral: bool },
    /// A message, and maybe more after it.
    Replied,
    /// A click was accepted, and its message may still change.
    DeferredUpdate,
    /// The message with the button or menu has changed.
    Updated,
    /// A form was opened. Nothing else can follow.
    Modal,
    /// Suggestions were sent. Nothing else can follow.
    Suggestions,
}
```

What Discord has been told about an interaction so far. See [`Context.answer`](#context-answer).

<h2 id="replyoptions">ReplyOptions</h2>

```rust
pub struct ReplyOptions {
    /// Only the person who used the command sees the answer.
    pub ephemeral: bool = false,
}
```

How to answer, as in `ctx.reply("Only for you", ephemeral: true)?`.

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
Ping {}.run(fake.context())?
assert fake.reply().content == "Pong!"
```

[`Fake.run`](#fake-run) types the command instead, and goes the whole way: it reads the options, checks the rules, and calls
your function.

Rate limits, retries and reconnects run the same code as in production. `api` and `gateway` make
things go wrong, and `sent` has every request.

<h3 id="fake-new">Fake.new</h3>

```rust
pub fn Fake.new(options: Options = Options {}) -> Fake fails { discord.Error }
```

Makes a fake.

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

The event of a person writing `content` in channel 100 of server 200, or in direct messages after
[`Fake.leave_server`](#fake-leave_server).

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

<h3 id="fake-allow_bot">Fake.allow_bot</h3>

```rust
pub fn Fake.allow_bot(f: Fake, list: Vec<Permission>)
```

Gives the bot these permissions, and no others. It has all at first.

<h3 id="fake-leave_server">Fake.leave_server</h3>

```rust
pub fn Fake.leave_server(f: Fake)
```

Moves the person into direct messages with the bot.

<h3 id="fake-context">Fake.context</h3>

```rust
pub fn Fake.context(f: Fake) -> Context from { f }
```

A context to call your own function with, as if that person had just used a command. It knows about
[`Fake.leave_server`](#fake-leave_server), but not about [`Fake.allow`](#fake-allow): [`Fake.run`](#fake-run) does.

<h3 id="fake-handle">Fake.handle</h3>

```rust
pub fn Fake.handle<A: Events, E: std.Show>(f: Fake, event: Event, on: (Context, A) -> Result<(), E>) -> Outcome<E> needs { Io }
```

Lets the bot handle an event, as [`Client.handle`](#client-handle) does, and returns what became of it.

<h3 id="fake-run">Fake.run</h3>

```rust
pub fn Fake.run<A: Events, E: std.Show>(f: Fake, typed: str, on: (Context, A) -> Result<(), E>) -> Outcome<E> needs { Io } fails { Error }
```

Types a command and lets the bot handle it, from reading its options to the answer:

```rust
fake.allow([.BanMembers])
fake.run("/ban who:@500 reason:spam") { ctx, event => try on_event(ctx, event) }?
assert fake.reply().content == "Banned user500."
```

Users, roles, channels and files are given by an id, and exist. The result says what became of the
command, as with [`Client.handle`](#client-handle): check `is .Handled` to see that your function didn't fail. This
fails if Discord wouldn't let the person send the command, for example because [`Fake.allow`](#fake-allow) hasn't given
them its permission, or if [`Client.run`](#client-run) would refuse to start.

<h3 id="fake-typing">Fake.typing</h3>

```rust
pub fn Fake.typing(f: Fake, typed: str) -> Event
```

The event of that person typing in the last option of a command, for [`Autocomplete`](#autocomplete).

<h3 id="fake-reply">Fake.reply</h3>

```rust
pub fn Fake.reply(f: Fake) -> Said
```

What the bot said last in the latest run, handle or context, or an empty text if it said nothing
there. Only what the fake took counts: a message that Discord would refuse isn't said.

<h3 id="fake-form">Fake.form</h3>

```rust
pub fn Fake.form(f: Fake) -> Option<Modal>
```

The form that the bot opened in the latest run, handle or context, if the fake took it.

<h3 id="fake-suggestions">Fake.suggestions</h3>

```rust
pub fn Fake.suggestions(f: Fake) -> Vec<str>
```

The names that the bot suggested in the latest run, handle or context, if the fake took them.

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
    pub guild_only: bool = false,
    pub dm_only: bool = false,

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
See [`SlashCommandAttrs`](#slashcommandattrs) for the rules.

<h2 id="modals">Modals</h2>

```rust
pub trait Modals {
    /// The form that was sent. Fails with `std.NotFound` if its id isn't one of the enum's.
    fn read(data: ModalData) -> Self fails { std.NotFound, Invalid };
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
    fn sent(data: ModalData, custom_id: str) -> Vec<Self> fails { Invalid };
}
```

A type that a form can ask for. It always handles a list, which has one value at most unless the
field is a `Vec`.

<h2 id="outcome">Outcome</h2>

```rust
pub enum Outcome<E> {
    /// The bot's function ran and didn't fail. Saying nothing is fine. Also a click or form that
    /// Client.wait_for or a Collector took.
    Handled,
    /// Nothing in the bot takes this event, and Discord doesn't wait for an answer to it.
    Ignored,
    /// A command, click or form that nothing in the bot takes, such as a command that was registered by
    /// another version of the bot. Discord shows the person that it failed.
    Unknown,
    /// It can't be read as the bot's types.
    Invalid(Invalid),
    /// A rule of the command, button or form doesn't hold.
    Blocked(Blocked),
    /// The bot's function failed with `error`. `answer` is what Discord had been told by then.
    Failed { error: E, answer: Answer },
}
```

What became of an event that [`Client.handle`](#client-handle) was given. `E` is the error type of the bot's function.

The library says nothing to the person in any of these cases. To answer when a rule doesn't hold or
a button is too old, put `Blocked(discord.Blocked)` or `Invalid(discord.Invalid)` into the bot's enum.

<h2 id="blocked">Blocked</h2>

```rust
pub enum Blocked {
    /// The command only works in a server, and was used in direct messages.
    GuildOnly,
    /// The command only works in direct messages, and was used in a server.
    DmOnly,
    /// The person lacks these permissions.
    MissingPermissions(Vec<Permission>),
}
```

A rule that doesn't hold, so the bot's function isn't called with the command, click or form. The bot
checks what Discord can't: the permissions for a subcommand, button or form. Those for a whole command are
Discord's to check, because a server's admins can change them.

With a variant such as `Blocked(discord.Blocked)` in the bot's enum, the bot gets this instead, with
the same context:

```rust
.Blocked(.MissingPermissions(list)) => ctx.reply("You need ${list.len()} more permissions.", ephemeral: true)?,
.Blocked(_) => (),
```

<h2 id="invalid">Invalid</h2>

```rust
pub enum Invalid {
    /// This user was picked for a Member, and isn't in the server. That can always happen, for example
    /// with someone who has left. A User takes everyone.
    NotAMember(UserId),
    /// The option, input, button or menu with this name isn't as this version of the bot expects it. The
    /// message with the button may be old, or the commands were registered by another version.
    Outdated(str),
    /// A type of your own doesn't take the value, for the reason you gave: see FromOption.
    Refused(str),
    /// Discord sent an event that isn't as documented. Only an Outcome has this, because nobody can
    /// answer such an event.
    Malformed(str),
}
```

Why a command, click or form can't be read as the bot's types. With a variant such as
`Invalid(discord.Invalid)` in the bot's enum, the bot gets this instead, with the same context:

```rust
.Invalid(.NotAMember(user)) => ctx.reply("<@$user> isn't in this server.", ephemeral: true)?,
.Invalid(_) => ctx.reply("This is out of date. Please try again.", ephemeral: true)?,
```

<h2 id="observer">Observer</h2>

```rust
pub shareable service Observer { fn observe(notice: Notice) }
```

Hears what the bot does without a word to anyone: events that weren't handled, events that waited
long, and work that was given up. [`Live`](#live) has [`Observer.Log`](#observer-log). Provide your own inside it, to count
or to log elsewhere:

```rust
layer Noted: discord.Observer needs { std.sys.Stdio } {
    fn observe(notice: discord.Notice) { std.sys.Stdio.eprintln("noticed: $notice") }
}
```

<h3 id="observer-log">Observer.Log</h3>

```rust
pub layer Observer.Log: Observer needs { std.sys.Stdio }
```

Writes what it hears to standard error, as lines for the bot's developer.

<h3 id="observer-quiet">Observer.Quiet</h3>

```rust
pub layer Observer.Quiet: Observer
```

Hears nothing.

<h2 id="unresharded">Unresharded</h2>

```rust
pub enum Unresharded {
    /// The bot runs a Shards.Range, so all of its processes must be restarted with a larger total.
    NeedsRestart,
    /// They would be too many for one process.
    TooMany,
    /// The bot has only `left` logins today. It tries again later.
    NoLogins { left: u64 },
    /// The new shards took too long to log in. The old ones go on, and it tries again later.
    TookTooLong,
    /// The new shards couldn't log in. The old ones go on, and it tries again later.
    Failed(Error),
}
```

Why the bot doesn't run the shards that Discord recommends.

<h2 id="notice">Notice</h2>

```rust
pub enum Notice {
    /// An event that wasn't Outcome.Handled or Outcome.Ignored. `event` names it, such as `/ban`
    /// or `click on vote`, without the state in an id. A failure is shown as text.
    Dispatched { event: str, outcome: Outcome<str> },
    /// An event waited this long for a handler, because all were busy. Only waits of a second or more are
    /// told.
    Waited { event: str, waited_ms: u64 },
    /// A shard lost its connection, or couldn't connect. It tries again by itself, so one of these is nothing to
    /// worry about, and one after the other means that the bot is offline. `code` is Discord's, if it sent one.
    Disconnected { shard: u64, code: Option<u64>, reason: str },
    /// A call lost its connection to the voice server. If `is_over`, the bot has left the voice channel, and it was
    /// neither told to nor thrown out. Otherwise it tries again by itself. `code` is Discord's, if it sent one. This comes
    /// from the package `discord.voice`.
    VoiceLost { guild: GuildId, code: Option<u64>, reason: str, is_over: bool },
    /// A gateway command that was accepted, and then couldn't be sent.
    Dropped { command: str, reason: NotSent },
    /// Client.register has told Discord about the bot's commands, when it started.
    Registered(Registration),
    /// A request is sent again, because the connection broke (`status` 0) or Discord had trouble. `attempt`
    /// counts from 1.
    Retried { route: str, attempt: u64, status: u64 },
    /// Discord refused a request for its rate limit, so it waits before it tries again.
    RateLimited { route: str, wait_ms: u64 },
    /// The bot runs this many shards now.
    Resharded { shards: u64 },
    /// The bot should run this many shards, and can't yet. `reason` says why, for the log.
    NotResharded { shards: u64, why: Unresharded },
    /// Events that the bot handles that the intents leave out, so that Discord never sends them.
    Unreachable { events: Vec<str> },
    /// Most messages arrive without their text, because the Message Content intent is turned off.
    WithoutText,
    /// An event that another process handed on came again: `tries` counts how often a worker got it. The
    /// worker before may have crashed, or the event was published twice. If `handled`, your function got
    /// it again, so what it does must be safe to repeat. A command, click or form that a worker had taken
    /// isn't handled again, because Discord takes only one first answer, so it may stay unanswered.
    Repeated { event: str, tries: u64, handled: bool },
    /// No worker finished this event in `tries` tries, so it is dropped.
    GaveUp { event: str, tries: u64 },
    /// An event couldn't be handed on to other processes, and is lost.
    NotPublished { event: str, error: discord.store.Error },
    /// The store failed, and the bot goes on without it. It asks Discord for what it can't find in the cache, and
    /// doesn't know the requests of its other processes. What the cache couldn't be told stays as it was until it
    /// expires. Events that go through the store wait, or come again. You hear of this once a minute at most.
    StoreFailed(discord.store.Error),
}
```

What an [`Observer`](#observer) hears.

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
}
```

The bot's commands in another language.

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

<h2 id="fn-translate">translate</h2>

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

<h2 id="web">Web</h2>

```rust
pub layer Web(client: view Client, key: Verifier, move path: str): http.App needs { discord.store.Store, std.sys.Clock, std.sys.Random, Observer }
```

The endpoint as a part of your own web server. It puts what Discord sends into the client's queue, and
[`Client.work`](#client-work) handles it. See [`Client.receive`](#client-receive) to do the same in a route of your own.

<h2 id="voiceserver">VoiceServer</h2>

```rust
pub struct VoiceServer {
    pub guild: GuildId,
    pub channel: ChannelId,
    /// The bot.
    pub user: UserId,
    pub session_id: str,
    pub token: std.Redacted<str>,
    /// The host and port, without a protocol. A path can follow.
    pub endpoint: str,
}
```

Where a voice connection goes, and how it logs in there. See [`Client.join_voice`](#client-join_voice).

<h2 id="voiceoptions">VoiceOptions</h2>

```rust
pub struct VoiceOptions {
    /// Shows the bot as muted.
    pub self_mute: bool = false,
    /// Shows the bot as deafened, so that people see that it doesn't listen.
    pub self_deaf: bool = true,
    /// How long to wait for Discord.
    pub timeout_ms: u64 = 15_000,
}
```

How the bot joins a voice channel.

<h3 id="discord-cli-run">discord.cli.run</h3>

```rust
pub fn discord.cli.run<A: Events, E: std.Show>(options: Options = Options {}, on: (Context, A) -> Result<(), E>) -> u8 needs { Io, std.sys.Env }
```

Runs a bot. It logs in with the token in the environment variable `DISCORD_TOKEN`, and calls your
function for every event until [`Client.stop`](#client-stop):

```rust
pub fn main() -> u8 {
    provide { discord.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, event => try on_event(ctx, event) }
    }
}
```

The program can also be started with `try`, to use a command without Discord, or with `check`, to
test the login: see `cli.try_out` and `cli.check`. The result is the program's exit status: 0 after
[`Client.stop`](#client-stop), or 1, with the reason and what to do about it on standard error.

A bot that is part of a bigger program, which has arguments of its own, uses [`Client.run`](#client-run) instead.

<h3 id="discord-cli-serve">discord.cli.serve</h3>

```rust
pub fn discord.cli.serve<A: Events, E: std.Show>(endpoint: Endpoint, options: Options = Options {}, on: (Context, A) -> Result<(), E>) -> u8 needs { Io, std.sys.Env, std.sys.Net, std.sys.Poll }
```

Runs a bot that gets its commands, clicks and forms over HTTP: see [`Client.serve`](#client-serve). Started with `try`,
it uses a command without Discord, as `cli.run` does.

```rust
discord.cli.serve(discord.Endpoint { public_key }) { ctx, event => try on_event(ctx, event) }
```

<h3 id="discord-cli-exit_code">discord.cli.exit_code</h3>

```rust
pub fn discord.cli.exit_code(result: Result<(), Error>) -> u8 needs { std.sys.Stdio }
```

Turns a result into an exit status for `main`. An error is printed, with what to do about it if that
is known.

<h3 id="discord-cli-token">discord.cli.token</h3>

```rust
pub fn discord.cli.token() -> std.Redacted<str> needs { std.sys.Env } fails { Error }
```

The token in the environment variable `DISCORD_TOKEN`.

<h3 id="discord-cli-try_out">discord.cli.try_out</h3>

```rust
pub fn discord.cli.try_out<A: Events, E: std.Show>(options: Options, words: Vec<str>, on: (Context, A) -> Result<(), E>) -> u8 needs { Io }
```

Uses one command without Discord and without a token, and prints what the bot says. `cli.run` does
this if the program is started with `try`:

```sh
blood run -- try "/roll sides:20"
```

The person has all permissions, unlike in a new [`Fake`](#fake), where they have none. Without a command, this
lists them all. Everything else your function does is real, such as writing to your database.

The result is 0 if the command was handled, and 1 if it failed, was blocked or doesn't exist.

<h3 id="discord-cli-check">discord.cli.check</h3>

```rust
pub fn discord.cli.check<A: Events>(c: Client) needs { Io } fails { Error }
```

Checks the token, the intents and the connection, and prints what it finds. It changes nothing on
Discord, and uses up one of the bot's daily logins for each shard. `cli.run` does this if the program
is started with `check`:

```sh
blood run -- check
```

A client connects once, so make a new one afterwards.

{% endraw %}
