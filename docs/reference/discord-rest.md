---
title: discord.rest
description: "Reference for discord.rest in Blood: Discord's HTTP API with rate limits, retries and uploads."
parent: Reference
nav_order: 3
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord.rest

Guide: [The parts alone](../parts.html)

Discord's REST API.

- [`Client`](#client) sends requests, and has a method for each common one.
- [`FakeApi`](#fakeapi) stands in for Discord in tests.

Most bots use the `discord` package, whose client has one of these inside.

**Contents:** [`Io`](#io), [`Live`](#live), [`Config`](#config), [`Client`](#client), [`Page`](#page), [`ProxyHost`](#proxyhost), [`proxy_config`](#proxy-config), [`FakeApi`](#fakeapi), [`FakeReply`](#fakereply), [`SentRequest`](#sentrequest), [`JoinDecision`](#joindecision), [`Response`](#response), [`MessageQuery`](#messagequery), [`AuditLogQuery`](#auditlogquery), [`EntitlementQuery`](#entitlementquery), [`CountGuildScheduledEventUsersQuery`](#countguildscheduledeventusersquery), [`ListGuildScheduledEventExceptionUsersQuery`](#listguildscheduledeventexceptionusersquery), [`GetLobbyMessagesQuery`](#getlobbymessagesquery), [`GetCurrentUserApplicationEntitlementsQuery`](#getcurrentuserapplicationentitlementsquery), [`ExecuteGithubCompatibleWebhookQuery`](#executegithubcompatiblewebhookquery), [`ExecuteSlackCompatibleWebhookQuery`](#executeslackcompatiblewebhookquery), [`MessageSearch`](#messagesearch), [`MessageSearchResult`](#messagesearchresult), [`ThreadSearch`](#threadsearch)

<h2 id="io">Io</h2>

```rust
pub bundle Io = { http.Client, discord.store.Store, std.sys.Clock, std.sys.Random }
```

Everything a request may use. Write `needs { discord.rest.Io }` on functions that send some.

<h2 id="live">Live</h2>

```rust
pub bundle Live = { http.Client.Host, discord.store.Memory }
```

The real thing, for `provide` in `main`. State is kept in memory.

<h2 id="config">Config</h2>

```rust
pub struct Config {
    /// How long one call may wait for rate limits before it fails with `Error.RateLimited`.
    pub max_wait_ms: u64 = 60_000,
    /// How often a failed request is tried again, when that can't do anything twice.
    pub max_retries: u64 = 3,
    /// Discord allows 50 unless it has raised the limit for your bot.
    pub requests_per_second: u64 = 50,
    /// Discord blocks an address for a while after 10,000 requests in ten minutes that were refused
    /// with status 401, 403 or 429. The client stops at this number, and goes on when the ten
    /// minutes are over.
    pub max_invalid_requests: u64 = 9_000,
    /// Names the outbound address that invalid requests are counted for.
    pub egress: str = "default",
    /// How long one request may take.
    pub timeout_ms: u64 = 60_000,
    /// Who messages may ping, unless a message says otherwise.
    pub allowed_mentions: discord.AllowedMentions = discord.AllowedMentions {},
    /// Where the API is, for a proxy such as nirn-proxy that keeps to the limits for many programs.
    ///
    /// **The token is sent there.** Use a plain `http://` address only within your own private
    /// network, and see ProxyHost for what to provide in `main`.
    pub api_url: str = "https://discord.com/api/v10",
}
```

How a [`Client`](#client) behaves.

<h2 id="client">Client</h2>

```rust
pub struct Client {
    // private fields
}
```

Sends requests to Discord as a bot. One client can serve many tasks.

It waits for rate limits by itself, and repeats a request after a broken connection or an error
on Discord's side if that can't do anything twice.

<h3 id="client-new">Client.new</h3>

```rust
pub fn Client.new(token: std.Redacted<str>, config: Config = Config {}) -> Client fails { discord.Error }
```

Makes a client for a bot's token. Nothing is sent yet.

<h3 id="client-bearer">Client.bearer</h3>

```rust
pub fn Client.bearer(token: discord.Token, config: Config = Config {}) -> Client fails { discord.Error }
```

Makes a client that acts for a user, with a token from OAuth2. It can only do what the token's
scopes allow.

<h3 id="client-without-token">Client.without_token</h3>

```rust
pub fn Client.without_token(config: Config = Config {}) -> Client fails { discord.Error }
```

Makes a client without a token, which is enough to post through webhooks.

<h3 id="client-close">Client.close</h3>

```rust
pub fn Client.close(move c: Client)
```

Frees the client. Write `defer client.close()` right after making it.

<h3 id="client-request">Client.request</h3>

```rust
pub fn Client.request(c: Client, method: http.Method, path: str, json: str = "") -> str needs { Io } fails { discord.Error }
```

Sends a request that this package has no method for. Returns the answer's JSON, or an empty
text if there is none.

`path` is what follows `/api/v10`, such as `/guilds/123/invites`. Put only encoded text in it.
A request that isn't a `Get`, `Put` or `Delete` is sent once, because it may not be safe to repeat.

<h3 id="client-edit-channel">Client.edit_channel</h3>

```rust
pub fn Client.edit_channel(c: Client, channel: discord.ChannelId, options: discord.ChannelOptions, reason: str = "") -> discord.Channel needs { Io } fails { discord.Error }
```

Changes a channel or thread.

<h3 id="client-get-channel-member-permissions">Client.get_channel_member_permissions</h3>

```rust
pub fn Client.get_channel_member_permissions(c: Client, channel: discord.ChannelId, user: discord.UserId) -> discord.Permissions needs { Io } fails { discord.Error }
```

What a member may do in a channel, worked out by Discord. See `permissions_in` to do it without a request.

<h3 id="client-get-channel-role-permissions">Client.get_channel_role_permissions</h3>

```rust
pub fn Client.get_channel_role_permissions(c: Client, channel: discord.ChannelId, role: discord.RoleId) -> discord.Permissions needs { Io } fails { discord.Error }
```

Returns the channel role permissions.

<h3 id="client-edit-channel-overwrite">Client.edit_channel_overwrite</h3>

```rust
pub fn Client.edit_channel_overwrite(c: Client, channel: discord.ChannelId, overwrite: discord.Overwrite, reason: str = "") needs { Io } fails { discord.Error }
```

Sets what one role or member may do in a channel.

<h3 id="client-delete-channel-overwrite">Client.delete_channel_overwrite</h3>

```rust
pub fn Client.delete_channel_overwrite(c: Client, channel: discord.ChannelId, id: discord.Snowflake, reason: str = "") needs { Io } fails { discord.Error }
```

Goes back to what the server's roles allow, for one role or member.

<h3 id="client-set-voice-channel-status">Client.set_voice_channel_status</h3>

```rust
pub fn Client.set_voice_channel_status(c: Client, channel: discord.ChannelId, status: str, reason: str = "") needs { Io } fails { discord.Error }
```

Sets the text under a voice channel's name. An empty one removes it.

<h3 id="client-follow-announcement-channel">Client.follow_announcement_channel</h3>

```rust
pub fn Client.follow_announcement_channel(c: Client, channel: discord.ChannelId, target: discord.ChannelId, reason: str = "") -> discord.FollowedChannel needs { Io } fails { discord.Error }
```

Copies the channel's published messages to `target` from now on.

<h3 id="client-get-channel-invites">Client.get_channel_invites</h3>

```rust
pub fn Client.get_channel_invites(c: Client, channel: discord.ChannelId) -> Vec<discord.Invite> needs { Io } fails { discord.Error }
```

Returns the channel invites.

<h3 id="client-create-invite">Client.create_invite</h3>

```rust
pub fn Client.create_invite(c: Client, channel: discord.ChannelId, options: discord.NewInvite = discord.NewInvite {}, reason: str = "") -> discord.Invite needs { Io } fails { discord.Error }
```

Makes an invite to a channel, for one day unless the options say otherwise.

<h3 id="client-add-group-dm-recipient">Client.add_group_dm_recipient</h3>

```rust
pub fn Client.add_group_dm_recipient(c: Client, channel: discord.ChannelId, user: discord.UserId, access_token: discord.Token, nick: str = "") needs { Io } fails { discord.Error }
```

Needs an access token of the user with the `gdm.join` scope.

<h3 id="client-remove-group-dm-recipient">Client.remove_group_dm_recipient</h3>

```rust
pub fn Client.remove_group_dm_recipient(c: Client, channel: discord.ChannelId, user: discord.UserId) needs { Io } fails { discord.Error }
```

Removes the group DM recipient.

<h3 id="client-create-thread">Client.create_thread</h3>

```rust
pub fn Client.create_thread(c: Client, channel: discord.ChannelId, options: discord.NewThread, reason: str = "") -> discord.Channel needs { Io } fails { discord.Error }
```

Starts a thread without a message. See also `start_thread`.

<h3 id="client-join-thread">Client.join_thread</h3>

```rust
pub fn Client.join_thread(c: Client, thread: discord.ChannelId) needs { Io } fails { discord.Error }
```

Makes the bot join a thread.

<h3 id="client-leave-thread">Client.leave_thread</h3>

```rust
pub fn Client.leave_thread(c: Client, thread: discord.ChannelId) needs { Io } fails { discord.Error }
```

Makes the bot leave a thread.

<h3 id="client-add-thread-member">Client.add_thread_member</h3>

```rust
pub fn Client.add_thread_member(c: Client, thread: discord.ChannelId, user: discord.UserId) needs { Io } fails { discord.Error }
```

Adds someone to a thread.

<h3 id="client-remove-thread-member">Client.remove_thread_member</h3>

```rust
pub fn Client.remove_thread_member(c: Client, thread: discord.ChannelId, user: discord.UserId) needs { Io } fails { discord.Error }
```

Removes someone from a thread.

<h3 id="client-get-thread-member">Client.get_thread_member</h3>

```rust
pub fn Client.get_thread_member(c: Client, thread: discord.ChannelId, user: discord.UserId) -> discord.ThreadMember needs { Io } fails { discord.Error }
```

Returns the thread member.

<h3 id="client-get-thread-members">Client.get_thread_members</h3>

```rust
pub fn Client.get_thread_members(c: Client, thread: discord.ChannelId, page: Page = Page {}) -> Vec<discord.ThreadMember> needs { Io } fails { discord.Error }
```

Needs the privileged `GuildMembers` intent to be on in the Developer Portal.

<h3 id="client-get-public-archived-threads">Client.get_public_archived_threads</h3>

```rust
pub fn Client.get_public_archived_threads(c: Client, channel: discord.ChannelId, limit: u64 = 50, before: str = "") -> discord.ThreadList needs { Io } fails { discord.Error }
```

Hidden threads, latest first. For the next ones pass the last `archive_timestamp` as `before`.

<h3 id="client-get-private-archived-threads">Client.get_private_archived_threads</h3>

```rust
pub fn Client.get_private_archived_threads(c: Client, channel: discord.ChannelId, limit: u64 = 50, before: str = "") -> discord.ThreadList needs { Io } fails { discord.Error }
```

Returns the private archived threads.

<h3 id="client-get-joined-private-archived-threads">Client.get_joined_private_archived_threads</h3>

```rust
pub fn Client.get_joined_private_archived_threads(c: Client, channel: discord.ChannelId, page: Page = Page {}) -> discord.ThreadList needs { Io } fails { discord.Error }
```

Those the bot is in.

<h3 id="client-get-active-threads">Client.get_active_threads</h3>

```rust
pub fn Client.get_active_threads(c: Client, guild: discord.GuildId) -> discord.ThreadList needs { Io } fails { discord.Error }
```

All threads of the server that aren't hidden.

<h3 id="client-send-soundboard-sound">Client.send_soundboard_sound</h3>

```rust
pub fn Client.send_soundboard_sound(c: Client, channel: discord.ChannelId, sound: discord.SoundId, source: Option<discord.GuildId> = .None) needs { Io } fails { discord.Error }
```

Plays a sound in the voice channel the bot is in. `source` is the server of the sound, if it is another one.

<h3 id="client-get-poll-voters">Client.get_poll_voters</h3>

```rust
pub fn Client.get_poll_voters(c: Client, channel: discord.ChannelId, message: discord.MessageId, answer: u64, page: Page = Page {}) -> Vec<discord.User> needs { Io } fails { discord.Error }
```

Who voted for an answer of a poll.

<h3 id="client-end-poll">Client.end_poll</h3>

```rust
pub fn Client.end_poll(c: Client, channel: discord.ChannelId, message: discord.MessageId) -> discord.Message needs { Io } fails { discord.Error }
```

Ends one of the bot's polls now.

<h3 id="client-get-global-command">Client.get_global_command</h3>

```rust
pub fn Client.get_global_command(c: Client, app: discord.ApplicationId, command: discord.CommandId) -> discord.Command needs { Io } fails { discord.Error }
```

Returns the global command.

<h3 id="client-create-global-command">Client.create_global_command</h3>

```rust
pub fn Client.create_global_command(c: Client, app: discord.ApplicationId, options: discord.Command) -> discord.Command needs { Io } fails { discord.Error }
```

Adds a command, or replaces the one with the same name.

<h3 id="client-edit-global-command">Client.edit_global_command</h3>

```rust
pub fn Client.edit_global_command(c: Client, app: discord.ApplicationId, command: discord.CommandId, options: discord.Command) -> discord.Command needs { Io } fails { discord.Error }
```

Changes the global command.

<h3 id="client-delete-global-command">Client.delete_global_command</h3>

```rust
pub fn Client.delete_global_command(c: Client, app: discord.ApplicationId, command: discord.CommandId) needs { Io } fails { discord.Error }
```

Deletes the global command.

<h3 id="client-get-guild-commands">Client.get_guild_commands</h3>

```rust
pub fn Client.get_guild_commands(c: Client, app: discord.ApplicationId, guild: discord.GuildId, with_localizations: bool = false) -> Vec<discord.Command> needs { Io } fails { discord.Error }
```

The bot's commands in one server. Names and descriptions in other languages only come with `with_localizations`.

<h3 id="client-get-guild-command">Client.get_guild_command</h3>

```rust
pub fn Client.get_guild_command(c: Client, app: discord.ApplicationId, guild: discord.GuildId, command: discord.CommandId) -> discord.Command needs { Io } fails { discord.Error }
```

Returns the server's command.

<h3 id="client-create-guild-command">Client.create_guild_command</h3>

```rust
pub fn Client.create_guild_command(c: Client, app: discord.ApplicationId, guild: discord.GuildId, options: discord.Command) -> discord.Command needs { Io } fails { discord.Error }
```

Adds a command, or replaces the one with the same name.

<h3 id="client-edit-guild-command">Client.edit_guild_command</h3>

```rust
pub fn Client.edit_guild_command(c: Client, app: discord.ApplicationId, guild: discord.GuildId, command: discord.CommandId, options: discord.Command) -> discord.Command needs { Io } fails { discord.Error }
```

Changes the server's command.

<h3 id="client-delete-guild-command">Client.delete_guild_command</h3>

```rust
pub fn Client.delete_guild_command(c: Client, app: discord.ApplicationId, guild: discord.GuildId, command: discord.CommandId) needs { Io } fails { discord.Error }
```

Deletes the server's command.

<h3 id="client-get-guild-command-permissions">Client.get_guild_command_permissions</h3>

```rust
pub fn Client.get_guild_command_permissions(c: Client, app: discord.ApplicationId, guild: discord.GuildId) -> Vec<discord.CommandPermissions> needs { Io } fails { discord.Error }
```

Commands whose use a server's admins have changed.

<h3 id="client-get-command-permissions">Client.get_command_permissions</h3>

```rust
pub fn Client.get_command_permissions(c: Client, app: discord.ApplicationId, guild: discord.GuildId, command: discord.CommandId) -> discord.CommandPermissions needs { Io } fails { discord.Error }
```

Returns the command permissions.

<h3 id="client-edit-command-permissions">Client.edit_command_permissions</h3>

```rust
pub fn Client.edit_command_permissions(c: Client, app: discord.ApplicationId, guild: discord.GuildId, command: discord.CommandId, permissions: Vec<discord.CommandPermission>) -> discord.CommandPermissions needs { Io } fails { discord.Error }
```

Needs a [`Client.bearer`](#client-bearer) client of a user who manages the server. Bots can't do this.

<h3 id="client-create-guild-sticker">Client.create_guild_sticker</h3>

```rust
pub fn Client.create_guild_sticker(c: Client, guild: discord.GuildId, name: str, tags: str, file: discord.File, description: str = "", reason: str = "") -> discord.Sticker needs { Io } fails { discord.Error }
```

Uploads a sticker: a PNG, animated PNG, GIF or Lottie file of at most 512 KiB. `tags` are words
that suggest it.

<h3 id="client-get-guild-emojis">Client.get_guild_emojis</h3>

```rust
pub fn Client.get_guild_emojis(c: Client, guild: discord.GuildId) -> Vec<discord.Emoji> needs { Io } fails { discord.Error }
```

Returns the server's emojis.

<h3 id="client-get-guild-emoji">Client.get_guild_emoji</h3>

```rust
pub fn Client.get_guild_emoji(c: Client, guild: discord.GuildId, emoji: discord.EmojiId) -> discord.Emoji needs { Io } fails { discord.Error }
```

Returns the server's emoji.

<h3 id="client-create-guild-emoji">Client.create_guild_emoji</h3>

```rust
pub fn Client.create_guild_emoji(c: Client, guild: discord.GuildId, name: str, image: str, roles: Vec<discord.RoleId> = [], reason: str = "") -> discord.Emoji needs { Io } fails { discord.Error }
```

Uploads an emoji of at most 256 KiB. `image` is from `discord.data_uri`.

<h3 id="client-edit-guild-emoji">Client.edit_guild_emoji</h3>

```rust
pub fn Client.edit_guild_emoji(c: Client, guild: discord.GuildId, emoji: discord.EmojiId, name: str, roles: Vec<discord.RoleId> = [], reason: str = "") -> discord.Emoji needs { Io } fails { discord.Error }
```

Without `roles` everyone may use it.

<h3 id="client-delete-guild-emoji">Client.delete_guild_emoji</h3>

```rust
pub fn Client.delete_guild_emoji(c: Client, guild: discord.GuildId, emoji: discord.EmojiId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the server's emoji.

<h3 id="client-get-application-emojis">Client.get_application_emojis</h3>

```rust
pub fn Client.get_application_emojis(c: Client, app: discord.ApplicationId) -> Vec<discord.Emoji> needs { Io } fails { discord.Error }
```

The app's own emojis, which it can use everywhere.

<h3 id="client-get-application-emoji">Client.get_application_emoji</h3>

```rust
pub fn Client.get_application_emoji(c: Client, app: discord.ApplicationId, emoji: discord.EmojiId) -> discord.Emoji needs { Io } fails { discord.Error }
```

Returns the application emoji.

<h3 id="client-create-application-emoji">Client.create_application_emoji</h3>

```rust
pub fn Client.create_application_emoji(c: Client, app: discord.ApplicationId, name: str, image: str) -> discord.Emoji needs { Io } fails { discord.Error }
```

Creates an application emoji.

<h3 id="client-edit-application-emoji">Client.edit_application_emoji</h3>

```rust
pub fn Client.edit_application_emoji(c: Client, app: discord.ApplicationId, emoji: discord.EmojiId, name: str) -> discord.Emoji needs { Io } fails { discord.Error }
```

Changes the application emoji.

<h3 id="client-delete-application-emoji">Client.delete_application_emoji</h3>

```rust
pub fn Client.delete_application_emoji(c: Client, app: discord.ApplicationId, emoji: discord.EmojiId) needs { Io } fails { discord.Error }
```

Deletes the application emoji.

<h3 id="client-get-sticker">Client.get_sticker</h3>

```rust
pub fn Client.get_sticker(c: Client, sticker: discord.StickerId) -> discord.Sticker needs { Io } fails { discord.Error }
```

Returns the sticker.

<h3 id="client-get-sticker-packs">Client.get_sticker_packs</h3>

```rust
pub fn Client.get_sticker_packs(c: Client) -> Vec<discord.StickerPack> needs { Io } fails { discord.Error }
```

Discord's own stickers.

<h3 id="client-get-sticker-pack">Client.get_sticker_pack</h3>

```rust
pub fn Client.get_sticker_pack(c: Client, pack: discord.StickerPackId) -> discord.StickerPack needs { Io } fails { discord.Error }
```

Returns the sticker pack.

<h3 id="client-get-guild-stickers">Client.get_guild_stickers</h3>

```rust
pub fn Client.get_guild_stickers(c: Client, guild: discord.GuildId) -> Vec<discord.Sticker> needs { Io } fails { discord.Error }
```

Returns the server's stickers.

<h3 id="client-get-guild-sticker">Client.get_guild_sticker</h3>

```rust
pub fn Client.get_guild_sticker(c: Client, guild: discord.GuildId, sticker: discord.StickerId) -> discord.Sticker needs { Io } fails { discord.Error }
```

Returns the server's sticker.

<h3 id="client-edit-guild-sticker">Client.edit_guild_sticker</h3>

```rust
pub fn Client.edit_guild_sticker(c: Client, guild: discord.GuildId, sticker: discord.StickerId, options: discord.StickerEdit, reason: str = "") -> discord.Sticker needs { Io } fails { discord.Error }
```

Changes the server's sticker.

<h3 id="client-delete-guild-sticker">Client.delete_guild_sticker</h3>

```rust
pub fn Client.delete_guild_sticker(c: Client, guild: discord.GuildId, sticker: discord.StickerId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the server's sticker.

<h3 id="client-get-default-sounds">Client.get_default_sounds</h3>

```rust
pub fn Client.get_default_sounds(c: Client) -> Vec<discord.Sound> needs { Io } fails { discord.Error }
```

Discord's own sounds.

<h3 id="client-get-guild-sounds">Client.get_guild_sounds</h3>

```rust
pub fn Client.get_guild_sounds(c: Client, guild: discord.GuildId) -> Vec<discord.Sound> needs { Io } fails { discord.Error }
```

Returns the server's sounds.

<h3 id="client-get-guild-sound">Client.get_guild_sound</h3>

```rust
pub fn Client.get_guild_sound(c: Client, guild: discord.GuildId, sound: discord.SoundId) -> discord.Sound needs { Io } fails { discord.Error }
```

Returns the server's sound.

<h3 id="client-create-guild-sound">Client.create_guild_sound</h3>

```rust
pub fn Client.create_guild_sound(c: Client, guild: discord.GuildId, options: discord.NewSound, reason: str = "") -> discord.Sound needs { Io } fails { discord.Error }
```

Uploads a sound of at most 512 KB and 5.2 seconds.

<h3 id="client-edit-guild-sound">Client.edit_guild_sound</h3>

```rust
pub fn Client.edit_guild_sound(c: Client, guild: discord.GuildId, sound: discord.SoundId, options: discord.SoundEdit, reason: str = "") -> discord.Sound needs { Io } fails { discord.Error }
```

Changes the server's sound.

<h3 id="client-delete-guild-sound">Client.delete_guild_sound</h3>

```rust
pub fn Client.delete_guild_sound(c: Client, guild: discord.GuildId, sound: discord.SoundId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the server's sound.

<h3 id="client-get-guild">Client.get_guild</h3>

```rust
pub fn Client.get_guild(c: Client, guild: discord.GuildId) -> discord.Guild needs { Io } fails { discord.Error }
```

Returns the server.

<h3 id="client-get-guild-channels">Client.get_guild_channels</h3>

```rust
pub fn Client.get_guild_channels(c: Client, guild: discord.GuildId) -> Vec<discord.Channel> needs { Io } fails { discord.Error }
```

The server's channels, without threads.

<h3 id="client-get-guild-roles">Client.get_guild_roles</h3>

```rust
pub fn Client.get_guild_roles(c: Client, guild: discord.GuildId) -> Vec<discord.Role> needs { Io } fails { discord.Error }
```

Returns the server's roles.

<h3 id="client-get-member">Client.get_member</h3>

```rust
pub fn Client.get_member(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.Member needs { Io } fails { discord.Error }
```

Returns the member.

<h3 id="client-list-members">Client.list_members</h3>

```rust
pub fn Client.list_members(c: Client, guild: discord.GuildId, limit: u64 = 1000, after: discord.UserId = discord.UserId.new(0)) -> Vec<discord.Member> needs { Io } fails { discord.Error }
```

Up to 1000 members, in the order of their ids. For the next ones pass the last id as `after`.
Needs the privileged `GuildMembers` intent to be on in the Developer Portal.

<h3 id="client-add-member-role">Client.add_member_role</h3>

```rust
pub fn Client.add_member_role(c: Client, guild: discord.GuildId, user: discord.UserId, role: discord.RoleId, reason: str = "") needs { Io } fails { discord.Error }
```

Gives a role to a member.

<h3 id="client-remove-member-role">Client.remove_member_role</h3>

```rust
pub fn Client.remove_member_role(c: Client, guild: discord.GuildId, user: discord.UserId, role: discord.RoleId, reason: str = "") needs { Io } fails { discord.Error }
```

Takes a role from a member.

<h3 id="client-set-nickname">Client.set_nickname</h3>

```rust
pub fn Client.set_nickname(c: Client, guild: discord.GuildId, user: discord.UserId, nick: str, reason: str = "") needs { Io } fails { discord.Error }
```

Sets a member's nickname. An empty one removes it.

<h3 id="client-timeout-member">Client.timeout_member</h3>

```rust
pub fn Client.timeout_member(c: Client, guild: discord.GuildId, user: discord.UserId, until: Option<std.time.Timestamp>, reason: str = "") needs { Io } fails { discord.Error }
```

Keeps a member from talking until a time, at most 28 days ahead. `.None` ends a timeout.

<h3 id="client-kick-member">Client.kick_member</h3>

```rust
pub fn Client.kick_member(c: Client, guild: discord.GuildId, user: discord.UserId, reason: str = "") needs { Io } fails { discord.Error }
```

Removes a member, who can join again.

<h3 id="client-ban-member">Client.ban_member</h3>

```rust
pub fn Client.ban_member(c: Client, guild: discord.GuildId, user: discord.UserId, delete_message_seconds: u64 = 0, reason: str = "") needs { Io } fails { discord.Error }
```

Bans a user, and deletes their messages of the last `delete_message_seconds`, up to a week.

<h3 id="client-unban-member">Client.unban_member</h3>

```rust
pub fn Client.unban_member(c: Client, guild: discord.GuildId, user: discord.UserId, reason: str = "") needs { Io } fails { discord.Error }
```

Lifts a ban.

<h3 id="client-get-user">Client.get_user</h3>

```rust
pub fn Client.get_user(c: Client, user: discord.UserId) -> discord.User needs { Io } fails { discord.Error }
```

Returns the user.

<h3 id="client-get-current-user">Client.get_current_user</h3>

```rust
pub fn Client.get_current_user(c: Client) -> discord.User needs { Io } fails { discord.Error }
```

The bot itself.

<h3 id="client-get-gateway-bot">Client.get_gateway_bot</h3>

```rust
pub fn Client.get_gateway_bot(c: Client) -> discord.GatewayBot needs { Io } fails { discord.Error }
```

Where to connect, with how many shards, and how often.

<h3 id="client-get-guild-join-requests">Client.get_guild_join_requests</h3>

```rust
pub fn Client.get_guild_join_requests(c: Client, guild: discord.GuildId, status: str = "SUBMITTED", page: Page = Page {}) -> discord.GuildJoinRequests needs { Io } fails { discord.Error }
```

Lists applications to join the server. For pending applications use `SUBMITTED`.

<h3 id="client-review-guild-join-request">Client.review_guild_join_request</h3>

```rust
pub fn Client.review_guild_join_request(c: Client, guild: discord.GuildId, request: discord.Snowflake, decision: JoinDecision) -> discord.GuildJoinRequest needs { Io } fails { discord.Error }
```

Reviews one application. A rejection can include a reason.

<h3 id="client-create-response">Client.create_response</h3>

```rust
pub fn Client.create_response(c: Client, i: discord.Interaction, response: Response, with_message: bool = true) -> Option<discord.Message> needs { Io } fails { discord.Error }
```

Answers an interaction. Discord accepts one answer, within 3 seconds.

Returns the message if the answer made one, unless `with_message` is false, which saves some traffic.

<h3 id="client-get-response">Client.get_response</h3>

```rust
pub fn Client.get_response(c: Client, i: discord.Interaction) -> discord.Message needs { Io } fails { discord.Error }
```

The bot's first answer to an interaction.

<h3 id="client-edit-response">Client.edit_response</h3>

```rust
pub fn Client.edit_response<M: discord.IntoEdit>(c: Client, i: discord.Interaction, edit: M) -> discord.Message needs { Io } fails { discord.Error }
```

Changes the first answer, or fills in a deferred one. Works for 15 minutes.

<h3 id="client-delete-response">Client.delete_response</h3>

```rust
pub fn Client.delete_response(c: Client, i: discord.Interaction) needs { Io } fails { discord.Error }
```

Deletes the response.

<h3 id="client-create-followup">Client.create_followup</h3>

```rust
pub fn Client.create_followup<M: discord.IntoMessage>(c: Client, i: discord.Interaction, message: M) -> discord.Message needs { Io } fails { discord.Error }
```

Sends another message after the first answer.

Discord can't recognize a repeated one here, so it is sent again only if it surely didn't arrive.

<h3 id="client-get-followup">Client.get_followup</h3>

```rust
pub fn Client.get_followup(c: Client, i: discord.Interaction, message: discord.MessageId) -> discord.Message needs { Io } fails { discord.Error }
```

A later message of the bot, from [`Client.create_followup`](#client-create-followup).

<h3 id="client-edit-followup">Client.edit_followup</h3>

```rust
pub fn Client.edit_followup<M: discord.IntoEdit>(c: Client, i: discord.Interaction, message: discord.MessageId, edit: M) -> discord.Message needs { Io } fails { discord.Error }
```

Changes the followup.

<h3 id="client-delete-followup">Client.delete_followup</h3>

```rust
pub fn Client.delete_followup(c: Client, i: discord.Interaction, message: discord.MessageId) needs { Io } fails { discord.Error }
```

Deletes the followup.

<h3 id="client-set-global-commands">Client.set_global_commands</h3>

```rust
pub fn Client.set_global_commands(c: Client, app: discord.ApplicationId, commands: Vec<discord.Command>) -> Vec<discord.Command> needs { Io } fails { discord.Error }
```

Replaces all of the bot's global commands with these.

<h3 id="client-set-guild-commands">Client.set_guild_commands</h3>

```rust
pub fn Client.set_guild_commands(c: Client, app: discord.ApplicationId, guild: discord.GuildId, commands: Vec<discord.Command>) -> Vec<discord.Command> needs { Io } fails { discord.Error }
```

Replaces all of the bot's commands in one server with these. Handy for trying commands out.

<h3 id="client-get-global-commands">Client.get_global_commands</h3>

```rust
pub fn Client.get_global_commands(c: Client, app: discord.ApplicationId, with_localizations: bool = false) -> Vec<discord.Command> needs { Io } fails { discord.Error }
```

The bot's global commands. Names and descriptions in other languages only come with `with_localizations`.

<h3 id="client-get-invite-target-users">Client.get_invite_target_users</h3>

```rust
pub fn Client.get_invite_target_users(c: Client, code: str) -> Vec<discord.UserId> needs { Io } fails { discord.Error }
```

The users that an invite is for, if it is only for some.

<h3 id="client-get-invite">Client.get_invite</h3>

```rust
pub fn Client.get_invite(c: Client, code: str) -> discord.Invite needs { Io } fails { discord.Error }
```

Returns the invite.

<h3 id="client-delete-invite">Client.delete_invite</h3>

```rust
pub fn Client.delete_invite(c: Client, code: str, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the invite.

<h3 id="client-add-invite-target-user">Client.add_invite_target_user</h3>

```rust
pub fn Client.add_invite_target_user(c: Client, code: str, user: discord.UserId) needs { Io } fails { discord.Error }
```

Lets another user accept an invite that is only for some.

<h3 id="client-remove-invite-target-user">Client.remove_invite_target_user</h3>

```rust
pub fn Client.remove_invite_target_user(c: Client, code: str, user: discord.UserId) needs { Io } fails { discord.Error }
```

Removes the invite target user.

<h3 id="client-bulk-add-invite-target-users">Client.bulk_add_invite_target_users</h3>

```rust
pub fn Client.bulk_add_invite_target_users(c: Client, code: str, users: Vec<discord.UserId>) needs { Io } fails { discord.Error }
```

Up to 1000 users.

<h3 id="client-bulk-delete-invite-target-users">Client.bulk_delete_invite_target_users</h3>

```rust
pub fn Client.bulk_delete_invite_target_users(c: Client, code: str, users: Vec<discord.UserId>) needs { Io } fails { discord.Error }
```

Deletes the invite target users.

<h3 id="client-update-invite-target-users">Client.update_invite_target_users</h3>

```rust
pub fn Client.update_invite_target_users(c: Client, code: str, csv: discord.File) needs { Io } fails { discord.Error }
```

Replaces the invite's target users with a single-column CSV of user IDs.
Check [`Client.get_invite_target_users_job_status`](#client-get-invite-target-users-job-status) for progress.

<h3 id="client-get-invite-target-users-job-status">Client.get_invite_target_users_job_status</h3>

```rust
pub fn Client.get_invite_target_users_job_status(c: Client, code: str) -> discord.InviteTargetJob needs { Io } fails { discord.Error }
```

Returns the invite target users job status.

<h3 id="client-create-message">Client.create_message</h3>

```rust
pub fn Client.create_message<M: discord.IntoMessage>(c: Client, channel: discord.ChannelId, message: M) -> discord.Message needs { Io } fails { discord.Error }
```

Sends a message: text, an `Embed` or `MessageOptions`.

It carries a random number by which Discord recognizes a repeated request, so a message isn't
posted twice even if the connection breaks and the client tries again.

<h3 id="client-edit-message">Client.edit_message</h3>

```rust
pub fn Client.edit_message<M: discord.IntoEdit>(c: Client, channel: discord.ChannelId, message: discord.MessageId, edit: M) -> discord.Message needs { Io } fails { discord.Error }
```

Changes one of the bot's messages. Descriptions of added files are left out.

<h3 id="client-delete-message">Client.delete_message</h3>

```rust
pub fn Client.delete_message(c: Client, channel: discord.ChannelId, message: discord.MessageId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes a message.

<h3 id="client-bulk-delete-messages">Client.bulk_delete_messages</h3>

```rust
pub fn Client.bulk_delete_messages(c: Client, channel: discord.ChannelId, messages: Vec<discord.MessageId>, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes 2 to 100 messages at once. None may be older than two weeks.

<h3 id="client-get-message">Client.get_message</h3>

```rust
pub fn Client.get_message(c: Client, channel: discord.ChannelId, message: discord.MessageId) -> discord.Message needs { Io } fails { discord.Error }
```

Returns the message.

<h3 id="client-get-messages">Client.get_messages</h3>

```rust
pub fn Client.get_messages(c: Client, channel: discord.ChannelId, query: MessageQuery = MessageQuery {}) -> Vec<discord.Message> needs { Io } fails { discord.Error }
```

A channel's messages, newest first.

<h3 id="client-create-reaction">Client.create_reaction</h3>

```rust
pub fn Client.create_reaction(c: Client, channel: discord.ChannelId, message: discord.MessageId, emoji: discord.Emoji) needs { Io } fails { discord.Error }
```

Reacts to a message as the bot.

<h3 id="client-delete-own-reaction">Client.delete_own_reaction</h3>

```rust
pub fn Client.delete_own_reaction(c: Client, channel: discord.ChannelId, message: discord.MessageId, emoji: discord.Emoji) needs { Io } fails { discord.Error }
```

Takes back the bot's reaction.

<h3 id="client-delete-user-reaction">Client.delete_user_reaction</h3>

```rust
pub fn Client.delete_user_reaction(c: Client, channel: discord.ChannelId, message: discord.MessageId, emoji: discord.Emoji, user: discord.UserId) needs { Io } fails { discord.Error }
```

Removes someone else's reaction.

<h3 id="client-get-reactions">Client.get_reactions</h3>

```rust
pub fn Client.get_reactions(c: Client, channel: discord.ChannelId, message: discord.MessageId, emoji: discord.Emoji, page: Page = Page {}, burst: bool = false) -> Vec<discord.User> needs { Io } fails { discord.Error }
```

Who reacted with an emoji, in the order of their ids. `burst` asks for super reactions.

<h3 id="client-delete-all-reactions">Client.delete_all_reactions</h3>

```rust
pub fn Client.delete_all_reactions(c: Client, channel: discord.ChannelId, message: discord.MessageId) needs { Io } fails { discord.Error }
```

Removes all reactions of a message.

<h3 id="client-delete-emoji-reactions">Client.delete_emoji_reactions</h3>

```rust
pub fn Client.delete_emoji_reactions(c: Client, channel: discord.ChannelId, message: discord.MessageId, emoji: discord.Emoji) needs { Io } fails { discord.Error }
```

Removes everyone's reactions with one emoji.

<h3 id="client-crosspost-message">Client.crosspost_message</h3>

```rust
pub fn Client.crosspost_message(c: Client, channel: discord.ChannelId, message: discord.MessageId) -> discord.Message needs { Io } fails { discord.Error }
```

Publishes a message of an announcement channel to all channels that follow it.

<h3 id="client-get-pins">Client.get_pins</h3>

```rust
pub fn Client.get_pins(c: Client, channel: discord.ChannelId, limit: u64 = 50, before: str = "") -> discord.Pins needs { Io } fails { discord.Error }
```

Up to 50 pinned messages, latest first. For the next ones pass the last `pinned_at` as `before`.

<h3 id="client-pin-message">Client.pin_message</h3>

```rust
pub fn Client.pin_message(c: Client, channel: discord.ChannelId, message: discord.MessageId, reason: str = "") needs { Io } fails { discord.Error }
```

Pins a message.

<h3 id="client-unpin-message">Client.unpin_message</h3>

```rust
pub fn Client.unpin_message(c: Client, channel: discord.ChannelId, message: discord.MessageId, reason: str = "") needs { Io } fails { discord.Error }
```

Unpins a message.

<h3 id="client-trigger-typing">Client.trigger_typing</h3>

```rust
pub fn Client.trigger_typing(c: Client, channel: discord.ChannelId) needs { Io } fails { discord.Error }
```

Shows "is typing" for ten seconds, or until the bot sends a message.

<h3 id="client-get-channel">Client.get_channel</h3>

```rust
pub fn Client.get_channel(c: Client, channel: discord.ChannelId) -> discord.Channel needs { Io } fails { discord.Error }
```

Returns the channel.

<h3 id="client-delete-channel">Client.delete_channel</h3>

```rust
pub fn Client.delete_channel(c: Client, channel: discord.ChannelId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes a channel or thread for good, or closes a direct message.

<h3 id="client-start-thread">Client.start_thread</h3>

```rust
pub fn Client.start_thread(c: Client, channel: discord.ChannelId, message: discord.MessageId, name: str, auto_archive_duration: Option<u64> = .None, reason: str = "") -> discord.Channel needs { Io } fails { discord.Error }
```

Starts a thread from a message. `auto_archive_duration` is after how many quiet minutes it is
hidden: 60, 1440, 4320 or 10080.

<h3 id="client-create-forum-post">Client.create_forum_post</h3>

```rust
pub fn Client.create_forum_post(c: Client, channel: discord.ChannelId, post: discord.ForumPost, reason: str = "") -> discord.Channel needs { Io } fails { discord.Error }
```

Starts a post in a forum or media channel. The post is a thread, which this returns.

<h3 id="client-create-dm">Client.create_dm</h3>

```rust
pub fn Client.create_dm(c: Client, user: discord.UserId) -> discord.Channel needs { Io } fails { discord.Error }
```

Opens the direct message channel with a user. Send to its id.

<h3 id="client-get-audit-log">Client.get_audit_log</h3>

```rust
pub fn Client.get_audit_log(c: Client, guild: discord.GuildId, query: AuditLogQuery = AuditLogQuery {}) -> discord.AuditLog needs { Io } fails { discord.Error }
```

Needs the `ViewAuditLog` permission.

<h3 id="client-get-bans">Client.get_bans</h3>

```rust
pub fn Client.get_bans(c: Client, guild: discord.GuildId, page: Page = Page {}) -> Vec<discord.Ban> needs { Io } fails { discord.Error }
```

Up to 1000 bans, in the order of the users' ids.

<h3 id="client-get-ban">Client.get_ban</h3>

```rust
pub fn Client.get_ban(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.Ban needs { Io } fails { discord.Error }
```

Fails with `is_not_found` if the user isn't banned.

<h3 id="client-bulk-ban">Client.bulk_ban</h3>

```rust
pub fn Client.bulk_ban(c: Client, guild: discord.GuildId, users: Vec<discord.UserId>, delete_message_seconds: u64 = 0, reason: str = "") -> discord.BulkBan needs { Io } fails { discord.Error }
```

Bans up to 200 users at once.

<h3 id="client-get-prune-count">Client.get_prune_count</h3>

```rust
pub fn Client.get_prune_count(c: Client, guild: discord.GuildId, days: u64 = 7, roles: Vec<discord.RoleId> = []) -> Option<u64> needs { Io } fails { discord.Error }
```

How many members [`Client.begin_prune`](#client-begin-prune) would remove.

<h3 id="client-begin-prune">Client.begin_prune</h3>

```rust
pub fn Client.begin_prune(c: Client, guild: discord.GuildId, days: u64 = 7, roles: Vec<discord.RoleId> = [], reason: str = "") needs { Io } fails { discord.Error }
```

Removes members who haven't been online for `days`, 1 to 30, and have no roles but these.

<h3 id="client-get-auto-moderation-rules">Client.get_auto_moderation_rules</h3>

```rust
pub fn Client.get_auto_moderation_rules(c: Client, guild: discord.GuildId) -> Vec<discord.AutoModerationRule> needs { Io } fails { discord.Error }
```

Returns the auto moderation rules.

<h3 id="client-get-auto-moderation-rule">Client.get_auto_moderation_rule</h3>

```rust
pub fn Client.get_auto_moderation_rule(c: Client, guild: discord.GuildId, rule: discord.AutoModerationRuleId) -> discord.AutoModerationRule needs { Io } fails { discord.Error }
```

Returns the auto moderation rule.

<h3 id="client-create-auto-moderation-rule">Client.create_auto_moderation_rule</h3>

```rust
pub fn Client.create_auto_moderation_rule(c: Client, guild: discord.GuildId, options: discord.AutoModerationRuleOptions, reason: str = "") -> discord.AutoModerationRule needs { Io } fails { discord.Error }
```

Creates an auto moderation rule.

<h3 id="client-edit-auto-moderation-rule">Client.edit_auto_moderation_rule</h3>

```rust
pub fn Client.edit_auto_moderation_rule(c: Client, guild: discord.GuildId, rule: discord.AutoModerationRuleId, options: discord.AutoModerationRuleOptions, reason: str = "") -> discord.AutoModerationRule needs { Io } fails { discord.Error }
```

Changes the auto moderation rule.

<h3 id="client-delete-auto-moderation-rule">Client.delete_auto_moderation_rule</h3>

```rust
pub fn Client.delete_auto_moderation_rule(c: Client, guild: discord.GuildId, rule: discord.AutoModerationRuleId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the auto moderation rule.

<h3 id="client-exchange-code">Client.exchange_code</h3>

```rust
pub fn Client.exchange_code(c: Client, app: discord.ApplicationId, secret: discord.Token, code: str, redirect_uri: str, code_verifier: str = "") -> discord.AccessToken needs { Io } fails { discord.Error }
```

Swaps the code that Discord added to your address for the user's access token. `redirect_uri` is
the same as in `discord.authorization_url`, and `code_verifier` is for PKCE.

Check first that `state` came back unchanged. Works with any client, also [`Client.without_token`](#client-without-token).

<h3 id="client-exchange-code-pkce">Client.exchange_code_pkce</h3>

```rust
pub fn Client.exchange_code_pkce(c: Client, app: discord.ApplicationId, code: str, redirect_uri: str, code_verifier: str) -> discord.AccessToken needs { Io } fails { discord.Error }
```

Exchanges a code without a client secret. Check the returned state and issuer first.
Use the original random verifier for the S256 challenge passed to `discord.authorization_url`.

<h3 id="client-refresh-public-token">Client.refresh_public_token</h3>

```rust
pub fn Client.refresh_public_token(c: Client, app: discord.ApplicationId, refresh_token: discord.Token) -> discord.AccessToken needs { Io } fails { discord.Error }
```

Refreshes a token without a secret. Requires Public Client in the Developer Portal.
Confidential clients use [`Client.refresh_token`](#client-refresh-token) even after a PKCE exchange.

<h3 id="client-refresh-token">Client.refresh_token</h3>

```rust
pub fn Client.refresh_token(c: Client, app: discord.ApplicationId, secret: discord.Token, refresh_token: discord.Token) -> discord.AccessToken needs { Io } fails { discord.Error }
```

Gets a new access token. The old refresh token stops working, so store the new one.

<h3 id="client-client-credentials">Client.client_credentials</h3>

```rust
pub fn Client.client_credentials(c: Client, app: discord.ApplicationId, secret: discord.Token, scopes: Vec<str>) -> discord.AccessToken needs { Io } fails { discord.Error }
```

Gets an access token for the app's owner without asking anyone, to try things out. A team's app
only gets the scopes `identify` and `applications.commands.update`.

<h3 id="client-revoke-token">Client.revoke_token</h3>

```rust
pub fn Client.revoke_token(c: Client, app: discord.ApplicationId, secret: discord.Token, token: discord.Token) needs { Io } fails { discord.Error }
```

Ends what a user has allowed. Takes the access token or the refresh token, and ends both.

<h3 id="client-get-skus">Client.get_skus</h3>

```rust
pub fn Client.get_skus(c: Client, app: discord.ApplicationId) -> Vec<discord.Sku> needs { Io } fails { discord.Error }
```

Returns the SKUs.

<h3 id="client-get-entitlements">Client.get_entitlements</h3>

```rust
pub fn Client.get_entitlements(c: Client, app: discord.ApplicationId, query: EntitlementQuery = EntitlementQuery {}) -> Vec<discord.Entitlement> needs { Io } fails { discord.Error }
```

Returns the entitlements.

<h3 id="client-get-entitlement">Client.get_entitlement</h3>

```rust
pub fn Client.get_entitlement(c: Client, app: discord.ApplicationId, entitlement: discord.EntitlementId) -> discord.Entitlement needs { Io } fails { discord.Error }
```

Returns the entitlement.

<h3 id="client-consume-entitlement">Client.consume_entitlement</h3>

```rust
pub fn Client.consume_entitlement(c: Client, app: discord.ApplicationId, entitlement: discord.EntitlementId) needs { Io } fails { discord.Error }
```

Marks something that can be used up as used.

<h3 id="client-create-test-entitlement">Client.create_test_entitlement</h3>

```rust
pub fn Client.create_test_entitlement(c: Client, app: discord.ApplicationId, sku: discord.SkuId, owner: discord.Snowflake, is_guild: bool) -> discord.Entitlement needs { Io } fails { discord.Error }
```

Gives a user or server something for free, to try out what you sell.

<h3 id="client-delete-test-entitlement">Client.delete_test_entitlement</h3>

```rust
pub fn Client.delete_test_entitlement(c: Client, app: discord.ApplicationId, entitlement: discord.EntitlementId) needs { Io } fails { discord.Error }
```

Deletes the test entitlement.

<h3 id="client-get-sku-subscriptions">Client.get_sku_subscriptions</h3>

```rust
pub fn Client.get_sku_subscriptions(c: Client, sku: discord.SkuId, user: discord.UserId, page: Page = Page {}) -> Vec<discord.Subscription> needs { Io } fails { discord.Error }
```

Returns the SKU's subscriptions.

<h3 id="client-get-sku-subscription">Client.get_sku_subscription</h3>

```rust
pub fn Client.get_sku_subscription(c: Client, sku: discord.SkuId, subscription: discord.SubscriptionId) -> discord.Subscription needs { Io } fails { discord.Error }
```

Returns the SKU's subscription.

<h3 id="client-get-application">Client.get_application</h3>

```rust
pub fn Client.get_application(c: Client, application: discord.ApplicationId) -> discord.Application needs { Io } fails { discord.Error }
```

Returns the app. A bot can only ask for its own.

<h3 id="client-update-application">Client.update_application</h3>

```rust
pub fn Client.update_application(c: Client, application: discord.ApplicationId, options: discord.ApplicationEdit) -> discord.Application needs { Io } fails { discord.Error }
```

Changes the app. A bot can only change its own.

<h3 id="client-upload-application-attachment">Client.upload_application_attachment</h3>

```rust
pub fn Client.upload_application_attachment(c: Client, application: discord.ApplicationId, file: discord.File) -> discord.ActivitiesAttachment needs { Io } fails { discord.Error }
```

Uploads a picture for the invitation to an activity.

<h3 id="client-get-guild-new-member-welcome">Client.get_guild_new_member_welcome</h3>

```rust
pub fn Client.get_guild_new_member_welcome(c: Client, guild: discord.GuildId) -> Option<discord.ServerGuide> needs { Io } fails { discord.Error }
```

What new members see in the server's guide.

<h3 id="client-count-guild-scheduled-event-users">Client.count_guild_scheduled_event_users</h3>

```rust
pub fn Client.count_guild_scheduled_event_users(c: Client, guild: discord.GuildId, guild_scheduled_event: discord.ScheduledEventId, query: CountGuildScheduledEventUsersQuery = CountGuildScheduledEventUsersQuery {}) -> discord.ScheduledEventUserCount needs { Io } fails { discord.Error }
```

How many people are interested in a scheduled event, also for its single dates.

<h3 id="client-list-guild-scheduled-event-exception-users">Client.list_guild_scheduled_event_exception_users</h3>

```rust
pub fn Client.list_guild_scheduled_event_exception_users(c: Client, guild: discord.GuildId, guild_scheduled_event: discord.ScheduledEventId, guild_scheduled_event_exception: discord.Snowflake, query: ListGuildScheduledEventExceptionUsersQuery = ListGuildScheduledEventExceptionUsersQuery {}) -> Vec<discord.ScheduledEventUser> needs { Io } fails { discord.Error }
```

Who is interested in one date of a repeating event.

<h3 id="client-create-lobby">Client.create_lobby</h3>

```rust
pub fn Client.create_lobby(c: Client, options: discord.NewLobby) -> discord.Lobby needs { Io } fails { discord.Error }
```

Makes a lobby for players.

<h3 id="client-create-or-join-lobby">Client.create_or_join_lobby</h3>

```rust
pub fn Client.create_or_join_lobby(c: Client, options: discord.LobbyJoin) -> discord.Lobby needs { Io } fails { discord.Error }
```

Joins the lobby with this secret, and makes it first if there is none.

<h3 id="client-get-lobby">Client.get_lobby</h3>

```rust
pub fn Client.get_lobby(c: Client, lobby: discord.LobbyId) -> discord.Lobby needs { Io } fails { discord.Error }
```

Returns the lobby.

<h3 id="client-edit-lobby">Client.edit_lobby</h3>

```rust
pub fn Client.edit_lobby(c: Client, lobby: discord.LobbyId, options: discord.LobbyEdit) -> discord.Lobby needs { Io } fails { discord.Error }
```

Changes the lobby.

<h3 id="client-delete-lobby">Client.delete_lobby</h3>

```rust
pub fn Client.delete_lobby(c: Client, lobby: discord.LobbyId) needs { Io } fails { discord.Error }
```

Deletes the lobby.

<h3 id="client-edit-lobby-channel-link">Client.edit_lobby_channel_link</h3>

```rust
pub fn Client.edit_lobby_channel_link(c: Client, lobby: discord.LobbyId, options: discord.LobbyLink) -> discord.Lobby needs { Io } fails { discord.Error }
```

Links the lobby to a text channel, or takes the link away.

<h3 id="client-leave-lobby">Client.leave_lobby</h3>

```rust
pub fn Client.leave_lobby(c: Client, lobby: discord.LobbyId) needs { Io } fails { discord.Error }
```

Takes the user out of the lobby.

<h3 id="client-create-linked-lobby-guild-invite-for-self">Client.create_linked_lobby_guild_invite_for_self</h3>

```rust
pub fn Client.create_linked_lobby_guild_invite_for_self(c: Client, lobby: discord.LobbyId) -> discord.LobbyInvite needs { Io } fails { discord.Error }
```

Makes an invite to the server of the linked channel, for the user.

<h3 id="client-bulk-update-lobby-members">Client.bulk_update_lobby_members</h3>

```rust
pub fn Client.bulk_update_lobby_members(c: Client, lobby: discord.LobbyId, options: Vec<discord.LobbyMemberUpdate>) -> Vec<discord.LobbyMember> needs { Io } fails { discord.Error }
```

Adds, changes and removes up to 25 members at once.

<h3 id="client-add-lobby-member">Client.add_lobby_member</h3>

```rust
pub fn Client.add_lobby_member(c: Client, lobby: discord.LobbyId, user: discord.UserId, options: discord.AddLobbyMember) -> discord.LobbyMember needs { Io } fails { discord.Error }
```

Adds a user to the lobby, or changes their membership.

<h3 id="client-delete-lobby-member">Client.delete_lobby_member</h3>

```rust
pub fn Client.delete_lobby_member(c: Client, lobby: discord.LobbyId, user: discord.UserId) needs { Io } fails { discord.Error }
```

Takes a user out of the lobby.

<h3 id="client-create-linked-lobby-guild-invite-for-user">Client.create_linked_lobby_guild_invite_for_user</h3>

```rust
pub fn Client.create_linked_lobby_guild_invite_for_user(c: Client, lobby: discord.LobbyId, user: discord.UserId) -> discord.LobbyInvite needs { Io } fails { discord.Error }
```

Makes an invite to the server of the linked channel, for a member of the lobby.

<h3 id="client-get-lobby-messages">Client.get_lobby_messages</h3>

```rust
pub fn Client.get_lobby_messages(c: Client, lobby: discord.LobbyId, query: GetLobbyMessagesQuery = GetLobbyMessagesQuery {}) -> Vec<discord.LobbyMessage> needs { Io } fails { discord.Error }
```

Returns the newest messages of the lobby.

<h3 id="client-create-lobby-message">Client.create_lobby_message</h3>

```rust
pub fn Client.create_lobby_message(c: Client, lobby: discord.LobbyId, options: discord.NewLobbyMessage) -> discord.LobbyMessage needs { Io } fails { discord.Error }
```

Sends a message to the lobby.

<h3 id="client-update-lobby-message-external-moderation-metadata">Client.update_lobby_message_external_moderation_metadata</h3>

```rust
pub fn Client.update_lobby_message_external_moderation_metadata(c: Client, lobby: discord.LobbyId, message: discord.MessageId, options: Map<str, str>) needs { Io } fails { discord.Error }
```

Attaches the result of your own moderation to a message in a lobby.

<h3 id="client-get-my-oauth2-application">Client.get_my_oauth2_application</h3>

```rust
pub fn Client.get_my_oauth2_application(c: Client) -> discord.Application needs { Io } fails { discord.Error }
```

The app that the token belongs to.

<h3 id="client-get-public-keys">Client.get_public_keys</h3>

```rust
pub fn Client.get_public_keys(c: Client) -> discord.OAuth2Keys needs { Io } fails { discord.Error }
```

The keys that Discord signs OpenID Connect tokens with. Works without a bot.

<h3 id="client-get-openid-connect-userinfo">Client.get_openid_connect_userinfo</h3>

```rust
pub fn Client.get_openid_connect_userinfo(c: Client) -> discord.OpenIdUser needs { Io } fails { discord.Error }
```

The user, as OpenID Connect describes people.

<h3 id="client-update-user-message-external-moderation-metadata">Client.update_user_message_external_moderation_metadata</h3>

```rust
pub fn Client.update_user_message_external_moderation_metadata(c: Client, user_1: discord.UserId, user_2: discord.UserId, message: discord.MessageId, options: Map<str, str>) needs { Io } fails { discord.Error }
```

Attaches the result of your own moderation to a direct message between two players.

<h3 id="client-partner-sdk-unmerge-provisional-account">Client.partner_sdk_unmerge_provisional_account</h3>

```rust
pub fn Client.partner_sdk_unmerge_provisional_account(c: Client, options: discord.AuthUnmerge) needs { Io } fails { discord.Error }
```

Separates a provisional account from a Discord account again. Works without a bot.

<h3 id="client-bot-partner-sdk-unmerge-provisional-account">Client.bot_partner_sdk_unmerge_provisional_account</h3>

```rust
pub fn Client.bot_partner_sdk_unmerge_provisional_account(c: Client, options: discord.PlayerUnmerge) needs { Io } fails { discord.Error }
```

Separates one of your players' provisional accounts from their Discord account again.

<h3 id="client-partner-sdk-token">Client.partner_sdk_token</h3>

```rust
pub fn Client.partner_sdk_token(c: Client, options: discord.AuthToken) -> discord.ProvisionalToken needs { Io } fails { discord.Error }
```

Trades a login of another service for a provisional account. Works without a bot.

<h3 id="client-bot-partner-sdk-token">Client.bot_partner_sdk_token</h3>

```rust
pub fn Client.bot_partner_sdk_token(c: Client, options: discord.PlayerToken) -> discord.ProvisionalToken needs { Io } fails { discord.Error }
```

Makes a provisional account for one of your players.

<h3 id="client-get-current-user-application-entitlements">Client.get_current_user_application_entitlements</h3>

```rust
pub fn Client.get_current_user_application_entitlements(c: Client, application: discord.ApplicationId, query: GetCurrentUserApplicationEntitlementsQuery = GetCurrentUserApplicationEntitlementsQuery {}) -> Vec<discord.Entitlement> needs { Io } fails { discord.Error }
```

What the user has bought from an app. Needs a client made with [`Client.bearer`](#client-bearer).

<h3 id="client-execute-github-compatible-webhook">Client.execute_github_compatible_webhook</h3>

```rust
pub fn Client.execute_github_compatible_webhook(c: Client, webhook: discord.WebhookId, token: discord.Token, json: str, query: ExecuteGithubCompatibleWebhookQuery = ExecuteGithubCompatibleWebhookQuery {}) needs { Io } fails { discord.Error }
```

Posts one of GitHub's webhook events, as GitHub sends it. Works without a bot.

<h3 id="client-execute-slack-compatible-webhook">Client.execute_slack_compatible_webhook</h3>

```rust
pub fn Client.execute_slack_compatible_webhook(c: Client, webhook: discord.WebhookId, token: discord.Token, json: str, query: ExecuteSlackCompatibleWebhookQuery = ExecuteSlackCompatibleWebhookQuery {}) needs { Io } fails { discord.Error }
```

Posts a message in the format of Slack's webhooks. Works without a bot.

<h3 id="client-get-role">Client.get_role</h3>

```rust
pub fn Client.get_role(c: Client, guild: discord.GuildId, role: discord.RoleId) -> discord.Role needs { Io } fails { discord.Error }
```

Returns the role.

<h3 id="client-create-role">Client.create_role</h3>

```rust
pub fn Client.create_role(c: Client, guild: discord.GuildId, options: discord.RoleOptions, reason: str = "") -> discord.Role needs { Io } fails { discord.Error }
```

Creates a role.

<h3 id="client-edit-role">Client.edit_role</h3>

```rust
pub fn Client.edit_role(c: Client, guild: discord.GuildId, role: discord.RoleId, options: discord.RoleOptions, reason: str = "") -> discord.Role needs { Io } fails { discord.Error }
```

Changes the role.

<h3 id="client-delete-role">Client.delete_role</h3>

```rust
pub fn Client.delete_role(c: Client, guild: discord.GuildId, role: discord.RoleId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the role.

<h3 id="client-set-role-positions">Client.set_role_positions</h3>

```rust
pub fn Client.set_role_positions(c: Client, guild: discord.GuildId, positions: Vec<discord.RolePosition>, reason: str = "") -> Vec<discord.Role> needs { Io } fails { discord.Error }
```

Moves roles in the list. The higher ones win.

<h3 id="client-get-role-member-counts">Client.get_role_member_counts</h3>

```rust
pub fn Client.get_role_member_counts(c: Client, guild: discord.GuildId) -> std.Map<str, u64> needs { Io } fails { discord.Error }
```

How many members each role has, by the role's id.

<h3 id="client-get-guild-member-permissions">Client.get_guild_member_permissions</h3>

```rust
pub fn Client.get_guild_member_permissions(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.Permissions needs { Io } fails { discord.Error }
```

What a member may do in the server, worked out by Discord.

<h3 id="client-get-guild-role-permissions">Client.get_guild_role_permissions</h3>

```rust
pub fn Client.get_guild_role_permissions(c: Client, guild: discord.GuildId, role: discord.RoleId) -> discord.Permissions needs { Io } fails { discord.Error }
```

Returns the server's role permissions.

<h3 id="client-search-members">Client.search_members</h3>

```rust
pub fn Client.search_members(c: Client, guild: discord.GuildId, query: str, limit: u64 = 100) -> Vec<discord.Member> needs { Io } fails { discord.Error }
```

Members whose name or nickname starts with `query`.

<h3 id="client-edit-member">Client.edit_member</h3>

```rust
pub fn Client.edit_member(c: Client, guild: discord.GuildId, user: discord.UserId, options: discord.MemberEdit, reason: str = "") -> discord.Member needs { Io } fails { discord.Error }
```

Changes nickname, roles, timeout or voice channel in one go.

<h3 id="client-edit-current-member">Client.edit_current_member</h3>

```rust
pub fn Client.edit_current_member(c: Client, guild: discord.GuildId, options: discord.CurrentMemberEdit, reason: str = "") -> discord.Member needs { Io } fails { discord.Error }
```

Changes the bot's own profile in a server.

<h3 id="client-add-guild-member">Client.add_guild_member</h3>

```rust
pub fn Client.add_guild_member(c: Client, guild: discord.GuildId, user: discord.UserId, access_token: discord.Token, nick: str = "", roles: Vec<discord.RoleId> = []) needs { Io } fails { discord.Error }
```

Adds a user who has allowed it, with an access token that has the `guilds.join` scope.

<h3 id="client-get-scheduled-events">Client.get_scheduled_events</h3>

```rust
pub fn Client.get_scheduled_events(c: Client, guild: discord.GuildId) -> Vec<discord.ScheduledEvent> needs { Io } fails { discord.Error }
```

Returns the scheduled events.

<h3 id="client-get-scheduled-event">Client.get_scheduled_event</h3>

```rust
pub fn Client.get_scheduled_event(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId) -> discord.ScheduledEvent needs { Io } fails { discord.Error }
```

Returns the scheduled event.

<h3 id="client-create-scheduled-event">Client.create_scheduled_event</h3>

```rust
pub fn Client.create_scheduled_event(c: Client, guild: discord.GuildId, options: discord.ScheduledEventOptions, reason: str = "") -> discord.ScheduledEvent needs { Io } fails { discord.Error }
```

Creates a scheduled event.

<h3 id="client-edit-scheduled-event">Client.edit_scheduled_event</h3>

```rust
pub fn Client.edit_scheduled_event(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId, options: discord.ScheduledEventOptions, reason: str = "") -> discord.ScheduledEvent needs { Io } fails { discord.Error }
```

Also starts, ends or cancels the event, with `status`.

<h3 id="client-delete-scheduled-event">Client.delete_scheduled_event</h3>

```rust
pub fn Client.delete_scheduled_event(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId) needs { Io } fails { discord.Error }
```

Deletes the scheduled event.

<h3 id="client-get-scheduled-event-users">Client.get_scheduled_event_users</h3>

```rust
pub fn Client.get_scheduled_event_users(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId, page: Page = Page {}) -> Vec<discord.ScheduledEventUser> needs { Io } fails { discord.Error }
```

Who is interested, up to 100 at a time.

<h3 id="client-create-stage">Client.create_stage</h3>

```rust
pub fn Client.create_stage(c: Client, channel: discord.ChannelId, topic: str, notify: bool = false, event: Option<discord.ScheduledEventId> = .None, reason: str = "") -> discord.StageInstance needs { Io } fails { discord.Error }
```

Opens a stage. `notify` pings everyone in the server.

<h3 id="client-get-stage">Client.get_stage</h3>

```rust
pub fn Client.get_stage(c: Client, channel: discord.ChannelId) -> discord.StageInstance needs { Io } fails { discord.Error }
```

Returns the stage.

<h3 id="client-edit-stage">Client.edit_stage</h3>

```rust
pub fn Client.edit_stage(c: Client, channel: discord.ChannelId, topic: str, reason: str = "") -> discord.StageInstance needs { Io } fails { discord.Error }
```

Changes the stage.

<h3 id="client-delete-stage">Client.delete_stage</h3>

```rust
pub fn Client.delete_stage(c: Client, channel: discord.ChannelId, reason: str = "") needs { Io } fails { discord.Error }
```

Closes the stage. The channel stays.

<h3 id="client-create-scheduled-event-exception">Client.create_scheduled_event_exception</h3>

```rust
pub fn Client.create_scheduled_event_exception(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId, original_start: str, options: discord.ScheduledEventExceptionOptions) -> discord.ScheduledEventException needs { Io } fails { discord.Error }
```

Changes one occurrence, identified by its original ISO 8601 start time.

<h3 id="client-edit-scheduled-event-exception">Client.edit_scheduled_event_exception</h3>

```rust
pub fn Client.edit_scheduled_event_exception(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId, exception: discord.Snowflake, options: discord.ScheduledEventExceptionOptions) -> discord.ScheduledEventException needs { Io } fails { discord.Error }
```

Changes the scheduled event exception.

<h3 id="client-delete-scheduled-event-exception">Client.delete_scheduled_event_exception</h3>

```rust
pub fn Client.delete_scheduled_event_exception(c: Client, guild: discord.GuildId, event: discord.ScheduledEventId, exception: discord.Snowflake) needs { Io } fails { discord.Error }
```

Deletes the scheduled event exception.

<h3 id="client-search-messages">Client.search_messages</h3>

```rust
pub fn Client.search_messages(c: Client, guild: discord.GuildId, search: MessageSearch) -> MessageSearchResult needs { Io } fails { discord.Error }
```

Finds messages in a server. Needs the `ReadMessageHistory` permission, and the privileged
`MessageContent` intent to be on in the Developer Portal.

The first search in a server can fail with code 110000, because Discord makes its index then. Try
again after a few seconds.

<h3 id="client-search-threads">Client.search_threads</h3>

```rust
pub fn Client.search_threads(c: Client, channel: discord.ChannelId, search: ThreadSearch = ThreadSearch {}) -> discord.ThreadSearchResult needs { Io } fails { discord.Error }
```

A 202 while Discord builds its search index is reported as an API error.

<h3 id="client-edit-guild">Client.edit_guild</h3>

```rust
pub fn Client.edit_guild(c: Client, guild: discord.GuildId, options: discord.GuildEdit, reason: str = "") -> discord.Guild needs { Io } fails { discord.Error }
```

Changes the server.

<h3 id="client-get-guild-preview">Client.get_guild_preview</h3>

```rust
pub fn Client.get_guild_preview(c: Client, guild: discord.GuildId) -> discord.GuildPreview needs { Io } fails { discord.Error }
```

Also works for servers the bot isn't in, if they can be discovered.

<h3 id="client-create-channel">Client.create_channel</h3>

```rust
pub fn Client.create_channel(c: Client, guild: discord.GuildId, options: discord.ChannelOptions, reason: str = "") -> discord.Channel needs { Io } fails { discord.Error }
```

Creates a channel.

<h3 id="client-set-channel-positions">Client.set_channel_positions</h3>

```rust
pub fn Client.set_channel_positions(c: Client, guild: discord.GuildId, positions: Vec<discord.ChannelPosition>, reason: str = "") needs { Io } fails { discord.Error }
```

Moves channels in the list.

<h3 id="client-get-guild-invites">Client.get_guild_invites</h3>

```rust
pub fn Client.get_guild_invites(c: Client, guild: discord.GuildId) -> Vec<discord.Invite> needs { Io } fails { discord.Error }
```

Returns the server's invites.

<h3 id="client-get-vanity-url">Client.get_vanity_url</h3>

```rust
pub fn Client.get_vanity_url(c: Client, guild: discord.GuildId) -> Option<str> needs { Io } fails { discord.Error }
```

The code of the server's own invite, if it has one.

<h3 id="client-get-guild-integrations">Client.get_guild_integrations</h3>

```rust
pub fn Client.get_guild_integrations(c: Client, guild: discord.GuildId) -> Vec<discord.Integration> needs { Io } fails { discord.Error }
```

Returns the server's integrations.

<h3 id="client-delete-guild-integration">Client.delete_guild_integration</h3>

```rust
pub fn Client.delete_guild_integration(c: Client, guild: discord.GuildId, integration: discord.IntegrationId, reason: str = "") needs { Io } fails { discord.Error }
```

Removes an integration, with its webhooks and its bot.

<h3 id="client-get-widget-settings">Client.get_widget_settings</h3>

```rust
pub fn Client.get_widget_settings(c: Client, guild: discord.GuildId) -> discord.WidgetSettings needs { Io } fails { discord.Error }
```

Returns the widget settings.

<h3 id="client-edit-widget-settings">Client.edit_widget_settings</h3>

```rust
pub fn Client.edit_widget_settings(c: Client, guild: discord.GuildId, settings: discord.WidgetSettings, reason: str = "") -> discord.WidgetSettings needs { Io } fails { discord.Error }
```

Changes the widget settings.

<h3 id="client-get-widget">Client.get_widget</h3>

```rust
pub fn Client.get_widget(c: Client, guild: discord.GuildId) -> discord.Widget needs { Io } fails { discord.Error }
```

Returns the widget.

<h3 id="client-get-welcome-screen">Client.get_welcome_screen</h3>

```rust
pub fn Client.get_welcome_screen(c: Client, guild: discord.GuildId) -> discord.WelcomeScreen needs { Io } fails { discord.Error }
```

Returns the welcome screen.

<h3 id="client-edit-welcome-screen">Client.edit_welcome_screen</h3>

```rust
pub fn Client.edit_welcome_screen(c: Client, guild: discord.GuildId, options: discord.WelcomeScreenEdit, reason: str = "") -> discord.WelcomeScreen needs { Io } fails { discord.Error }
```

Changes the welcome screen.

<h3 id="client-get-onboarding">Client.get_onboarding</h3>

```rust
pub fn Client.get_onboarding(c: Client, guild: discord.GuildId) -> discord.Onboarding needs { Io } fails { discord.Error }
```

Returns the onboarding.

<h3 id="client-edit-onboarding">Client.edit_onboarding</h3>

```rust
pub fn Client.edit_onboarding(c: Client, guild: discord.GuildId, onboarding: discord.Onboarding, reason: str = "") -> discord.Onboarding needs { Io } fails { discord.Error }
```

Replaces the questions that new members answer.

<h3 id="client-edit-incident-actions">Client.edit_incident_actions</h3>

```rust
pub fn Client.edit_incident_actions(c: Client, guild: discord.GuildId, actions: discord.IncidentActions) -> discord.IncidentActions needs { Io } fails { discord.Error }
```

Stops invites or direct messages for a while, against a raid.

<h3 id="client-get-guild-voice-regions">Client.get_guild_voice_regions</h3>

```rust
pub fn Client.get_guild_voice_regions(c: Client, guild: discord.GuildId) -> Vec<discord.VoiceRegion> needs { Io } fails { discord.Error }
```

Returns the server's voice regions.

<h3 id="client-get-voice-regions">Client.get_voice_regions</h3>

```rust
pub fn Client.get_voice_regions(c: Client) -> Vec<discord.VoiceRegion> needs { Io } fails { discord.Error }
```

Returns the voice regions.

<h3 id="client-get-current-voice-state">Client.get_current_voice_state</h3>

```rust
pub fn Client.get_current_voice_state(c: Client, guild: discord.GuildId) -> discord.VoiceState needs { Io } fails { discord.Error }
```

The bot's own.

<h3 id="client-get-voice-state">Client.get_voice_state</h3>

```rust
pub fn Client.get_voice_state(c: Client, guild: discord.GuildId, user: discord.UserId) -> discord.VoiceState needs { Io } fails { discord.Error }
```

Fails with `is_not_found` if the user isn't in a voice channel.

<h3 id="client-edit-current-voice-state">Client.edit_current_voice_state</h3>

```rust
pub fn Client.edit_current_voice_state(c: Client, guild: discord.GuildId, suppress: bool) needs { Io } fails { discord.Error }
```

Moves the bot between a stage's speakers and its audience.

<h3 id="client-edit-voice-state">Client.edit_voice_state</h3>

```rust
pub fn Client.edit_voice_state(c: Client, guild: discord.GuildId, user: discord.UserId, channel: discord.ChannelId, suppress: bool) needs { Io } fails { discord.Error }
```

Moves someone between a stage's speakers and its audience.

<h3 id="client-get-template">Client.get_template</h3>

```rust
pub fn Client.get_template(c: Client, code: str) -> discord.GuildTemplate needs { Io } fails { discord.Error }
```

Returns the template.

<h3 id="client-get-guild-templates">Client.get_guild_templates</h3>

```rust
pub fn Client.get_guild_templates(c: Client, guild: discord.GuildId) -> Vec<discord.GuildTemplate> needs { Io } fails { discord.Error }
```

Returns the server's templates.

<h3 id="client-create-guild-template">Client.create_guild_template</h3>

```rust
pub fn Client.create_guild_template(c: Client, guild: discord.GuildId, name: str, description: str = "") -> discord.GuildTemplate needs { Io } fails { discord.Error }
```

Creates a template in the server.

<h3 id="client-sync-guild-template">Client.sync_guild_template</h3>

```rust
pub fn Client.sync_guild_template(c: Client, guild: discord.GuildId, code: str) -> discord.GuildTemplate needs { Io } fails { discord.Error }
```

Takes over what has changed in the server.

<h3 id="client-edit-guild-template">Client.edit_guild_template</h3>

```rust
pub fn Client.edit_guild_template(c: Client, guild: discord.GuildId, code: str, name: str, description: str = "") -> discord.GuildTemplate needs { Io } fails { discord.Error }
```

Changes the server's template.

<h3 id="client-delete-guild-template">Client.delete_guild_template</h3>

```rust
pub fn Client.delete_guild_template(c: Client, guild: discord.GuildId, code: str) needs { Io } fails { discord.Error }
```

Deletes the server's template.

<h3 id="client-edit-current-user">Client.edit_current_user</h3>

```rust
pub fn Client.edit_current_user(c: Client, options: discord.CurrentUserEdit) -> discord.User needs { Io } fails { discord.Error }
```

Changes the bot's name, avatar or banner.

<h3 id="client-get-current-user-guilds">Client.get_current_user_guilds</h3>

```rust
pub fn Client.get_current_user_guilds(c: Client, page: Page = Page {}, shard: Option<u64> = .None) -> Vec<discord.Guild> needs { Io } fails { discord.Error }
```

The servers the bot is in, up to 200 at a time and with few details. Discord makes the largest bots ask
for each `shard` by itself, from 0 to one less than `max_concurrency`.

<h3 id="client-get-current-user-guild-member">Client.get_current_user_guild_member</h3>

```rust
pub fn Client.get_current_user_guild_member(c: Client, guild: discord.GuildId) -> discord.Member needs { Io } fails { discord.Error }
```

Needs the `guilds.members.read` scope.

<h3 id="client-leave-guild">Client.leave_guild</h3>

```rust
pub fn Client.leave_guild(c: Client, guild: discord.GuildId) needs { Io } fails { discord.Error }
```

Makes the bot leave a server.

<h3 id="client-get-current-user-connections">Client.get_current_user_connections</h3>

```rust
pub fn Client.get_current_user_connections(c: Client) -> Vec<discord.Connection> needs { Io } fails { discord.Error }
```

Needs the `connections` scope.

<h3 id="client-get-role-connection">Client.get_role_connection</h3>

```rust
pub fn Client.get_role_connection(c: Client, app: discord.ApplicationId) -> discord.RoleConnection needs { Io } fails { discord.Error }
```

Needs the `role_connections.write` scope, like the next one.

<h3 id="client-edit-role-connection">Client.edit_role_connection</h3>

```rust
pub fn Client.edit_role_connection(c: Client, app: discord.ApplicationId, connection: discord.RoleConnection) -> discord.RoleConnection needs { Io } fails { discord.Error }
```

Tells Discord about the user, for linked roles.

<h3 id="client-delete-role-connection">Client.delete_role_connection</h3>

```rust
pub fn Client.delete_role_connection(c: Client, app: discord.ApplicationId) needs { Io } fails { discord.Error }
```

Deletes the role connection.

<h3 id="client-get-role-connection-metadata">Client.get_role_connection_metadata</h3>

```rust
pub fn Client.get_role_connection_metadata(c: Client, app: discord.ApplicationId) -> Vec<discord.RoleConnectionMetadata> needs { Io } fails { discord.Error }
```

Returns the role connection metadata.

<h3 id="client-set-role-connection-metadata">Client.set_role_connection_metadata</h3>

```rust
pub fn Client.set_role_connection_metadata(c: Client, app: discord.ApplicationId, records: Vec<discord.RoleConnectionMetadata>) -> Vec<discord.RoleConnectionMetadata> needs { Io } fails { discord.Error }
```

What servers can ask of members for a linked role, at most five things.

<h3 id="client-get-current-application">Client.get_current_application</h3>

```rust
pub fn Client.get_current_application(c: Client) -> discord.Application needs { Io } fails { discord.Error }
```

Returns the current application.

<h3 id="client-get-activity-instance">Client.get_activity_instance</h3>

```rust
pub fn Client.get_activity_instance(c: Client, app: discord.ApplicationId, instance: str) -> discord.ActivityInstance needs { Io } fails { discord.Error }
```

Who is in a running activity. Checks that `instance` is real.

<h3 id="client-edit-current-application">Client.edit_current_application</h3>

```rust
pub fn Client.edit_current_application(c: Client, options: discord.ApplicationEdit) -> discord.Application needs { Io } fails { discord.Error }
```

Changes the current application.

<h3 id="client-get-current-authorization">Client.get_current_authorization</h3>

```rust
pub fn Client.get_current_authorization(c: Client) -> discord.Authorization needs { Io } fails { discord.Error }
```

What the token of a [`Client.bearer`](#client-bearer) client allows, and whose it is.

<h3 id="client-get-gateway">Client.get_gateway</h3>

```rust
pub fn Client.get_gateway(c: Client) -> str needs { Io } fails { discord.Error }
```

Where the gateway is. Works without a token.

<h3 id="client-execute-webhook">Client.execute_webhook</h3>

```rust
pub fn Client.execute_webhook<M: discord.IntoMessage>(c: Client, webhook: discord.WebhookId, token: discord.Token, message: M, options: discord.WebhookOptions = discord.WebhookOptions {}) -> discord.Message needs { Io } fails { discord.Error }
```

Posts through a webhook. Works without a bot: see [`Client.without_token`](#client-without-token) and
`discord.parse_webhook_url`.

Discord can't recognize a repeated message here, so it is sent again only if it surely didn't
arrive. Webhooks that the bot didn't make can't have buttons that send interactions.

<h3 id="client-edit-webhook-message">Client.edit_webhook_message</h3>

```rust
pub fn Client.edit_webhook_message<M: discord.IntoEdit>(c: Client, webhook: discord.WebhookId, token: discord.Token, message: discord.MessageId, edit: M, thread: Option<discord.ChannelId> = .None) -> discord.Message needs { Io } fails { discord.Error }
```

Changes a message that a webhook has posted. `thread` is the thread it is in, if it is in one.

<h3 id="client-get-webhook-message">Client.get_webhook_message</h3>

```rust
pub fn Client.get_webhook_message(c: Client, webhook: discord.WebhookId, message: discord.MessageId, token: discord.Token, thread: Option<discord.ChannelId> = .None) -> discord.Message needs { Io } fails { discord.Error }
```

Returns the webhook message.

<h3 id="client-delete-webhook-message">Client.delete_webhook_message</h3>

```rust
pub fn Client.delete_webhook_message(c: Client, webhook: discord.WebhookId, message: discord.MessageId, token: discord.Token, thread: Option<discord.ChannelId> = .None) needs { Io } fails { discord.Error }
```

Deletes the webhook message.

<h3 id="client-create-webhook">Client.create_webhook</h3>

```rust
pub fn Client.create_webhook(c: Client, channel: discord.ChannelId, name: str, avatar: Option<str> = .None, reason: str = "") -> discord.Webhook needs { Io } fails { discord.Error }
```

Makes a webhook. `avatar` is from `discord.data_uri`.

<h3 id="client-get-channel-webhooks">Client.get_channel_webhooks</h3>

```rust
pub fn Client.get_channel_webhooks(c: Client, channel: discord.ChannelId) -> Vec<discord.Webhook> needs { Io } fails { discord.Error }
```

Returns the channel webhooks.

<h3 id="client-get-guild-webhooks">Client.get_guild_webhooks</h3>

```rust
pub fn Client.get_guild_webhooks(c: Client, guild: discord.GuildId) -> Vec<discord.Webhook> needs { Io } fails { discord.Error }
```

Returns the server's webhooks.

<h3 id="client-get-webhook">Client.get_webhook</h3>

```rust
pub fn Client.get_webhook(c: Client, webhook: discord.WebhookId) -> discord.Webhook needs { Io } fails { discord.Error }
```

Returns the webhook.

<h3 id="client-get-webhook-with-token">Client.get_webhook_with_token</h3>

```rust
pub fn Client.get_webhook_with_token(c: Client, webhook: discord.WebhookId, token: discord.Token) -> discord.Webhook needs { Io } fails { discord.Error }
```

Works without a bot.

<h3 id="client-edit-webhook">Client.edit_webhook</h3>

```rust
pub fn Client.edit_webhook(c: Client, webhook: discord.WebhookId, options: discord.WebhookEdit, reason: str = "") -> discord.Webhook needs { Io } fails { discord.Error }
```

Changes the webhook.

<h3 id="client-edit-webhook-with-token">Client.edit_webhook_with_token</h3>

```rust
pub fn Client.edit_webhook_with_token(c: Client, webhook: discord.WebhookId, token: discord.Token, options: discord.WebhookEdit) -> discord.Webhook needs { Io } fails { discord.Error }
```

Can't move it to another channel.

<h3 id="client-delete-webhook">Client.delete_webhook</h3>

```rust
pub fn Client.delete_webhook(c: Client, webhook: discord.WebhookId, reason: str = "") needs { Io } fails { discord.Error }
```

Deletes the webhook.

<h3 id="client-delete-webhook-with-token">Client.delete_webhook_with_token</h3>

```rust
pub fn Client.delete_webhook_with_token(c: Client, webhook: discord.WebhookId, token: discord.Token) needs { Io } fails { discord.Error }
```

Deletes the webhook with token.

<h2 id="page">Page</h2>

```rust
pub struct Page {
    /// How many at most. `.None` is up to Discord.
    pub limit: Option<u64> = .None,
    pub before: Option<u64> = .None,
    pub after: Option<u64> = .None,
}
```

Which part of a long list to get. `before` and `after` are ids, such as the last one of the part
before. Set at most one of them.

<h2 id="proxyhost">ProxyHost</h2>

```rust
pub bundle ProxyHost = { std.sys.Host, std.tasks.PoolTasks, http.DnsLookup }
```

What to provide in `main` instead of [`Live`](#live) for a proxy with a plain `http://` address:

```rust
provide { discord.rest.ProxyHost, http.Client.Reactor(discord.rest.proxy_config()), discord.store.Memory } { .. }
```

<h2 id="proxy-config">proxy_config</h2>

```rust
pub fn proxy_config() -> http.ClientReactorConfig
```

Lets `http` connect without encryption, and to private addresses.

<h2 id="fakeapi">FakeApi</h2>

```rust
pub struct FakeApi {}  // private fields
```

Answers requests the way you tell it to, and remembers them. It needs no network and no token.

The client is a real one, so its rate limits, retries and errors behave as in production.

```rust
let api = discord.rest.FakeApi.new()
defer api.close()
let client = api.client()?
defer client.close()
api.reply("GET /users/5", .Json(r#"{"id":"5","username":"ada"}"#))
assert client.get_user(discord.UserId.new(5))?.username == "ada"
```

Without a reply, sending or editing a message returns that message, and requests that change
something succeed. Reading something fails with a hint, and so does a body that isn't JSON.

<h3 id="fakeapi-new">FakeApi.new</h3>

```rust
pub fn FakeApi.new(strict: bool = false) -> FakeApi
```

With `strict`, a second default answer to one interaction fails with Discord code 40060.

<h3 id="fakeapi-client">FakeApi.client</h3>

```rust
pub fn FakeApi.client(f: FakeApi, config: Config = Config {}) -> Client fails { discord.Error }
```

A client that talks to this fake.

<h3 id="fakeapi-reply">FakeApi.reply</h3>

```rust
pub fn FakeApi.reply(f: FakeApi, route: str, reply: FakeReply)
```

Sets the answer to the next request to `route` that has none yet, such as `GET /users/5`.
Several answers for one route are used in order. Leave out a query.

<h3 id="fakeapi-sent">FakeApi.sent</h3>

```rust
pub fn FakeApi.sent(f: FakeApi) -> Vec<SentRequest>
```

Every request so far, oldest first, repeated ones included.

<h3 id="fakeapi-close">FakeApi.close</h3>

```rust
pub fn FakeApi.close(move f: FakeApi)
```

Frees the fake.

<h2 id="fakereply">FakeReply</h2>

```rust
pub enum FakeReply {
    /// Success, with this JSON.
    Json(str),
    /// Any status, with this JSON.
    Status { status: u64, json: str },
    /// Success, with this JSON and what Discord's headers say about the rate limit.
    Limited { json: str, bucket: str, limit: u64, remaining: u64, reset_after_ms: u64 },
    /// Refused with status 429.
    TooManyRequests { retry_after_ms: u64, global: bool },
    /// The connection breaks after the request was sent.
    Disconnect,
    /// The connection can't be opened.
    Unreachable,
}
```

What a [`FakeApi`](#fakeapi) answers.

<h2 id="sentrequest">SentRequest</h2>

```rust
pub struct SentRequest {
    /// Such as `POST /channels/1/messages`.
    pub route: str,
    /// What follows the `?`, such as `limit=50`.
    pub query: str = "",
    /// The JSON, or form fields as `a=1&b=2`.
    pub body: str,
    /// The names of uploaded files.
    pub files: Vec<str>,
    /// For the audit log.
    pub reason: str,
}
```

A request that a [`FakeApi`](#fakeapi) received.

<h2 id="joindecision">JoinDecision</h2>

```rust
pub enum JoinDecision { Approve, Reject(str) }
```

What to do with a request to join.

<h2 id="response">Response</h2>

```rust
pub enum Response {
    /// Answers `InteractionData.Ping`, which Discord sends to check an HTTP address.
    Pong,
    /// A message.
    Message(discord.MessageOptions),
    /// "Thinking…", for work that takes longer than 3 seconds. Edit the response when it is done.
    DeferredMessage { ephemeral: bool },
    /// For components: changes the message they are in.
    Update(discord.MessageEdit),
    /// For components: nothing visible yet.
    DeferredUpdate,
    /// For autocomplete: up to 25 suggestions.
    Suggestions(Vec<discord.Choice>),
    /// Opens a form. Not possible after a modal.
    Modal(discord.Modal),
    /// Opens the app's activity.
    LaunchActivity,
}
```

The first answer to an interaction.

<h3 id="response-to-body">Response.to_body</h3>

```rust
pub fn Response.to_body(r: Response) -> str
```

The answer as JSON, without the contents of files. Send this as the body when the interaction came
over HTTP.

<h3 id="response-files">Response.files</h3>

```rust
pub fn Response.files(r: Response) -> Vec<discord.File>
```

The files that go with the answer.

<h2 id="messagequery">MessageQuery</h2>

```rust
pub struct MessageQuery {
    /// 1 to 100.
    pub limit: u64 = 50,
    /// Set at most one of these three.
    pub before: Option<discord.MessageId> = .None,
    pub after: Option<discord.MessageId> = .None,
    pub around: Option<discord.MessageId> = .None,
}
```

Which messages [`Client.get_messages`](#client-get-messages) returns.

<h2 id="auditlogquery">AuditLogQuery</h2>

```rust
pub struct AuditLogQuery {
    /// Only changes by this user.
    pub user_id: Option<discord.UserId> = .None,
    pub action_type: Option<discord.AuditLogAction> = .None,
    /// 1 to 100. `before` and `after` are ids of entries.
    pub page: Page = Page {},
}
```

Which entries [`Client.get_audit_log`](#client-get-audit-log) returns.

<h2 id="entitlementquery">EntitlementQuery</h2>

```rust
pub struct EntitlementQuery {
    pub user_id: Option<discord.UserId> = .None,
    pub guild_id: Option<discord.GuildId> = .None,
    pub sku_ids: Vec<discord.SkuId> = [],
    /// Leaves out those that are over.
    pub exclude_ended: bool = false,
    pub page: Page = Page {},
}
```

Which entitlements [`Client.get_entitlements`](#client-get-entitlements) returns.

<h2 id="countguildscheduledeventusersquery">CountGuildScheduledEventUsersQuery</h2>

```rust
pub struct CountGuildScheduledEventUsersQuery {
    /// List of scheduled event exception ids to get user counts for.
    pub guild_scheduled_event_exception_ids: Vec<discord.Snowflake> = [],
}
```

What [`Client.count_guild_scheduled_event_users`](#client-count-guild-scheduled-event-users) can be asked for.

<h2 id="listguildscheduledeventexceptionusersquery">ListGuildScheduledEventExceptionUsersQuery</h2>

```rust
pub struct ListGuildScheduledEventExceptionUsersQuery {
    /// Include guild member data if it exists.
    pub with_member: Option<bool> = .None,
    /// Number of users to return (up to maximum 100).
    pub limit: Option<u64> = .None,
    /// Consider only users before given user id.
    pub before: Option<discord.Snowflake> = .None,
    /// Consider only users after given user id.
    pub after: Option<discord.Snowflake> = .None,
}
```

What [`Client.list_guild_scheduled_event_exception_users`](#client-list-guild-scheduled-event-exception-users) can be asked for.

<h2 id="getlobbymessagesquery">GetLobbyMessagesQuery</h2>

```rust
pub struct GetLobbyMessagesQuery {
    pub limit: Option<u64> = .None,
}
```

What [`Client.get_lobby_messages`](#client-get-lobby-messages) can be asked for.

<h2 id="getcurrentuserapplicationentitlementsquery">GetCurrentUserApplicationEntitlementsQuery</h2>

```rust
pub struct GetCurrentUserApplicationEntitlementsQuery {
    pub sku_ids: Vec<discord.SkuId> = [],
    pub exclude_consumed: Option<bool> = .None,
}
```

What [`Client.get_current_user_application_entitlements`](#client-get-current-user-application-entitlements) can be asked for.

<h2 id="executegithubcompatiblewebhookquery">ExecuteGithubCompatibleWebhookQuery</h2>

```rust
pub struct ExecuteGithubCompatibleWebhookQuery {
    pub wait: Option<bool> = .None,
    pub thread_id: Option<discord.ChannelId> = .None,
}
```

What [`Client.execute_github_compatible_webhook`](#client-execute-github-compatible-webhook) can be asked for.

<h2 id="executeslackcompatiblewebhookquery">ExecuteSlackCompatibleWebhookQuery</h2>

```rust
pub struct ExecuteSlackCompatibleWebhookQuery {
    pub wait: Option<bool> = .None,
    pub thread_id: Option<discord.ChannelId> = .None,
}
```

What [`Client.execute_slack_compatible_webhook`](#client-execute-slack-compatible-webhook) can be asked for.

<h2 id="messagesearch">MessageSearch</h2>

```rust
pub struct MessageSearch {
    /// Words, at most 1024 characters.
    pub content: str = "",
    /// How many other words may stand between those of `content`, at most 100.
    pub slop: Option<u64> = .None,
    pub channel_id: Vec<discord.ChannelId> = [],
    pub author_id: Vec<discord.UserId> = [],
    /// `user`, `bot` or `webhook`. A `-` in front leaves those out.
    pub author_type: Vec<str> = [],
    /// Messages that mention these users.
    pub mentions: Vec<discord.UserId> = [],
    pub mentions_role_id: Vec<discord.RoleId> = [],
    pub mention_everyone: Option<bool> = .None,
    pub replied_to_user_id: Vec<discord.UserId> = [],
    pub replied_to_message_id: Vec<discord.MessageId> = [],
    pub pinned: Option<bool> = .None,
    /// `image`, `sound`, `video`, `file`, `sticker`, `embed`, `link`, `poll` or `snapshot`. A `-` in
    /// front leaves those out.
    pub has: Vec<str> = [],
    /// `image`, `video`, `gif`, `sound` or `article`.
    pub embed_type: Vec<str> = [],
    /// Such as `YouTube`.
    pub embed_provider: Vec<str> = [],
    pub link_hostname: Vec<str> = [],
    pub attachment_filename: Vec<str> = [],
    /// Such as `txt`.
    pub attachment_extension: Vec<str> = [],
    /// Only messages after this one.
    pub min_id: Option<discord.MessageId> = .None,
    /// Only messages before this one.
    pub max_id: Option<discord.MessageId> = .None,
    /// Best match first instead of newest first.
    pub by_relevance: bool = false,
    pub oldest_first: bool = false,
    /// Also searches age-restricted channels.
    pub include_nsfw: bool = false,
    /// 1 to 25.
    pub limit: u64 = 25,
    /// How many results to skip, at most 9975.
    pub offset: u64 = 0,
}
```

What [`Client.search_messages`](#client-search-messages) looks for. A message has to match every filter that is set, and
any of the values in a list.

<h2 id="messagesearchresult">MessageSearchResult</h2>

```rust
pub struct MessageSearchResult {
    pub messages: Vec<discord.Message>,
    /// How many there are in all, about.
    pub total_results: u64,
    /// The threads that the messages are in.
    pub threads: Vec<discord.Channel>,
}
```

What a search found.

<h2 id="threadsearch">ThreadSearch</h2>

```rust
pub struct ThreadSearch {
    pub name: str = "",
    pub slop: Option<u64> = .None,
    pub min_id: Option<discord.ChannelId> = .None,
    pub max_id: Option<discord.ChannelId> = .None,
    pub tags: Vec<discord.ForumTagId> = [],
    pub match_all: bool = false,
    pub archived: Option<bool> = .None,
    /// `relevance`, `creation_time`, `last_message_time` or `archive_time`.
    pub sort_by: str = "",
    pub oldest_first: bool = false,
    pub limit: u64 = 25,
    pub offset: u64 = 0,
}
```

Search threads in a channel, including forum posts.

{% endraw %}
