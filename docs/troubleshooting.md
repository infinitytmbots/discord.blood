---
title: Something doesn't work
description: "Error messages you may see with a Discord bot in Blood, why they appear, and what to do."
nav_order: 13
---

# Something doesn't work

Start with `blood run -- check`. It tests the token, the intents and the connection.

## On Discord

**The command doesn't show up.** Restart the Discord app: it remembers old lists. Then look at what the bot printed when it started: `registered: ..` names new and changed commands. If a command has `permission`, Discord hides it from people without it.

**"The application did not respond".** The bot didn't answer within three seconds.
- Is it running? Does it print an error?
- If the work is slow, call `ctx.defer_reply()?` first. See [Replies](messages.html).
- Is it running twice, such as on your computer and a server? Then either may get the command.

**"Something went wrong."** Your function failed. The reason is printed where the bot runs.

**"This command isn't available any more."** Discord still shows a command that you have removed. `remove_other_commands: true` in the options deletes it at the next start.

**The bot is online, but doesn't see messages.** Its enum needs `MessageCreate(discord.Message)`: see [Messages and other events](events.html). If you choose the `intents` yourself, add `.GuildMessages`. If messages come without their text, turn on the Message Content Intent in the Developer Portal, on the **Bot** page.

## When the bot starts

**"there is no token"**: set `DISCORD_TOKEN` in the same terminal in which you start the bot. See [Set up](setup.html#5-start-the-bot).

**"that isn't a bot token"**: you copied something else. The token is on the **Bot** page. The application id, public key and client secret aren't it.

**"Discord refused the bot's token"**: it was reset, or part of it is missing. Click **Reset Token** on the **Bot** page and use the new one.

**"Discord closed the connection: .. (code 4014)"**: the options ask for an intent that isn't turned on. Turn it on in the Developer Portal, on the **Bot** page under **Privileged Gateway Intents**, or take it out of `intents`.

**"the bot has connected too often"**: it was restarted again and again. Discord allows about 1,000 logins a day. Wait as long as the message says, and find out why it stops.

**"`GuildMemberAdd` needs the Server Members Intent"**, or another one: the bot handles something that Discord only sends after a switch is turned on. The message says where.

## While it runs

**"Missing Permissions" (code 50013)**: the bot's role lacks a permission, or is below the role or person it should change. Move it up under **Server Settings, Roles**.

**"Missing Access" (code 50001)**: the bot can't see the channel.

**"Unknown interaction" (code 10062)**: the answer came too late. Call `ctx.defer_reply()?` before slow work.

**"Interaction has already been acknowledged" (code 40060)**: something else has answered. Is the bot running twice?

**"Invalid Form Body" (code 50035)**: Discord doesn't like what you sent, such as an empty message or an embed that is too long. The message names the field.

## From Blood

**"authority approval required"** from `blood pkg lock`: something is missing in `package.blood`. The message has the exact line to add, after `manifest:` or `grants:`. Or copy the whole file from [Set up](setup.html#2-make-a-project) again.

**"external dependency needs blood pkg lock"**: run `blood pkg lock`.

**"Git revision 'refs/tags/..' not found"**: the version in `package.blood` doesn't exist. See the [releases](https://github.com/infinitytmbots/discord.blood/releases).

**"dependency pins, capabilities or FFI rejected"**: `blood --version` must be 0.0.22. Then run `blood pkg lock` again.

**"Discord shows a description here"**: a command or option has no `///` comment above it. The message names it, as in `Since.who`.

**"cannot be captured by a parallel task"** or **"is not `Shareable`"**: several commands can run at once, so a service that they use must be a `shareable service`. See [A database](database.html).

**"expected a match arm"** or a command that isn't covered: every command of the enum needs a line in `match`.

## Still stuck?

[Open an issue](https://github.com/infinitytmbots/discord.blood/issues) with the message and the code around it. Leave out the token.
