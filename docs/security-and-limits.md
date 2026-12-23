---
title: Security and limits
description: "What the Discord client checks, which requests can notify users, and what has been tested against Discord."
nav_order: 9
---

# Security and limits

## Security

### Tokens and logs

The example reads `DISCORD_TOKEN` from the environment. Keep it out of source control and shell history. Formatting an event prints its name, but raw payloads, application errors and test request records can contain credentials or personal data.

The client sends the token to Discord or to your configured proxy. It checks certificates and ignores resume addresses outside Discord. Plain HTTP requires an explicit opt-in for a proxy.

### Mentions and permissions

By default, messages can notify users and the author of a message you reply to. Roles and `@everyone` stay quiet. Use `AllowedMentions.none()` when forwarding text that should never ping anyone. `AllowedMentions.all()` also enables role and everyone mentions.

Server admins can override command defaults. The [ban handler](examples.html#commands-with-options) defers the reply and calls `client.can_ban_member(i, target)?` to check current permissions and role positions over REST. Only a confirmed Unknown Member response skips the target's role check.

For [HTTP interactions](http-interactions.html), pass the signature, timestamp and original request bytes to `Verifier.verify_at` before parsing. Claim the interaction ID in a shared store before making changes so multiple replicas can recognize retries.

### Shared state

Shards sharing a store reserve a session start against Discord's reported budget. Resuming a session uses no new start. Bots on the same public IP should share a store and `rest.egress` value. The default pause threshold is 9,000 invalid requests. Other applications, in-flight requests and store failures can affect that count.

Restrict Redis access to the bot and its workers. Readers can see cached data and any raw events published to the worker stream. Writers can change shared limits and inject events.

[Report a vulnerability privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

| Test environment | Coverage |
|---|---|
| Discord, Blood 0.0.20 | The example connected, registered a command in one server and answered two `/ping` interactions. |
| Simulated gateway | Tests dispatch events from 64 shards to eight handler tasks, start 100 shards in one process and check shard ranges. Disconnect recovery and session resume have only been tested here. |
| Redis 7 in CI | Tests send simulated Discord events through a real Redis stream, check the worker's REST request and verify redelivery after a failed handler. |

[Run the shard and worker tests](testing.html#testing-shards-and-workers) to check routing and concurrency locally. Throughput on a live bot depends on the mix of events, cache settings and handler latency. See [Scaling](scaling.html) for the queue limits and worker configuration.

### Connections and API coverage

- The client receives voice state events but can't join voice channels. Blood's `http` package requires IPv4.
- Restart the client to change the shard count. A process accepts [up to 200 shards](scaling.html#shards). Discord can reject a login with too few shards.
- The Social SDK and the Slack and GitHub webhook formats are unsupported. Use `client.rest().request(..)` for JSON routes without a typed method.
- `command.validate()?`, `message_options.validate()?` and `component.validate()?` catch some errors locally. Discord checks the full payload.
- Blood disallows a nested closure inside `client.run { .. }`. Move that work into a function, as in the [starter](index.html#first-program).
