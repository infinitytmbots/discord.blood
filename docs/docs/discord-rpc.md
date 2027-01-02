---
title: discord.rpc
description: "Reference for discord.rpc in Blood: Rich Presence and more, through the Discord app on the same computer."
nav_order: 8
nav_exclude: true
redirect_from: /reference/discord-rpc.html
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord.rpc

Guide: [Rich Presence](../guides/rpc.html)

Talks to the Discord app on the same computer.

- [`Client`](#client) connects, and shows an [`Activity`](#activity) on the user's profile.
- [`Client.next_event`](#client-next_event) tells what happens in the app, such as that somebody wants to join a game.
- [`Client.authorize`](#client-authorize) and [`Client.authenticate`](#client-authenticate) open the rest, for applications that Discord has approved.
- [`Fake`](#fake) stands in for the app in tests.

This is for programs on the user's own computer. A bot has nothing to do with it, and sets its status with
`discord.Client.set_presence`.

**Contents:** [`Io`](#io), [`Options`](#options), [`Client`](#client), [`Activity`](#activity), [`Image`](#image), [`Party`](#party), [`Button`](#button), [`AuthorizeOptions`](#authorizeoptions), [`Session`](#session), [`Guild`](#guild), [`Channel`](#channel), [`SelectOptions`](#selectoptions), [`Device`](#device), [`DeviceEdit`](#deviceedit), [`VoiceSettings`](#voicesettings), [`VoiceSettingsEdit`](#voicesettingsedit), [`UserVoiceEdit`](#uservoiceedit), [`Error`](#error), [`Event`](#event), [`Topic`](#topic), [`Fake`](#fake), [`Reply`](#reply), [`Sent`](#sent), [`Pipes`](#pipes), [`Live`](#live)
{: .contents }

<h2 id="io">Io</h2>

```rust
pub bundle Io = { std.sys.Unix, std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.Process, Pipes }
```

Everything that a call may use. `provide { std.sys.Host, discord.rpc.Live }` in `main` and in tests has all of it.

<h2 id="options">Options</h2>

```rust
pub struct Options {
    /// Which app, from 0 to 9, if several run at the same time, such as Discord and Discord Canary. Without a number,
    /// it is the first one that answers.
    pub pipe: Option<u64> = .None,
}
```

How a [`Client`](#client) finds the app.

<h2 id="client">Client</h2>

```rust
pub struct Client {
    // private fields
}
```

A program's connection to the Discord app.

```rust
let app = discord.rpc.Client.new(discord.ApplicationId.new(1234567890))
defer app.close()
app.set_activity(discord.rpc.Activity { details: "Level 3" })?
```

It connects when it is first used. If Discord isn't running, the call fails with `Error.NotRunning`, which most
programs can ignore. The client remembers the last activity, the subscriptions and the login, and sets them again
when Discord is back. That happens with the next call, or by itself while some task is in [`Client.run`](#client-run) or
[`Client.next_event`](#client-next_event).

Tasks can share a client. Start them with `fork`: `std.tasks.par_map` and the like can't use one, because Blood
doesn't pass `std.sys.Unix` on to them. The activity goes away when the program ends or closes the client.

<h3 id="client-new">Client.new</h3>

```rust
pub fn Client.new(app: discord.ApplicationId, options: Options = Options {}) -> Client needs { std.sys.Env }
```

Makes a client for an application from the [Developer Portal](https://discord.com/developers/applications). It
connects when it is first used.

<h3 id="client-close">Client.close</h3>

```rust
pub fn Client.close(move c: Client) needs { Io }
```

Ends the connection, and with it the activity.

<h3 id="client-stop">Client.stop</h3>

```rust
pub fn Client.stop(c: Client)
```

Makes [`Client.next_event`](#client-next_event) and [`Client.run`](#client-run) return.

<h3 id="client-is_stopping">Client.is_stopping</h3>

```rust
pub fn Client.is_stopping(c: Client) -> bool
```

True after [`Client.stop`](#client-stop).

<h3 id="client-user">Client.user</h3>

```rust
pub fn Client.user(c: Client) -> discord.User needs { Io } fails { Error }
```

The user whose Discord this is.

<h3 id="client-set_activity">Client.set_activity</h3>

```rust
pub fn Client.set_activity(c: Client, activity: Activity) needs { Io } fails { Error }
```

Shows on the user's profile what they are doing, instead of what was there before.

Discord shows a change after a moment, and at most five in 20 seconds. If nothing shows up at all, the user may have
turned it off under **Activity Privacy** in their settings.

Fails with `Error.Invalid` before anything is sent if Discord wouldn't take the activity, and with
`Error.Command` if it refuses it. In all other cases the client remembers it, and sets it when it can.

<h3 id="client-clear_activity">Client.clear_activity</h3>

```rust
pub fn Client.clear_activity(c: Client) needs { Io } fails { Error }
```

Removes the activity from the user's profile.

<h3 id="client-subscribe">Client.subscribe</h3>

```rust
pub fn Client.subscribe(c: Client, topic: Topic) needs { Io } fails { Error }
```

Asks the app to tell when something happens: see [`Topic`](#topic). [`Client.next_event`](#client-next_event) then brings it. If this fails, as
when Discord isn't running, the client doesn't remember it: call it again later.

<h3 id="client-unsubscribe">Client.unsubscribe</h3>

```rust
pub fn Client.unsubscribe(c: Client, topic: Topic) needs { Io } fails { Error }
```

Ends a subscription.

<h3 id="client-call">Client.call</h3>

```rust
pub fn Client.call(c: Client, command: str, args: str = "{}", timeout_ms: u64 = COMMAND_MS) -> str needs { Io } fails { Error }
```

Sends any command of Discord's [RPC protocol](https://docs.discord.com/developers/topics/rpc), for which this
package has no method, such as `SET_CERTIFIED_DEVICES`. `args` and the result are JSON.

<h3 id="client-next_event">Client.next_event</h3>

```rust
pub fn Client.next_event(c: Client, wait_ms: u64 = std.u64.MAX) -> Option<Event> needs { Io } fails { Error }
```

Waits up to `wait_ms` for something to happen in the app, or without a limit if it is left out. `.None` if nothing
did, or after [`Client.stop`](#client-stop).

```rust
while app.next_event()? is .Some(event) {
    if event is .ActivityJoin { secret } { join_game(secret) }
}
```

Meanwhile, it connects again whenever Discord was closed and is back. A game can also call it in each frame, with 0:
then it only looks, and never waits for Discord by itself. But if another task is connecting just then, it waits
until that is done, which can take some seconds if Discord hangs.

It only fails if trying again can't help, such as with an application id that doesn't exist.

<h3 id="client-run">Client.run</h3>

```rust
pub fn Client.run(c: Client) needs { Io } fails { Error }
```

Keeps the connection until [`Client.stop`](#client-stop), so that the activity is back by itself after Discord was closed. Let it
run next to the program:

```rust
scope {
    let link = fork { app.run() ?? () }
    play(app)
    app.stop()
    link.join_ok()
}
```

A program that wants to know what happens calls [`Client.next_event`](#client-next_event) in a loop instead.

<h3 id="client-accept_join_request">Client.accept_join_request</h3>

```rust
pub fn Client.accept_join_request(c: Client, user: discord.UserId) needs { Io } fails { Error }
```

Lets somebody join who has asked: see `Event.ActivityJoinRequest`.

<h3 id="client-reject_join_request">Client.reject_join_request</h3>

```rust
pub fn Client.reject_join_request(c: Client, user: discord.UserId) needs { Io } fails { Error }
```

Turns away somebody who has asked to join.

<h3 id="client-authorize">Client.authorize</h3>

```rust
pub fn Client.authorize(c: Client, scopes: Vec<str>, options: AuthorizeOptions = AuthorizeOptions {}) -> str needs { Io } fails { Error }
```

Asks the user in their Discord whether this application may act for them, with these
[scopes](https://docs.discord.com/developers/topics/oauth2#shared-resources-oauth2-scopes), and waits for the
answer. Fails with `Error.Command` if they say no.

It returns a code. `discord.rest.Client.exchange_code` swaps it for an access token, which is for
[`Client.authenticate`](#client-authenticate). That needs the application's secret, which mustn't be in a program that people download: do
it on your server, or without the secret with a `code_challenge`.

**Discord only lets approved applications use the scopes that start with `rpc`.** Others can try them with up to 50
testers, whom you add in the Developer Portal.

<h3 id="client-authenticate">Client.authenticate</h3>

```rust
pub fn Client.authenticate(c: Client, token: discord.Token) -> Session needs { Io } fails { Error }
```

Shows the app an access token, which opens the commands that its scopes allow. The client keeps the token in memory,
and shows it again after Discord was restarted.

<h3 id="client-get_guilds">Client.get_guilds</h3>

```rust
pub fn Client.get_guilds(c: Client) -> Vec<Guild> needs { Io } fails { Error }
```

The servers that the user is in. **Only for approved applications,** as all that follows.

<h3 id="client-get_guild">Client.get_guild</h3>

```rust
pub fn Client.get_guild(c: Client, guild: discord.GuildId) -> Guild needs { Io } fails { Error }
```

One of the servers that the user is in.

<h3 id="client-get_channels">Client.get_channels</h3>

```rust
pub fn Client.get_channels(c: Client, guild: discord.GuildId) -> Vec<Channel> needs { Io } fails { Error }
```

The channels of a server that the user can see.

<h3 id="client-get_channel">Client.get_channel</h3>

```rust
pub fn Client.get_channel(c: Client, channel: discord.ChannelId) -> Channel needs { Io } fails { Error }
```

A channel. For the messages of a text channel, or who is in a voice channel, use [`Client.call`](#client-call) with `GET_CHANNEL`.

<h3 id="client-get_selected_voice_channel">Client.get_selected_voice_channel</h3>

```rust
pub fn Client.get_selected_voice_channel(c: Client) -> Option<Channel> needs { Io } fails { Error }
```

The voice channel that the user is in.

<h3 id="client-select_voice_channel">Client.select_voice_channel</h3>

```rust
pub fn Client.select_voice_channel(c: Client, channel: Option<discord.ChannelId>, options: SelectOptions = SelectOptions {}) needs { Io } fails { Error }
```

Moves the user into a voice channel, or out of the one they are in with `.None`.

<h3 id="client-select_text_channel">Client.select_text_channel</h3>

```rust
pub fn Client.select_text_channel(c: Client, channel: Option<discord.ChannelId>) needs { Io } fails { Error }
```

Shows a text channel in the app, or leaves it with `.None`.

<h3 id="client-get_voice_settings">Client.get_voice_settings</h3>

```rust
pub fn Client.get_voice_settings(c: Client) -> VoiceSettings needs { Io } fails { Error }
```

How the user's microphone and speaker are set, and whether they are muted.

<h3 id="client-edit_voice_settings">Client.edit_voice_settings</h3>

```rust
pub fn Client.edit_voice_settings(c: Client, edit: VoiceSettingsEdit) needs { Io } fails { Error }
```

Changes the user's voice settings. Discord takes them back when this program disconnects, and lets no other program
change them until then.

<h3 id="client-edit_user_voice_settings">Client.edit_user_voice_settings</h3>

```rust
pub fn Client.edit_user_voice_settings(c: Client, user: discord.UserId, edit: UserVoiceEdit) needs { Io } fails { Error }
```

Changes how loud somebody in a voice channel is for this user.

<h2 id="activity">Activity</h2>

```rust
pub struct Activity {
    /// `Playing`, `Listening`, `Watching` or `Competing`.
    pub kind: discord.ActivityType = .Playing,
    /// Another title than the application's name.
    pub name: str = "",
    /// The first line.
    pub details: str = "",
    /// Opens when somebody clicks the first line.
    pub details_url: str = "",
    /// The second line.
    pub state: str = "",
    pub state_url: str = "",
    /// Which of them the member list shows next to the user's name.
    pub display: discord.ActivityDisplay = .Name,
    /// Discord shows the time since then, or, together with `end`, a bar for `Listening` and `Watching`.
    pub start: Option<std.time.Timestamp> = .None,
    /// Discord shows the time until then.
    pub end: Option<std.time.Timestamp> = .None,
    pub large_image: Image = Image {},
    /// In the corner of the large one.
    pub small_image: Image = Image {},
    pub party: Option<Party> = .None,
    /// At most two. **The user doesn't see them on their own profile,** only others do.
    pub buttons: Vec<Button> = [],
    /// Lets others join the game from their Discord, where Event.ActivityJoin brings it. Needs a `party`, and can't
    /// be combined with `buttons`.
    pub join_secret: str = "",
}
```

What the user is doing in the program, as their profile shows it. The application's name in the Developer Portal is
the title.

```rust
discord.rpc.Activity { details: "Level 3", state: "Looking for the key", start: .Some(std.sys.Clock.wall()) }
```

<h2 id="image">Image</h2>

```rust
pub struct Image {
    /// The address of a picture, or the name of one under **Rich Presence, Art Assets** in the Developer Portal.
    pub image: str = "",
    /// Shown when the mouse is over it.
    pub text: str = "",
    /// Opens when somebody clicks it.
    pub url: str = "",
}
```

A picture next to an activity.

<h2 id="party">Party</h2>

```rust
pub struct Party { pub id: str, pub size: u64, pub max: u64 }
```

The group that the user is in, shown as `2 of 5` after the state.

<h2 id="button">Button</h2>

```rust
pub struct Button { pub label: str, pub url: str }
```

A link under an activity.

<h2 id="authorizeoptions">AuthorizeOptions</h2>

```rust
pub struct AuthorizeOptions {
    /// For PKCE: the SHA-256 of a random `code_verifier`, in URL-safe Base64 without padding.
    pub code_challenge: str = "",
    /// Don't ask somebody again who has already said yes.
    pub skip_if_allowed: bool = false,
    /// How long the user may take.
    pub timeout_ms: u64 = 300_000,
}
```

How [`Client.authorize`](#client-authorize) asks.

<h2 id="session">Session</h2>

```rust
pub struct Session {
    pub user: discord.User,
    pub scopes: Vec<str> = [],
    /// When the token ends, in ISO 8601.
    pub expires: str = "",
}
```

What a user has allowed.

<h2 id="guild">Guild</h2>

```rust
pub struct Guild { pub id: discord.GuildId, pub name: str = "", pub icon_url: Option<str> = .None }
```

A server that the user is in.

<h2 id="channel">Channel</h2>

```rust
pub struct Channel {
    pub id: discord.ChannelId,
    pub guild_id: Option<discord.GuildId> = .None,
    pub name: Option<str> = .None,
    /// Discord's number for its type: 0 for text, 1 for direct messages, 2 for voice, 3 for a group.
    pub kind: u64 = 0,
    pub topic: Option<str> = .None,
    pub bitrate: Option<u64> = .None,
    /// 0 for no limit.
    pub user_limit: Option<u64> = .None,
    pub position: Option<i64> = .None,
}
```

A channel that the user can see.

<h2 id="selectoptions">SelectOptions</h2>

```rust
pub struct SelectOptions {
    /// Also if they are in another voice channel. Without it, that fails with code 5003. **Ask the user first.**
    pub force: bool = false,
    /// Show the channel in the app.
    pub navigate: bool = false,
}
```

How [`Client.select_voice_channel`](#client-select_voice_channel) moves the user.

<h2 id="device">Device</h2>

```rust
pub struct Device {
    pub device_id: str = "",
    /// Up to 100 for a microphone, and 200 for the other.
    pub volume: f64 = 100.0,
}
```

A microphone, or headphones or a speaker.

<h2 id="deviceedit">DeviceEdit</h2>

```rust
pub struct DeviceEdit {
    /// Another device.
    pub device_id: Option<str> = .None,
    /// Up to 100 for a microphone, and 200 for the other.
    pub volume: Option<f64> = .None,
}
```

What to change about a microphone or speaker. What is left out stays.

<h2 id="voicesettings">VoiceSettings</h2>

```rust
pub struct VoiceSettings {
    pub mute: bool = false,
    pub deaf: bool = false,
    pub input: Device = Device {},
    pub output: Device = Device {},
    pub automatic_gain_control: bool = false,
    pub echo_cancellation: bool = false,
    pub noise_suppression: bool = false,
    pub qos: bool = false,
    pub silence_warning: bool = false,
}
```

The user's voice settings.

<h2 id="voicesettingsedit">VoiceSettingsEdit</h2>

```rust
pub struct VoiceSettingsEdit {
    pub mute: Option<bool> = .None,
    pub deaf: Option<bool> = .None,
    pub input: Option<DeviceEdit> = .None,
    pub output: Option<DeviceEdit> = .None,
    pub automatic_gain_control: Option<bool> = .None,
    pub echo_cancellation: Option<bool> = .None,
    pub noise_suppression: Option<bool> = .None,
    pub qos: Option<bool> = .None,
    pub silence_warning: Option<bool> = .None,
}
```

What to change about the voice settings. What is left out stays.

<h2 id="uservoiceedit">UserVoiceEdit</h2>

```rust
pub struct UserVoiceEdit {
    /// From 0 to 200, where 100 is normal.
    pub volume: Option<u64> = .None,
    pub mute: Option<bool> = .None,
}
```

What to change about how this user hears somebody. What is left out stays.

<h2 id="error">Error</h2>

```rust
pub enum Error {
    /// Discord isn't running, or not where this program can see it.
    NotRunning,
    /// There is no Discord app that programs could talk to on this system, such as in a browser.
    Unsupported,
    /// The activity or an argument breaks Discord's rules. Nothing was sent.
    Invalid(str),
    /// Discord doesn't take the connection. The usual reason is an application id that doesn't exist.
    Refused { code: u64, message: str },
    /// Discord refused a command. 4006 means that it needs Client.authenticate first, or that the user or Discord
    /// hasn't allowed it.
    Command { command: str, code: u64, message: str },
    /// The connection ended, for example because Discord was closed. The next call opens a new one.
    Lost { reason: str },
    /// Discord didn't answer in time. The command may have worked.
    TooLate { command: str },
    /// Discord's answer isn't as documented. The command itself worked.
    Decode { command: str, reason: str },
}
```

Every failure in this package. None of them contains an access token.

<h2 id="event">Event</h2>

```rust
pub enum Event {
    /// The program is connected to the app of this user. This also comes when Discord was restarted. The activity, the
    /// subscriptions and the login are back by then, unless Event.LoggedOut follows.
    Connected(discord.User),
    /// The app was closed, or the connection broke. Client.next_event opens a new one as soon as it can.
    Disconnected { reason: str },
    /// Discord doesn't take the token of Client.authenticate any more, for example because the user has withdrawn
    /// what they allowed. Call it again with a new one.
    LoggedOut { reason: str },
    /// The user has accepted an invitation to join a game, or was let in. `secret` is the `join_secret` of the other
    /// player's activity.
    ActivityJoin { secret: str },
    ActivitySpectate { secret: str },
    /// Somebody asks to join. Answer with Client.accept_join_request or Client.reject_join_request.
    ActivityJoinRequest(discord.User),
    /// The user has changed something about themselves, such as their name or avatar.
    CurrentUserUpdate(discord.User),
    /// The user has joined a voice channel, or left it, which is `.None`.
    VoiceChannelSelect { guild: Option<discord.GuildId>, channel: Option<discord.ChannelId> },
    SpeakingStart { channel: Option<discord.ChannelId>, user: discord.UserId },
    SpeakingStop { channel: Option<discord.ChannelId>, user: discord.UserId },
    VoiceSettingsUpdate(VoiceSettings),
    /// Every other event, with Discord's name for it and its data as JSON.
    Other { name: str, json: str },
}
```

Something that happened in the Discord app. Apart from the first three, they only come after [`Client.subscribe`](#client-subscribe).

<h2 id="topic">Topic</h2>

```rust
pub enum Topic {
    ActivityJoin,
    ActivitySpectate,
    ActivityJoinRequest,
    ActivityInvite,
    CurrentUserUpdate,
    /// Needs the scope `relationships.read`.
    RelationshipUpdate,
    GuildStatus(discord.GuildId),
    GuildCreate,
    ChannelCreate,
    VoiceChannelSelect,
    VoiceStateCreate(discord.ChannelId),
    VoiceStateUpdate(discord.ChannelId),
    VoiceStateDelete(discord.ChannelId),
    VoiceSettingsUpdate,
    VoiceConnectionStatus,
    SpeakingStart(discord.ChannelId),
    SpeakingStop(discord.ChannelId),
    MessageCreate(discord.ChannelId),
    MessageUpdate(discord.ChannelId),
    MessageDelete(discord.ChannelId),
    /// Needs the scope `rpc.notifications.read`.
    NotificationCreate,
    EntitlementCreate,
    EntitlementDelete,
}
```

An event to [`Client.subscribe`](#client-subscribe) to.

The first four and `CurrentUserUpdate` are for every program. **The others need [`Client.authenticate`](#client-authenticate), with a
scope that Discord only gives to approved applications,** and to the testers of the others.

<h2 id="fake">Fake</h2>

```rust
pub struct Fake {}  // private fields
```

A Discord app that only exists in the test. It takes the same commands, and remembers what it was told.

```rust
let fake = discord.rpc.Fake.new()
defer fake.close()
let app = fake.client()
defer app.close()
app.set_activity(discord.rpc.Activity { details: "Level 3" })?
assert fake.activity() is .Some(a) && a.details == "Level 3"
```

Its user has the id 500 and the name `user500`. It says yes to everything, unless [`Fake.reply`](#fake-reply) says otherwise.

<h3 id="fake-new">Fake.new</h3>

```rust
pub fn Fake.new() -> Fake
```

An app that is running.

<h3 id="fake-close">Fake.close</h3>

```rust
pub fn Fake.close(move f: Fake)
```

Close its clients first.

<h3 id="fake-client">Fake.client</h3>

```rust
pub fn Fake.client(f: Fake) -> Client
```

A client that is connected to this app instead of the real one.

<h3 id="fake-activity">Fake.activity</h3>

```rust
pub fn Fake.activity(f: Fake) -> Option<Activity>
```

The activity on the user's profile. `.None` if there is none, or nobody is connected.

<h3 id="fake-sent">Fake.sent</h3>

```rust
pub fn Fake.sent(f: Fake) -> Vec<Sent>
```

Every command so far, in order.

<h3 id="fake-reply">Fake.reply</h3>

```rust
pub fn Fake.reply(f: Fake, command: str, reply: Reply)
```

Sets the answer to a command, such as `GET_GUILDS`.

<h3 id="fake-emit">Fake.emit</h3>

```rust
pub fn Fake.emit(f: Fake, name: str, json: str) -> bool
```

Lets something happen in the app. `name` is Discord's, such as `ACTIVITY_JOIN`, and `json` the event's data. False
if the program hasn't subscribed to it, and so doesn't hear of it.

<h3 id="fake-quit">Fake.quit</h3>

```rust
pub fn Fake.quit(f: Fake)
```

Closes the app. Clients can't connect until [`Fake.start`](#fake-start).

<h3 id="fake-start">Fake.start</h3>

```rust
pub fn Fake.start(f: Fake)
```

Opens the app again after [`Fake.quit`](#fake-quit). It remembers nothing.

<h3 id="fake-refuse">Fake.refuse</h3>

```rust
pub fn Fake.refuse(f: Fake, code: u64, message: str)
```

Refuses everyone who connects, as Discord does with 4000 if the application id doesn't exist.

<h2 id="reply">Reply</h2>

```rust
pub enum Reply {
    /// The `data` of the answer.
    Json(str),
    Refused { code: u64, message: str },
    /// Nothing, as if the app hung.
    Silence,
}
```

What a [`Fake`](#fake) answers to a command.

<h2 id="sent">Sent</h2>

```rust
pub struct Sent { pub command: str, pub event: str, pub args: str }
```

A command that a [`Fake`](#fake) was sent.

<h2 id="pipes">Pipes</h2>

```rust
pub shareable service Pipes {
    // private fields
}
```

How a [`Client`](#client) talks to Discord on Windows. On macOS and Linux it uses a socket, and never asks for this.

[`Live`](#live) has the real one, for `main` and for tests.

<h3 id="pipes-windows">Pipes.Windows</h3>

```rust
pub layer Pipes.Windows: Pipes needs { Kernel, std.sys.Process, std.sys.Threads }
```

The real pipes. Outside of Windows there are none.

<h2 id="live">Live</h2>

```rust
pub bundle Live = { Pipes.Windows, Kernel, std.sys.Threads.Live }
```

Everything for `provide` in `main` and in tests, next to `std.sys.Host`:

```rust
provide { std.sys.Host, discord.rpc.Live } { .. }
```

The package needs `allow_ffi: true` in `package.blood` for it, also in a program that never runs on Windows.

{% endraw %}
