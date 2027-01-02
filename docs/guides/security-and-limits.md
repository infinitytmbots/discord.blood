---
title: Security and limits
seo_title: Security and limits of discord.blood
description: "What the Discord client checks, which requests can notify users, and what has been tested against Discord."
parent: When you need more
nav_order: 11
redirect_from: /security-and-limits.html
---

# Security and limits

## Security

### Tokens and logs

Keep `DISCORD_TOKEN` out of your code, your repository and the history of your shell. The library sends it only to Discord, or to a proxy that you have set, and leaves it out of what it prints. Raw events and requests can contain other tokens, and user content, so take care if you log them.

### TLS

Your bot chooses who encrypts its connections. The guides use [AWS-LC](https://github.com/aws/aws-lc), Amazon's TLS library, through Blood's package `tls.awslc`. Blood downloads it when it builds the bot, and checks its SHA-256. Nobody has audited Blood's bindings to it.

AWS-LC doesn't build for Linux with musl, such as Alpine, or for Windows on ARM. There, use `tls.Unaudited`, Blood's own TLS, in place of `tls.awslc.Sys, tls.awslc.Live`, and remove `tls.awslc` from `package.blood`. Nobody has audited it either.

Both check the server's certificate and name, and speak TLS 1.3 only.

Which one you use is up to you, and it's mostly about memory. AWS-LC needs about 1 MB for each shard and each voice call, and Blood's own TLS a few KB: with 66 shards, our test bot took 135 MB and 60 MB. We suggest AWS-LC until Blood's own TLS has been audited, because the library itself is widely used.

### Permissions and mentions

- Anyone who can see a button can click it and read its state. [Check who clicked](errors.html#what-discord-doesnt-check).
- A permission check doesn't cover the role hierarchy. Before your bot bans or edits a member, [compare the roles](errors.html#the-bots-permissions).
- A message can ping the users it mentions, but [no roles or `@everyone`](messages.html#mentions-times-and-formatting).

### Commands over HTTP

`discord.cli.serve` checks Discord's signature and the time of each request before it reads it, and takes each interaction once. With several processes, this needs a store that they share, and clocks that are right.

### Voice

Calls are encrypted end to end with [DAVE](https://daveprotocol.com), Discord's protocol. We don't write that part ourselves: `discord.voice` uses [libdave](https://github.com/discord/libdave), the library that Discord's own apps use. People in a call agree on their keys with [MLS](https://www.rfc-editor.org/rfc/rfc9420), an open internet standard. In 2024, Trail of Bits audited the [design](https://github.com/trailofbits/publications/blob/master/reviews/2024-08-discord-dave-protocol-designreview.pdf) and [code](https://github.com/trailofbits/publications/blob/master/reviews/2024-09-discord-dave-protocol-codereview.pdf) for Discord.

Nobody has audited our code around it, or the cryptography of Blood, which encrypts the audio between the bot and Discord. The install script takes one release of libdave, and checks its SHA-256.

### Redis

Let only the bot and its workers use it. Whoever can read it sees cached data and events. Whoever can write to it can send your bot events.

[Report a vulnerability privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new). [SECURITY.md](https://github.com/infinitytmbots/discord.blood/blob/main/SECURITY.md) says what to write.

## Limits

### What has been tested

Since 0.4.0, each release is tried on the real Discord before it comes out.

| With | What |
|---|---|
| Discord, version 0.1.0 on Blood 0.0.20 | The example connected, registered a command in one server and answered two `/ping` commands. |
| Discord, a development build of 0.3.0 on Blood 0.0.22 | A test bot registered a command in one server, received it and sent an ephemeral reply. Another check read the permissions of an app's team. |
| Discord, version 0.4.0 on Blood 0.0.23 | Bots ran in a real server: commands with all kinds of options, buttons, menus, forms, ephemeral and deferred replies, waiting for a click, and error handling. They also created, edited and deleted channels and messages, and sent embeds, files, reactions and threads. |
| Discord, version 0.5.0 on Blood 0.0.23, on macOS | A bot joined a voice channel and played encrypted Opus files, to one listener and to several, also while people joined. A listener left and came back, the connection was cut while something played, the bot moved to another channel and back, paused, left, joined again, and was thrown out. Both kinds of encryption between bot and server were used. |
| Discord, the last builds before 0.5.1 on Blood 0.0.24, on macOS | A bot with two connections got each event once, also while its connections were cut, and a slow function didn't hold up the others. Commands, buttons, a menu, a form, a private channel, waiting for a click and voice worked, and stopping ended what still waited. |
| Discord, version 0.6.0 on Blood 0.0.25, on macOS | A bot with two connections got each event once, also while its connections were cut, and a slow function didn't hold up the others. Commands, buttons, a menu, a form, waiting for a click, pages, a cooldown, a private channel and voice worked, and stopping ended what still waited. |
| Discord, version 0.6.1 on Blood 0.0.26, on macOS | A bot with two connections got each event once, also while its connections were cut three times, and a slow function didn't hold up the others. It made, changed and deleted a channel, and sent, edited and deleted messages, with an embed, a file, a reaction and a thread. Commands, buttons, a menu, a form, pages, a cooldown, a private channel, voice and stopping worked. |
| Discord, version 0.7.0 on Blood 0.0.28 | The library has been completely tested. |
| Discord, version 0.7.1 on Blood 0.0.30 | Everything that changed since 0.7.0 has been tested. |
| A fake voice server | Voice on macOS and Linux, with everything above, several people who come and go, and lost sessions. Receiving from several people at once, with key changes, lost, late and duplicate packets, and a bot that reads too slowly. On a Mac under full CPU load, no audio packet was more than a millisecond late. This hasn't been measured on a dedicated Linux machine. |
| A fake Discord | All of the above again on every change, and what is hard to cause on purpose: rate limits, broken connections and resuming, adding shards while the bot runs, up to 100 shards in one process, and commands over HTTP. |
| A model of Discord | Model checks of the rate limiter, a gateway session, the cache and the tasks that share the shards, in every order of events: about 200,000 situations, with lost answers, dropped connections, expired sessions, slow functions and shards that end. No request is refused because the bot sent too many, except the first to a limit that it doesn't know yet. The bot gets each event once, a shard always gets back online, even if Discord never resumes a session, and the cache has the same channels, threads and people in voice as the server. Each event is handled once, never more at a time than `concurrency` allows, and with `concurrency: 1` in the order of its shard. A slow function holds up no shard, and the client stops as soon as the bot's functions have returned. The models are small: two requests per window, two sessions, one lost answer, and two shards with two events each. |
| Discord's own description | Each type reads an example of what Discord describes, also with an unexpected `null` in each place. Each request goes to the fake Discord. Discord describes most events only in its guides, so their examples are written by hand. |
| Redis 7 | Events go through a real Redis stream to workers, and each command is answered once. |
| Redis 7 | The [brokers](brokers.html). While 3,000 messages went through, a worker was killed, the connections were cut and the server was restarted. None was lost, and up to four came twice. |
| The Discord app, with version 0.6.0 on Blood 0.0.25, on macOS | [Rich Presence](rpc.html): an activity showed up on the profile, changed and went away, and came back by itself after Discord was restarted. |
| The Discord app, with version 0.6.1 on Blood 0.0.26, on macOS | [Rich Presence](rpc.html): an activity showed up on the profile, changed and went away, and came back by itself after Discord was restarted. |
| A fake Discord app | Rich Presence on macOS and Linux, with everything above, and an app that hangs, refuses or closes at the wrong moment. |

To run the tests with Redis yourself, use a server that you don't need for anything else: `DISCORD_TEST_REDIS=redis://127.0.0.1:6399 blood test redis`. Without the variable, they are skipped.

### Connections and API coverage

- The bot can [play and receive audio](voice.html) in voice channels, as Opus packets, which the library doesn't decode. It has no video. This works on macOS and Linux.
- It needs IPv4.
- Types, events and simple requests are generated from Discord's description, which a job compares every day. A value that this version doesn't know arrives as `Other`.
- A few routes have no function, such as [application identity profiles](https://docs.discord.com/developers/resources/application-identity-profile). Use `ctx.api().request(..)` for those: see [The parts alone](parts.html#only-the-http-api).
- Webhooks in the formats of Slack and GitHub haven't been tried with Discord.
- Blood doesn't allow a function in braces inside the one for `discord.cli.run { .. }`. Call a function there, as the [first bot](setup.html#what-the-code-means) does.
