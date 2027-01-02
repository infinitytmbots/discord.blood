---
title: Something doesn't work
seo_title: Fix errors in a Discord bot in Blood
description: "Error messages you may see with a Discord bot in Blood, why they appear, and what to do."
nav_order: 14
redirect_from: /troubleshooting.html
---

# Something doesn't work

Start with `blood run -- check`. It tests the token and the connection, and says which commands Discord doesn't know yet.

## On Discord

**The command isn't there.**
- Restart the Discord app. It remembers old lists.
- Without `register: .Global` in the [options](registering.html), the bot registers nothing. With it, a line such as `registered since` names new and changed commands at the start.
- If it has a `permission`, Discord hides it from members without it.

**"/roll failed: .. was too late"**, or **"The application did not respond"** on Discord.
- Is the bot running? If your function fails or a check doesn't hold, it [prints why](errors.html#error-handling).
- The first answer must come within three seconds. Before slow work, call `ctx.defer_reply()?`. See [Replies](messages.html#when-it-takes-longer).
- Is it running twice, such as on your computer and on a server? Then either one may get the command.

**A command that you have removed is still there.** Add `remove_other_commands: true` to the options.

**The bot is online, but doesn't see messages.** Its `Bot` needs `MessageCreate(discord.Message)`. If you choose the `intents` yourself, add `.GuildMessages`.

**Messages arrive without their text.** Turn on the **Message Content Intent** in the Developer Portal, on the **Bot** page. If you choose the `intents` yourself, add `.MessageContent`, too.

## When the bot starts

**"there is no token"**: [set `DISCORD_TOKEN`](setup.html#5-start-the-bot) in the same terminal in which you start the bot.

**"DISCORD_TOKEN isn't a bot token"**: you have copied something else, such as the client secret. The token is on the **Bot** page.

**"Discord refused the bot's token"**: it was reset, or part of it is missing. Click **Reset Token** on the **Bot** page and use the new one.

**"\`GuildMemberAdd\` needs the GuildMembers intent, which is turned off"**, or **"Discord closed the connection: .. (code 4014)"**: turn on the [switch for this intent](events.html#intents) in the Developer Portal.

**"the bot has connected too often"**: it was restarted again and again, and has used up its logins for the day. Wait as long as the message says, and find out why it stops.

## While it runs

The bot prints a line for everything that fails, with Discord's code:

| Code | What it means |
|---|---|
| 50013 Missing Permissions | The bot's role lacks a permission, or [isn't high enough](errors.html#the-bots-permissions). |
| 50001 Missing Access | The bot can't see the channel. |
| 50007 Cannot send messages to this user | The user has blocked the bot or disabled direct messages. |
| 50035 Invalid Form Body | Discord doesn't like what you sent, such as an empty message. The line names the field. |
| 10062 Unknown interaction | The answer came too late. Call `ctx.defer_reply()?` before slow work. |
| 40060 Interaction has already been acknowledged | Something else has answered. Is the bot running twice? |

Other lines:

**"voice needs Discord's library libdave: .."**: run [`install-libdave.sh`](voice.html#set-up) in the folder of the project. If the line names `GLIBC_2.38`, the server's Linux is too old for libdave.

**"Discord didn't let the bot into the voice channel"**: it is full, or the bot's role lacks **Connect**.

**"the call in server .. has no connection, and tries again"**: the bot repairs this itself. If the lines keep coming, check the network.

**".. can't be read: \`who\` isn't as this version of the bot expects it"**: a button or form from an older version, or a command that has changed since it was registered.

**"shard 0 has no connection, and tries again"**: one such line is nothing to worry about. If they keep coming, the bot is offline: check the network.

## From Blood

**"invalid_const_expression: requires_violation (.. EACH_COMMAND_OF_Bot_HAS_ITS_OWN_NAME)"**: two commands in the enum `Bot` have the same name. Rename a struct, or give it another name with `@discord.SlashCommand(name: "..")`.

**"the default isn't between \`min\` and \`max\`"**: change the default or the limits. If the default only means that nothing was chosen, use an `Option`, such as `count: Option<u64>`.

**"this call needs \`discord.CacheFilter\`"**, or another service that you have never heard of: write `needs { discord.Io }` on the function. That is all of them.

**"no impl of \`discord.Events\` for .. Click"**: write `Click(discord.kit.Clicked<Click>)` in your enum `Bot`. See [Buttons that remember something](components.html#buttons-that-remember-something).

**"Grant needs a field 'source'"**: your Blood is newer than the version of the library in `package.blood`. Add `toolchain: "0.0.26"` for version 0.6.1 of the library, or [move to a newer one](migrating.html).

**"authority approval required"** from `blood pkg lock`: something is missing in `package.blood`. The message has the exact line to add, after `manifest:` or `grants:`.

**"missing or invalid package provenance receipt"** or **"dependency pins, capabilities or FFI rejected"**: run `blood pkg fetch`. This happens when you build a project for the first time on another computer. If it stays, `blood --version` must be 0.0.30.

**"Git revision 'refs/tags/..' not found"**: the version in `package.blood` doesn't exist. See the [releases](https://github.com/infinitytmbots/discord.blood/releases).

**"Discord shows a description here"**: a command or option has no `///` comment above it. The message names it, as in `Since.who`.

**"cannot be captured by a .. parallel task closure"**, because something **"is not \`Shareable\`"**: a service that commands use must be a [`shareable service`](database.html#store-the-points).

## Still stuck?

[Open an issue](https://github.com/infinitytmbots/discord.blood/issues) with the message and the code around it. Leave out the token.
