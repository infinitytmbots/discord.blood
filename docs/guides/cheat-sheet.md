---
title: Cheat sheet
seo_title: Cheat sheet for Discord bots in Blood
description: "Common tasks for Discord bots in Blood, in a line or two each."
nav_order: 13
redirect_from: /cheat-sheet.html
---

# Cheat sheet

Inside a function that has `ctx` and `needs { discord.Io } fails { discord.Error }`. Here, `channel` and `role` are ids, `user` is a `discord.User`, and `message` a `discord.Message`:

```rust
// Answer
ctx.reply("Hello!")?
ctx.reply("Only for you", ephemeral: true)?
ctx.reply(discord.Embed.new().with_title("News").with_description("..").with_color(0x5865F2))?
ctx.edit_reply("Hello again!")?

// Who, where
let who = ctx.user()?
let guild = ctx.guild_id()?
let name = "${who.mention()} is ${who.display_name()}"

// Messages
let sent = ctx.api().create_message(channel, name)?
ctx.api().create_reaction(channel, sent.id, "👍")?
let _ = ctx.api().edit_message(channel, sent.id, "Changed")?
ctx.api().delete_message(channel, message.id)?
let thread = ctx.api().create_thread_from_message(channel, sent.id, .{ name: "Questions" })?
let _ = ctx.api().create_message(thread.id, "Ask here.")?

// Members and roles
ctx.api().add_member_role(guild, user.id, role)?
ctx.api().remove_member_role(guild, user.id, role)?
let in_an_hour = std.time.Timestamp { ns: std.sys.Clock.wall().ns + 3_600_000_000_000 }
let _ = ctx.api().edit_member(guild, user.id, .{ communication_disabled_until: .Set(in_an_hour) }, "Spam")?
ctx.api().kick_member(guild, user.id, "The reason, for the audit log")?
ctx.api().ban_member(guild, user.id, "The reason")?

// A channel for one person and the bot
let bot = ctx.api().get_current_user()?.id
let ticket = ctx.api().create_channel(guild, .{
    name: "ticket"
    permission_overwrites: [
        .{ who: .Role(guild.everyone()), deny: .of([.ViewChannel]) },
        .{ who: .Member(user.id), allow: .of([.ViewChannel, .SendMessages]) },
        .{ who: .Member(bot), allow: .of([.ViewChannel, .SendMessages]) },
    ]
})?

// Changes: what you leave out stays as it is, and `.Clear` removes it
let _ = ctx.api().edit_channel(ticket.id, .{ name: .Some("closed") })?
let _ = ctx.api().edit_channel(ticket.id, .{ topic: .Set("Done") })?
let _ = ctx.api().edit_channel(ticket.id, .{ topic: .Clear })?

// Look something up
let server = ctx.client.guild(guild)?
let member = ctx.client.member(guild, user.id)?
ctx.reply("${member.display_name()} is in ${server.name} since ${member.joined_at ?? "forever"}")?

// The latest bans, from the audit log
let log = ctx.api().get_audit_log(guild, .{ action_type: .Some(.MemberBanAdd), limit: .Some(5) })?
for entry in log.audit_log_entries { std.sys.Stdio.eprintln(entry.reason ?? "no reason") }

// What the bot shows next to its name
ctx.client.set_presence(discord.Presence.new(.Idle).with_activity(.Watching, "the build"))?
```

Without `ctx`, use `client.api()`. [All requests](../docs/discord-rest.html)

In the terminal:

| | |
|---|---|
| `blood run -- try` | Lists the commands |
| `blood run -- try /since who:500` | Uses one without Discord |
| `blood run -- try --json /since who:500` | Writes what the bot sent as JSON, to [see what it looks like](testing.html#see-what-it-looks-like) |
| `blood run -- check` | Tests the login, and changes nothing |
| `blood run` | Starts the bot |
| `blood test` | Runs the tests |

In the options, `discord.cli.run(discord.Options { .. }) { .. }`:

| | |
|---|---|
| `register: .Global` | Tells Discord about the commands when the bot starts. `.Guild(discord.GuildId.new(123))` does it [only in a test server](registering.html) |
| `remove_other_commands: true` | Also deletes commands that the bot no longer has |
| `intents: .Only([.GuildMessages, .MessageContent])` | [Which events to get](events.html#intents). Without it, those that `Bot` needs |
| `presence: .Some(discord.Presence.new(.Idle))` | The bot's status from the start |
| `cache: [.Guilds, .Channels]` | [Keeps these](scaling.html#the-cache), so that the bot asks Discord less. Without it, the bot keeps nothing |
| `concurrency: 1` | One event after the other. Without it, up to 32 at once |

In `Bot`, besides commands, buttons and forms:

| | |
|---|---|
| `MessageCreate(discord.Message)` | An [event](events.html), by its name |
| `Autocomplete(discord.Autocomplete)` | Autocomplete for an option with [suggestions](commands.html#suggestions-while-typing) |
| `Invalid(discord.Invalid)` | [Answer yourself](errors.html#when-something-cant-be-read) when a command or click can't be read |
