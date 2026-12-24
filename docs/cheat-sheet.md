---
title: Cheat sheet
description: "Common tasks for Discord bots in Blood, in a line or two each."
nav_order: 12
---

# Cheat sheet

Inside a function that has `ctx` and `needs { discord.Io } fails { discord.Error }`:

```rust
// Answer
ctx.reply("Hello!")?
ctx.reply(discord.MessageOptions { content: "Only for you", ephemeral: true })?
ctx.reply(discord.Embed.new().with_title("News").with_description("..").with_color(0x5865F2))?
ctx.edit_reply("Hello again!")?

// Who, where
let who = ctx.user()?
let guild = ctx.guild_id()?
let name = "${who.mention()} is ${who.display_name()}"

// Messages
let sent = ctx.client.send(channel, name)?
ctx.client.react(sent, "👍")?
let _ = ctx.client.edit(sent, "Changed")?
ctx.client.delete(message)?

// Members and roles
ctx.client.rest().add_member_role(guild, user.id, role)?
ctx.client.rest().remove_member_role(guild, user.id, role)?
ctx.client.rest().kick_member(guild, user.id, "The reason, for the audit log")?
ctx.client.rest().ban_member(guild, user.id, 0, "The reason")?

// Look something up
let server = ctx.client.guild(guild)?
let member = ctx.client.member(guild, user.id)?
ctx.reply("${member.display_name()} is in ${server.name} since ${member.joined_at ?? "forever"}")?

// Say no. Only the person sees it.
if user.bot { fail .Refused("Not for bots.") }
```

In the terminal:

| | |
|---|---|
| `blood run -- try` | Lists the commands |
| `blood run -- try /since who:500` | Uses one without Discord |
| `blood run -- check` | Tests the login, and changes nothing |
| `blood run` | Starts the bot |
| `blood test` | Runs the tests |

In the options, `discord.run(discord.Options { .. }) { .. }`:

| | |
|---|---|
| `intents: .Only([.GuildMessages, .MessageContent])` | [Which events to get](events.html). Without it, those that your enum names |
| `register: .Guild(discord.GuildId.new(123))` | [Commands only in a test server](registering.html) |
| `presence: .Some(discord.Presence.new(.Idle))` | The bot's status |
| `concurrency: 1` | One event after the other |
| `words: discord.Words { .. }` | [What the bot says by itself](errors.html#your-own-words) |
