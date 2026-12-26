---
title: Security and limits
seo_title: Security and limits of discord.blood
description: "What the Discord client checks, which requests can notify users, and what has been tested against Discord."
parent: When you need more
nav_order: 8
redirect_from: /security-and-limits.html
---

# Security and limits

## Security

### Tokens and logs

Keep `DISCORD_TOKEN` out of your code, your repository and the history of your shell. The library sends it only to Discord, or to a proxy that you have set, and leaves it out of what it prints. Raw events and requests can contain other tokens, and user content, so take care if you log them.

### Permissions and mentions

- Anyone who can see a button can click it and read its state. Give it a [`permission`](errors.html#checks), or check who clicked.
- A permission check doesn't cover the role hierarchy. Before your bot bans or edits a member, [compare the roles](errors.html#the-bots-permissions).
- A message can ping the users it mentions, but [no roles or `@everyone`](messages.html#mentions-times-and-formatting).

### Commands over HTTP

`discord.cli.serve` checks Discord's signature and the time of each request before it reads it, and takes each interaction once. With several processes, this needs a store that they share, and clocks that are right.

### Redis

Let only the bot and its workers use it. Whoever can read it sees cached data and events. Whoever can write to it can send your bot events.

[Report a vulnerability privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

### What has been tested

| With | What |
|---|---|
| Discord, version 0.1.0 on Blood 0.0.20 | The example connected, registered a command in one server and answered two `/ping` commands. |
| Discord, a development build of 0.3.0 on Blood 0.0.22 | A test bot registered a command in one server, received it and sent an ephemeral reply. Another check read the permissions of an app's team. |
| Discord, version 0.4.0 on Blood 0.0.23 | Bots ran in a real server: commands with all kinds of options, buttons, menus, forms, ephemeral and deferred replies, waiting for a click, and error handling. They also created, edited and deleted channels and messages, and sent embeds, files, reactions and threads. |
| Discord, version 0.5.0 on Blood 0.0.23, on macOS | A bot joined a voice channel and played encrypted Opus files, to one listener and to several, also while people joined. A listener left and came back, the connection was cut while something played, the bot moved to another channel and back, paused, left, joined again, and was thrown out. Both kinds of encryption between bot and server were used. |
| A fake voice server | Voice on macOS and Linux, with everything above, several people who come and go, and lost sessions. On a Mac with every processor busy, no packet of sound was more than a millisecond late. We haven't measured that on a Linux computer of its own. |
| A fake Discord | All of the above again on every change, and what is hard to cause on purpose: rate limits, broken connections and resuming, adding shards while the bot runs, up to 100 shards in one process, and commands over HTTP. |
| Discord's own description | Each type reads an example of what Discord describes, also with an unexpected `null` in each place. Each request goes to the fake Discord. Discord describes most events only in its guides, so their examples are written by hand. |
| Redis 7 | Events go through a real Redis stream to workers, and each command is answered once. |

To run the Redis tests yourself, use a Redis that you don't need for anything else: `DISCORD_TEST_REDIS=redis://127.0.0.1:6399 blood test redis`. Without the variable, they are skipped.

### Connections and API coverage

- The bot can [play audio](voice.html) in voice channels. It can't receive any, and has no video. This works on macOS and Linux.
- It needs IPv4.
- Types, events and simple requests are generated from Discord's description, which a job compares every day. A value that this version doesn't know arrives as `Other`.
- A few routes have no function, such as [application identity profiles](https://docs.discord.com/developers/resources/application-identity-profile). Use `ctx.api().request(..)` for those: see [The parts alone](parts.html#only-the-http-api).
- Webhooks in the formats of Slack and GitHub haven't been tried with Discord.
- Blood doesn't allow a function in braces inside the one for `discord.cli.run { .. }`. Call a function there, as the [first bot](setup.html#what-the-code-means) does.
