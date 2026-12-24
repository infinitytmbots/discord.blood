---
title: Security and limits
description: "What the Discord client checks, which requests can notify users, and what has been tested against Discord."
parent: When you need more
nav_order: 7
---

# Security and limits

## Security

### Tokens and logs

The example reads `DISCORD_TOKEN` from the environment. Keep it out of source control and shell history. Formatting an event prints its name, but raw payloads, application errors and test request records can contain credentials or personal data.

The client sends the token to Discord or to your configured proxy. It checks certificates and ignores resume addresses outside Discord. Plain HTTP requires an explicit opt-in for a proxy.

### Mentions and permissions

By default, messages can notify users and the author of a message you reply to. Roles and `@everyone` stay quiet. Use `AllowedMentions.none()` when forwarding text that should never ping anyone. `AllowedMentions.all()` also enables role and everyone mentions.

Server admins can override what Discord shows to whom. So the bot checks `permission` itself when someone uses a command, a button or a form. It goes by the permissions that Discord sends with the interaction. The [moderation bot](examples.html) also calls `client.can_ban_member(i, target)?`, which checks current permissions and role positions over REST. Only a confirmed Unknown Member response skips the target's role check.

Whoever sees a button can click it, and can read its id. Treat what is in one as a request, and check whether the person may do it.

For [HTTP interactions](http-interactions.html), `discord.serve` checks the signature and the time over the original bytes before it reads them, and takes each interaction once. Give several replicas a shared store, and synchronize their clocks.

### Shared state

Shards sharing a store reserve a session start against Discord's reported budget. Resuming a session uses no new start. The default pause threshold is 9,000 invalid requests. Requests that are under way and store failures can affect that count.

Restrict Redis access to the bot and its workers. Readers can see cached data and any raw events published to the worker stream. Writers can change shared limits and inject events.

[Report a vulnerability privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

| Test environment | Coverage |
|---|---|
| Discord, version 0.1.0 on Blood 0.0.20 | The example connected, registered a command in one server and answered two `/ping` interactions. |
| Discord, 0.3.0 development build on Blood 0.0.22 | A test bot registered a command in one server, received it through the gateway and sent a private reply. A separate live check confirmed that `get_current_application()` reads team permissions containing `*`. |
| Simulated Discord | Growing shards while the bot runs, automatic intents and the rules of the cache, the enums, checks, forms, registration, handling many events at once and interactions over HTTP. Tests also dispatch events from 64 shards to eight handler tasks, start 100 shards in one process and check shard ranges. Disconnect recovery and session resume have only been tested here. |
| Discord's description | Each type reads an example with everything that Discord documents for it, also with each value as an unexpected `null`. Each request is sent to the simulated Discord. The generator writes these tests, so they follow Discord too. |
| Redis 7 in CI | Tests send simulated Discord events through a real Redis stream to workers, and check that each command is answered once. |

From the root of the repository, `blood test discord/client_tests.blood` runs the shard tests, and `DISCORD_TEST_REDIS=redis://127.0.0.1:6399 blood test redis` the worker tests on a Redis server that you don't need for anything else. Without the variable, they are skipped. Throughput on a live bot depends on the mix of events, cache settings and handler latency. See [Scaling](scaling.html) for the queue limits and worker configuration.

### Connections and API coverage

- The client receives voice state events but can't join voice channels.
- Blood's `http` package requires IPv4.
- The client [adds shards by itself](scaling.html#growing) in one process. A process accepts up to 200 shards. Bots that run in several processes have to be restarted for more.
- The types, events and simple requests are generated from Discord's own description, which is checked every day. A value that this version doesn't know arrives as `Other`. The requests of the Social SDK and the Slack and GitHub webhook formats haven't been tried with Discord. Some documented routes, including [application identity profiles](https://docs.discord.com/developers/resources/application-identity-profile), have no typed method in this version. Use `client.rest().request(..)` for those JSON requests.
- `command.validate()?`, `message_options.validate()?` and `component.validate()?` catch some errors locally. Discord checks the full payload.
- Blood disallows a closure inside the one for `discord.run { .. }`. Move the work into a function, as in the [first program](setup.html#what-the-code-means).
- Services that your handlers use must be `shareable`, because several run at once.
