---
title: Moving from older versions
seo_title: Upgrade discord.blood to a newer version
description: "What changed between versions of discord.blood, and what to write instead."
parent: When you need more
nav_order: 12
redirect_from: /migrating.html
---

# Moving from older versions

## From 0.7.0 to 0.7.1

Install Blood 0.0.30 as in [Set up](setup.html), and write `toolchain: "0.0.30"` and the `tag` `v0.7.1` in `package.blood`. Then run `BLOOD_TOOLCHAIN=local blood pkg update`.

On Macs and on Linux with arm64, Blood now needs Clang 18 or newer, or 17 or newer from Apple.

Programs with `discord.rpc` need two more changes, because it works on Windows now:

| Where | Write |
|---|---|
| `package.blood` | `allow_ffi: true` in the `Dep` of `discord.rpc`. It is needed on every system, and there is no C code |
| `main` and tests | `provide { std.sys.Host, discord.rpc.Live }` in place of `provide { std.sys.Host }` |

## From 0.6.1 to 0.7.0

**Every bot needs these changes,** because since Blood 0.0.27 the app chooses who does TLS. Install Blood 0.0.28 as in [Set up](setup.html).

**1. In `package.blood`,** write `v0.7.0` as the `tag`, add `toolchain: "0.0.28"` below `entry`, and two packages to `deps`:

```rust
Dep { name: "tls", source: .Blood, caps: [.Fs] }
Dep { name: "tls.awslc", source: .Blood, allow_ffi: true, caps: [.Fs, .Random] }
```

Remove the grant for `["discord", "http", "tls"]`, and add `source: .Blood` to the other grants. [Set up](setup.html#2-make-a-project) shows the whole file. Then run `blood pkg lock`.

**2. Next to `discord.Live`, `discord.Host` or `discord.rest.Live`,** provide TLS:

| Where | Write |
|---|---|
| `main` | `provide { discord.Live, tls.awslc.Sys, tls.awslc.Live }` |
| tests | `provide { discord.Live, tls.Disabled }` |

[Security and limits](security-and-limits.html#tls) says what `tls.awslc` is, and what to use where it doesn't build.

**3. If you have buttons with `discord.kit.Components`,** say who may click each. The compiler shows you the places:

| 0.6.1 | 0.7.0 |
|---|---|
| `Ban { who: discord.UserId }` in the enum | `@discord.kit.Components(permission: .BanMembers)` above it, or `@discord.kit.Components(everyone)` |
| `Click(Click)` in `Bot` | `Click(discord.kit.Clicked<Click>)` |
| `.Click(c) => c.run(ctx)?` | `.Click(c) => c.check(ctx)?.run(ctx)?` |
| `.Click(.Ban { who }) => ban(ctx, who)?` | `.Click(c) => match c.check(ctx)? { .Ban { who } => ban(ctx, who)?, .. }` |
| `discord.kit.check_permission(ctx, .BanMembers)?` in the function for the click | nothing, because `check` has done it |

The ids are the same as before, so buttons in old messages still work.

**4. If a test takes more than three seconds** before the first answer, on the test's clock, it now gets `.TooLate`, as on Discord. Call `ctx.defer_reply()?` first.

**5. If you use SQLite,** add `.Random` to the `caps` of `bsqlite`.

Three rare cases need more:

| 0.6.1 | 0.7.0 |
|---|---|
| a `match` over every `discord.Notice` | add `.VoiceBehind { .. }` |
| a `discord.store.Store` of your own | add `get_many`, which is `get` for each key, in the same order |
| a `discord.voice.Dave` of your own | add `hear` and `decrypt`, which [listening](voice.html#listen) needs. A bot that only plays can leave `hear` empty and return `.None` from `decrypt` |

## From 0.6.0 to 0.6.1

Nothing in the library changes for your code. Install Blood 0.0.26 as in [Set up](setup.html), write `v0.6.1` as the `tag` in `package.blood`, and run `blood pkg lock`.

If Blood now refuses something of your own, see its [release notes](https://github.com/anomalyco/blood/releases/tag/v0.0.26).

## From 0.5.1 to 0.6.0

Write `v0.6.0` as the `tag` in `package.blood`, also for the other packages of the library.

What the bot decides has moved out of the library: what the id of a button means, and who may click it. Most bots need three steps. The compiler shows you each place.

**1. Add [`discord.kit`](kit.html#set-up)** to `package.blood`, and run `blood pkg lock`.

**2. Rename the enums for buttons and forms:**

| 0.5.1 | 0.6.0 |
|---|---|
| `@derive(discord.Components)`, `@discord.Components(..)` | `@derive(discord.kit.Components)`, `@discord.kit.Components(..)` |
| `@derive(discord.Modals)`, `@discord.Modals(..)` | `@derive(discord.kit.Modals)`, `@discord.kit.Modals(..)` |
| `discord.custom_id(Click.Pick { picked: [] })` | `Click.Pick { picked: [] }.custom_id()` |
| `discord.InCustomId`, `discord.Picked`, `discord.FormInput`, `discord.InputOptions` | the same in `discord.kit` |

The ids are the same as before, so buttons in old messages still work.

**3. Check permissions in your function** for subcommands, buttons and forms. For a whole command nothing changes:

| 0.5.1 | 0.6.0 |
|---|---|
| `permission: .BanMembers` over a subcommand, button or form | `discord.kit.check_permission(ctx, .BanMembers)?` as the first line of its function |
| `permissions: "BanMembers \| KickMembers"` there | one such line for each permission |
| the same, for suggestions while someone types | the same line where you answer `Autocomplete` |
| `guild_only` over a subcommand, button or form | over the whole command, or `ctx.guild_id()?`, which fails in direct messages |
| `dm_only` over a subcommand, button or form | over the whole command, or refuse if `ctx.interaction()?.guild_id` is `.Some(_)` |
| `Blocked(discord.Blocked)` in your enum, `Outcome.Blocked` | [catch `discord.kit.Error.MissingPermission(_)`](kit.html#say-why) |

If you use the kit already, add `MissingPermission(_)` and `RoleNotGivable` to the `catch` that answers its errors, and `.Everyone` to a `match` over every `discord.kit.Per`. A pattern for `discord.kit.Cooldown` that names all of its fields needs `uses` or `..`.

### Less common

| 0.5.1 | 0.6.0 |
|---|---|
| `client.deleted_message(channel, id)` | `ctx.before()` when you get `MessageDelete`. To keep a message for longer, save it yourself |
| a type of your own with `discord.Events` | remove `rules` and `autocomplete_rules`. `commands`, `ids` and `completes` can go if they are empty |
| an enum of your own with `discord.InCustomId`, `discord.Picked` or `discord.FormInput`, as a field | put it into a struct, and write the `impl` for that. An enum as a field needs `discord.Choices` now |
| a `match` over every `discord.Notice` | add `.BrokerFailed { .. }` |
| a test that types a command where Discord doesn't show it, with `fake.run` | that is an error now. Call `fake.leave_server()` first for a command that is only for direct messages |
| a test that compares the text of `discord.Error.Network` | it is `the connection failed` now, without `can't reach Discord` |

Without the kit, put `Click(discord.ComponentData)` and `Form(discord.ModalData)` into your enum, and look at `custom_id`: see [Buttons and menus](components.html).

`discord.redis.Publisher` and `Subscriber` work as before. For something new, use [`discord.brokers`](brokers.html), which can do more. It reads and writes the same stream, so you can change one process after the other:

| `discord.redis` | `discord.brokers` |
|---|---|
| `Publisher.new(url)`, `events.forward(client)?` | `discord.brokers.forward(client)?` |
| `Subscriber.new(url, "worker-1")`, `events.work(client) { .. }?` | `discord.brokers.work(client) { .. }?` |
| a name for each worker | nothing: each gets one by itself |
| a `stream` of its own for each bot | a `prefix` in `discord.brokers.Options` |

Provide `discord.redis.Broker(options)` in `main`, as in [Scaling](scaling.html#events-for-workers).

## From 0.5.0 to 0.5.1

Your code stays the same. Install Blood 0.0.25 as in [Set up](setup.html), write `v0.5.1` as the `tag` in `package.blood`, and run `blood pkg lock`.

If your bot runs on Debian or Ubuntu, add `MALLOC_TRIM_THRESHOLD_` as in [Put it online](hosting.html#4-start-it-with-the-server). It needs less memory then.

## From 0.4.0 to 0.5.0

Only two enums have changed. If your `match` over `discord.Notice` lists every variant, add `.VoiceLost { .. }`. If it does so for `discord.gateway.Fault`, add `.RefuseVoice`. To play audio, see [Voice](voice.html).

The compiler refuses two more mistakes: a default outside the limits of its option, such as `min: 1` with `hours: u64 = 0`, and two commands with one name. If such a default means that nothing was chosen, use `hours: Option<u64>`.

## From 0.3.0 to 0.4.0

### Commands

Each command is a struct now, with its function below it. Before, all commands were variants of one enum:

```text
@derive(discord.Commands)
enum Slash {
    /// Bans someone
    @discord.Commands(permission: .BanMembers)
    Ban {
        /// Who to ban
        who: discord.User,
    },
}
```

The same as a struct, with the enum that lists what the bot handles:

```text
/// Bans someone
@derive(discord.SlashCommand)
@discord.SlashCommand(permission: .BanMembers)
struct Ban {
    /// Who to ban
    who: discord.User,
}

@derive(discord.Events)
enum Bot { Ban(Ban) }
```

| 0.3.0 | Now |
|---|---|
| a variant of an enum with `discord.Commands` | a struct with `discord.SlashCommand`. The comment and the attributes go over the struct |
| `Tag(Tag)` with a comment, for subcommands | the comment and attributes go over `enum Tag`, which has `discord.SlashCommand`, too |
| `.Command(.Ban { who }) => ..` | `.Ban(c) => c.run(ctx)?`, and `c.who` |
| `@discord.Commands(flatten) Music(Music)` | `Music(Music)`, where `Music` is an enum with `discord.Events` |
| `count: Option<u64>`, then `count ?? 1` | still works, and so does `count: u64 = 1` |

### Everything else

| 0.3.0 | Now |
|---|---|
| `ctx.client.rest().ban_member(..)`, `client.rest()` | `ctx.api().ban_member(..)`, `client.api()` |
| `client.send(channel, m)` | `client.api().create_message(channel, m)` |
| `client.reply(message, m)` | `ctx.reply(m)`, or `create_message` with `reply_to: .Some(message.id)` |
| `client.edit(message, m)`, `client.delete(message)` | `edit_message(message.channel_id, message.id, m)`, `delete_message(message.channel_id, message.id)` |
| `client.react(message, "👍")` | `create_reaction(message.channel_id, message.id, "👍")` |
| `client.set_commands(list)`, `client.set_guild_commands(guild, list)` | `client.register(list, .Global)`, or `client.api().set_global_commands(app, list)` |
| `GuildMemberAdd(discord.GuildMember)`, then `m.member.nick` | `GuildMemberAdd(discord.Member)`, then `m.nick`. `m.guild_id` is an `Option`, and `ctx.guild_id()?` works, too |
| `create_channel(guild, ChannelOptions { name: .Some("x") })` | `create_channel(guild, .{ name: "x" })`, which is a `NewChannel` |
| `edit_channel(id, ChannelOptions { .. })` | `edit_channel(id, .{ .. })`, which is a `ChannelEdit` |
| `topic: .Some(.Some("x"))`, `topic: .Some(.None)`, and the same for every part that a change can take away | `topic: .Set("x")`, `topic: .Clear`. Parts that can't be taken away stay `.Some("x")` |
| `timeout_member(guild, user, until, "why")` | `edit_member(guild, user, .{ communication_disabled_until: .Set(until) }, "why")`, and `.Clear` to end it |
| `RoleOptions`, `AutoModerationRuleOptions`, `ScheduledEventOptions` | `NewRole`, `NewAutoModerationRule` and `NewScheduledEvent` to make one, and `RoleEdit`, `AutoModerationRuleEdit` and `ScheduledEventEdit` to change one |
| `Overwrite { id: Snowflake.new(user.id.get()), kind: .Member, .. }` | `Overwrite { who: .Member(user.id), .. }` |
| `delete_channel_overwrite(channel, id)` | `delete_channel_overwrite(channel, .Member(user.id))` |
| `RoleId.new(guild.get())` for `@everyone` | `guild.everyone()` |
| `fail .Refused("No.")` | `return ctx.reply("No.", ephemeral: true)?` |
| `impl discord.Failure for MyError` | leave it out: any error that can be shown will do |
| `words: discord.Words { .. }`, also in a `Translation` | write your own answers in your function |
| `cooldown: 10` | [`discord.kit.cooldown(ctx, "name", seconds: 10)?`](kit.html#cooldowns) |
| `owner_only` | compare `ctx.user()?.id` with your id |
| `bot_permission: .BanMembers` | look at `ctx.interaction()?.app_permissions`, or let Discord refuse. It also meant `guild_only`, so add that |
| `client.can_ban_member(i, who)?` | compare the roles, as `outranks` in the [moderation bot](examples.html) does |
| `client.reply(i, ..)`, `client.defer_reply(i)` and the like | the method of `ctx`. For another interaction, such as one from `wait_for`, `client.context(event)` makes one |
| the message that `client.reply(i, ..)` returned | `client.api().get_response(i)?` after the answer |
| `ctx.follow_up(..)` | `ctx.reply(..)` |
| `exchange_code(app, secret, ..)`, `refresh_token(app, secret, ..)` | `.Some(secret)` |
| `exchange_code_pkce(app, ..)`, `refresh_public_token(app, ..)` | `exchange_code(app, .None, ..)`, `refresh_token(app, .None, ..)` |
| `get_application(id)`, `update_application(id, ..)` | `get_current_application()`, `edit_current_application(..)` |
| a `Page` for `get_reactions`, `get_thread_members`, `get_poll_voters` and `get_joined_private_archived_threads` | a `limit`, and the one direction that Discord has: `after` or `before` |
| `edit_guild_template(guild, code, name, description)` | `.Some(name)`, `.Some(description)` |
| `edit_incident_actions(guild, IncidentActions { .. })` | `IncidentActionsEdit { invites_disabled_until: .Set(time) }` |
| `SoundEdit { emoji_id: .Some(id) }` | `.Set(id)`. `.Clear` takes the emoji away |

Requests have names and arguments by the same rules everywhere: first where, then what, then the change, and the `reason` last.

| 0.3.0 | Now |
|---|---|
| `list_members(guild, 100, user)` | `get_members(guild, limit: .Some(100), after: .Some(user))` |
| `get_guild_channels`, `get_guild_roles`, `get_guild_integrations`, `delete_guild_integration`, `add_guild_member` | `get_channels`, `get_roles`, `get_integrations`, `delete_integration`, `add_member` |
| `ban_member(guild, user, 0, "why")`, `bulk_ban(guild, users, 0, "why")` | `ban_member(guild, user, "why")`, `bulk_ban_members(guild, users, "why")`. The seconds come last |
| `set_nickname(guild, user, "x")` | `edit_member(guild, user, .{ nick: .Set("x") })` |
| `start_thread(channel, message, "x", .Some(60))` | `create_thread_from_message(channel, message, .{ name: "x", auto_archive_duration: .Some(.OneHour) })` |
| `ForumPost` | `NewForumPost` |
| `create_guild_emoji(guild, "x", image, roles)`, `edit_guild_emoji(guild, id, "x")` | `.{ name: "x", image, roles }`, `.{ name: .Some("x") }`. A new name no longer takes the roles away |
| `create_application_emoji(app, "x", image)`, `create_webhook(channel, "x")`, `create_guild_sticker(guild, "x", ..)`, `create_guild_template(guild, "x")` | `.{ name: "x", .. }` in place of what follows the first argument |
| `create_stage(channel, "x")`, `get_stage`, `edit_stage`, `delete_stage` | `create_stage_instance(.{ channel_id: channel, topic: "x" })`, and so on |
| `edit_voice_state(guild, user, channel, false)`, `edit_current_voice_state(guild, false)` | `.{ channel_id: .Some(channel), suppress: .Some(false) }`, `.{ suppress: .Some(false) }` |
| `edit_widget_settings(guild, WidgetSettings { .. })` | `WidgetSettingsEdit { .. }` |
| `create_scheduled_event_exception(guild, event, start, options)`, `ScheduledEventExceptionOptions` | `NewScheduledEventException { original_scheduled_start_time: start, .. }`, `ScheduledEventExceptionEdit` |
| `create_test_entitlement(app, sku, id, true)` | `create_test_entitlement(app, sku, .Guild(guild))`, or `.User(user)` |
| `get_webhook_message(id, message, token)`, `delete_webhook_message(id, message, token)` | first the token, then the message, as in `edit_webhook_message` |
| `get_reactions(.., 25, .None, true)`, `get_poll_voters(.., 25)`, `get_thread_members(thread, 100)`, `get_pins(channel, 50, time)` | `limit: 25, burst: true`, `limit: .Some(25)`, `limit: .Some(100)`, `limit: 50, before: time` |
| `AuditLogQuery { page: Page { limit: .Some(5) } }`, and the same in `EntitlementQuery` | `AuditLogQuery { limit: .Some(5) }` |
| `edit_onboarding`, `edit_role_connection`, `edit_command_permissions`, `edit_channel_overwrite`, `update_invite_target_users` | `set_..`, because they replace all that was there |
| `send_soundboard_sound`, `get_template`, `client_credentials`, `get_current_user_guild_member`, `get_invite_target_users_job_status`, `bulk_delete_invite_target_users` | `send_sound`, `get_guild_template`, `get_client_credentials`, `get_current_member`, `get_invite_target_job`, `bulk_remove_invite_target_users` |
| `get_guild_new_member_welcome`, `count_guild_scheduled_event_users`, `list_guild_scheduled_event_exception_users`, `get_public_keys`, `get_openid_connect_userinfo`, `get_current_user_application_entitlements`, `execute_github_compatible_webhook`, `execute_slack_compatible_webhook` | `get_server_guide`, `get_scheduled_event_user_counts`, `get_scheduled_event_exception_users`, `get_oauth2_keys`, `get_openid_user`, `get_current_user_entitlements`, `execute_github_webhook`, `execute_slack_webhook` |
| `get_my_oauth2_application()` | `get_current_application()` |
| `ctx.defer_reply(true)` | `ctx.defer_reply(ephemeral: true)` |
| `Fake.new(options, true)` | `Fake.new(options)`. It is always strict |
| `discord.run(options) { .. }`, `discord.serve(..)` | `discord.cli.run(options) { .. }`, `discord.cli.serve(..)` |
| `get_bans(guild, Page { after: .Some(9) })`, and the same for subscriptions and users of events | `get_bans(guild, after: .Some(discord.UserId.new(9)))` |
| `get_current_user_guilds(page, .Some(2))` | `get_current_user_guilds(after: .Some(guild), shard: .Some(2))` |
| `get_guild_join_requests(guild, "APPROVED", page)` | `get_guild_join_requests(guild, status: .Approved)` |
| `if !client.set_presence(p) { .. }`, and the same for `request_guild_members`, `request_soundboard_sounds` and `request_channel_info` | `client.set_presence(p)?`, or `try` to see the reason |
| `i.context == .Some(0)` | `i.context == .Some(.Guild)` |
| `.Config(text)` for a missing intent, a closed connection or an interaction that can't be answered | `.IntentOff { .. }`, `.NotSent(..)`, `.Interaction(text)` and the others of `discord.Error` |
| `client.message(channel, id)` for a message that was deleted | `ctx.before()` in the handler of `MessageDelete` |
| a type of your own with `discord.FromOption`: `fails { discord.Error }`, `fail .Invalid("why")` | `fails { discord.Invalid }`, `fail .Refused("why")` |
| `.Disconnected { shard, reason }` | `.Disconnected { shard, reason, .. }`. It also has a `code` |

### What behaves differently

The compiler doesn't find these.

**Every bot:**

- **The bot registers its commands only if you say so.** Add `register: .Global` to the options of the process that should, or call `client.register` when you deploy. Before, every process registered everywhere.
- **The bot says nothing by itself.** If your function fails or a check doesn't hold, it only prints the reason, and Discord tells the person that the app didn't respond. To answer, [catch the error](errors.html#a-global-error-handler), or add [`Blocked` and `Invalid`](errors.html#when-something-cant-be-read) to `Bot`.
- **A server's admins decide who uses a command.** `permission` on a whole command is where they start, and the bot no longer blocks someone they have let in. If a command must never be open to others, look at `ctx.interaction()?.member` in its function. Subcommands, buttons and forms are checked as before.
- **The bot keeps nothing unless you say so.** `client.guild(id)` and `client.channel(id)` ask Discord each time. For the old behaviour, add `cache: [.Guilds, .Channels]`. In a server with 100 channels and 20 roles, that keeps 102 entries, about 95 KB, and saves 101 requests for 101 lookups.
- Blood must be 0.0.23. It keeps what it builds in a cache of its own, so the `.blood` folder in your project can go.
- If `main` lets an error through, Blood 0.0.23 prints only the name of its type. Catch it there and use `discord.cli.exit_code`, as in [the database guide](database.html#use-it).

**Answers and requests:**

- `ctx.update` fails after `ctx.reply`. Call it first, or call `ctx.defer_update()?` before both.
- `ctx.respond` sends all suggestions that you give it. Discord refuses more than 25, and those with more than 100 characters.
- `create_message` refuses `ephemeral`, and an answer after `defer_reply` refuses `silent` and `tts`. Before, they had no effect.
- An edit that adds a layout and keeps `content` or `embeds` is refused. Leave them out, and they are taken away.
- A thread from `create_thread` is public unless you say otherwise. It was private.
- A pick in an old menu or form that the bot doesn't have any more makes the whole click or form `Invalid`. Before, it was left out.
- `client.request` refuses a path with `..`, `.`, `\` or an encoded `/`.

**Tests:**

- `Client.handle`, `Fake.handle` and `Fake.run` return an `Outcome`: `assert fake.run("/ping") { .. }? is .Handled`.
- `fake.run` fails for a command with a `permission` that the person doesn't have. Call `fake.allow([..])` first.
- A message or form over Discord's limits is refused.

**Several processes, Redis and stores:**

- Upgrade the gateway process and its workers together.
- An event can be handled twice if a worker crashes, but a command isn't. Make what your function writes [safe to repeat](scaling.html#when-a-worker-crashes).
- If you provide single layers instead of `discord.Live` or `discord.Host`: `Subscriber.next`, `Subscriber.work`, `client.receive` and `discord.Web` need `discord.Observer`, such as `discord.Observer.Log`. `client.claim`, `client.receive` and `discord.Web` need `std.sys.Random`, and `Subscriber.next` needs `std.sys.Stdio`. `client.presence` and `client.deleted_message` need `discord.Io`.
- A store of your own has one `increment`, which takes what `increment_from` did. It fails for a key that holds text. A key has one value, whether it was set or counted.

## From 0.2.0 to 0.3.0

The types are generated from Discord's description now. Names and fields are the same, but many numbers and texts have a type of their own. The compiler finds all of these places:

| 0.2.0 | 0.3.0 |
|---|---|
| `intents: [.GuildMessages]` | leave it out, or `intents: .Only([.GuildMessages])` |
| `Event(discord.Event)`, then `.Event(.MessageCreate(m))` | `MessageCreate(discord.Message)`, then `.MessageCreate(m)`. The old way still works, and [gets more events](events.html#all-events-or-your-own-choice). |
| `m.kind == 19` | `m.kind is .Reply` |
| `m.flags & (1 << 6) != 0` | `m.flags.contains(.Ephemeral)` |
| `guild.verification_level >= 2` | `guild.verification_level.code() >= 2` |
| `team_member.role == "admin"` | `team_member.role is .Admin` |
| `Overwrite { kind: 1, .. }` | `Overwrite { kind: .Member, .. }` |
| `AllowedMentions { parse: ["users"] }` | `AllowedMentions { parse: [.Users] }` |
| `contexts: .Some([0, 1])` | `contexts: .Some([.Guild, .BotDm])` |
| `discord.ReferencedMessage` | `discord.Message` |
| `m.interaction_metadata` with a `user` | the `user` is an `Option`, as in `ScheduledEventUser`, because Discord can leave it out |
| `discord.rest.GatewayBot`, `Pin`, `Pins`, `SessionStartLimit`, `InviteTargetJob`, `ThreadSearchResult` | the same in `discord` |

Things that behave differently:

- Without `intents`, a bot gets the events that its enum names, and the intents for its cache. Before, it got none. `cache: []` and `intents: .Only([])` are as before.
- A bot with `Shards.Auto` [adds shards while it runs](scaling.html#growing).
- If you have your own store, it needs `delete_many`. If you `provide` single layers instead of `discord.Live` or `discord.Host`, add `discord.CacheFilter.KeepAll`.
- Blood must be 0.0.22.

## From 0.1.0 to 0.2.0

Everything is in one package now, and most names got shorter. Your old way of handling events still works after these renames:

| 0.1.0 | 0.2.0 |
|---|---|
| `discord.model.User`, and all other types | `discord.User` |
| `discord.ClientOptions` | `discord.Options` |
| `client.run { event => .. }` | `client.for_each_event { event => .. }` |
| packages `discord.model`, `discord.rest`, `discord.gateway`, `discord.store` | only `discord`. The names `discord.rest.Client` and the like are the same. |
| seven grants in `package.blood` | [four grants](setup.html#2-make-a-project). The package also needs `.Env` and `.Stdio`. |
| `Event.InteractionCreate(i)`, then `i.data`, then the command's name | an [enum of commands](commands.html) |
| `client.reply(i, ..)` | `ctx.reply(..)`. The old one is still there, and returns the message. |
| a separate program to register commands | `register: .Global` in the options, or `client.register(..)` |
| your own loop around `Subscriber.next` | `events.work(client) { .. }` |
| your own `http.App` for interactions | `discord.serve(..)` |

Things that behave differently:

- The bot registers its commands when it starts. It never deletes others. `register: .No` turns this off.
- `client.run` handles up to 32 events at once. If two messages in a channel must be handled in their order, set `concurrency: 1`.
- `discord.Button.new` takes an enum or a text as the id.
- `Error` has a new variant, `Refused`, for what people should read. A complete `match` needs an arm for it.
- Upgrade the gateway process and its workers together.
