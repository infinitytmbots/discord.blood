---
title: Security and limits
description: "Security advice for Discord bots in Blood, and what the library does not do yet, such as voice and IPv6."
nav_order: 9
---

# Security and limits

## Security

- **Keep the token in a secret manager.** Pass it through the environment. Formatting an event prints its name. Raw payloads, application errors and test request records can contain credentials or personal data.
- **It only goes to Discord**, or to a proxy that you set. Certificates are always checked, plain-text connections are refused unless you allow them for the proxy, and an address for resuming that isn't Discord's is ignored.
- **Messages ping users only.** `@everyone` and roles in a text stay quiet unless you pass `allowed_mentions: .all()`, because the text may come from someone else.
- **Coordinate logins.** Shards sharing a store reserve a start against Discord’s reported budget. A resume uses no new start.
- **Coordinate outbound traffic.** Bots using the same public IP should share a store and `rest.egress` value. The default pause threshold is 9,000 invalid requests. Other applications, in-flight requests and store failures can affect that count.
- **Check current permissions and role positions.** Command defaults can be overridden. Use `client.can_ban_member(i, target)?` before a member ban. Recheck sensitive actions with REST even when the cache has data.
- **Verify HTTP requests.** Check the signature over the original bytes and the timestamp with `Verifier.verify_at`. Deduplicate interaction IDs before side effects.
- **Redis must be private.** Whoever can write to it controls your bots. Whoever can read it sees what the cache has, and with workers everything that Discord sends.

Please report vulnerabilities [privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

- **Live testing.** On Blood 0.0.20, the ping example connected to Discord, registered a server command and answered two `/ping` interactions. Session resume and recovery after a disconnect have only been tested with simulated connections.
- **No voice.** The bot can't join voice channels, but it gets the events about them.
- **IPv4 only.** Blood's `http` package refuses IPv6 addresses.
- **Coverage is partial.** The Social SDK and Slack and GitHub webhook formats are examples of gaps. Use `client.rest().request(..)` for unwrapped JSON routes.
- **The number of shards is fixed while the bot runs.** To change it, restart. Discord tells you with a refused login when there are too few.
- **Validation is optional.** Call `command.validate()?`, `message_options.validate()?` or `component.validate()?` for common local checks. Discord still checks the complete payload.
- Inside `client.run { .. }` Blood allows no other closure. Call a function of your own, as in the examples.
