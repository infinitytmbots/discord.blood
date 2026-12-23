# discord

Build Discord bots in [Blood](https://blood-lang.org/) with typed events, slash commands, automatic sharding and an offline test client.

[Documentation](https://infinitytmbots.github.io/discord.blood/) · [Get started](#get-started) · [Examples](#examples) · [API reference](docs/reference/index.md) · [Changelog](CHANGELOG.md)

> [!WARNING]
> **Not for production yet.** [Blood 0.0.20](https://blood-lang.org/) uses unaudited TLS and cryptography. Use a dedicated test bot. See [Limits](#limits).

## Get started

Create an app in the [Developer Portal](https://discord.com/developers/applications), copy the token from its **Bot** page into your secret manager. Under **Installation**, add the `bot` scope and open the link to invite it.

From the repository root, set `DISCORD_TOKEN` and `DISCORD_GUILD_ID` in your environment. The included bot needs no privileged intents.

```sh
blood pkg lock
blood test examples/ping
blood run ping.main -- register
blood run ping.main
```

Run `/ping` in the test server. The bot replies `Pong!`. The `register` step creates or updates only that server’s `/ping` command. On later starts, run just `blood run ping.main`.

Here’s the [ping bot’s](examples/ping/main.blood) event handler. The [registration code](examples/ping/register.blood) runs separately.

```rust
fn handle(client: discord.Client, event: discord.model.Event) needs { discord.Io } fails { discord.model.Error } {
    if event is .InteractionCreate(i) && i.data is .Command(cmd) && cmd.kind is .ChatInput && cmd.name == "ping" {
        let _ = client.reply(i, "Pong!")?
    }
}
```

Starting a new project? The [installation guide](docs/index.md#start-a-separate-project) includes the full `package.blood` and `main.blood`.

## Examples

- [Slash commands, buttons and deferred replies](docs/examples.md) · [Autocomplete and forms](docs/commands.md)
- [Messages, embeds, attachments and webhooks](docs/messages.md)
- [Test without Discord](docs/testing.md) · [Handle errors and retries](docs/errors.md)
- [Sharding, Redis and workers](docs/scaling.md) · [HTTP interactions](docs/http-interactions.md)
- [Coming from discord.js, Discordeno or Twilight](docs/parts.md) · [Combined reference for agents](docs/llms-full.txt)

## Packages

Most bots only need `discord`. Each part can also be installed by itself, with its folder as `path`.

| Package | Folder | |
|---|---|---|
| `discord` | `discord` | the client that most bots use |
| `discord.model` | `model` | messages, embeds, commands, events and permissions, without I/O |
| `discord.rest` | `rest` | the HTTP API: rate limits, retries, uploads |
| `discord.gateway` | `gateway` | one shard at a time: login, heartbeats, resuming |
| `discord.store` | `store` | what a bot remembers, in memory |
| `discord.redis` | `redis` | the same in Redis, for several processes, and events for workers |

## Security

Keep tokens in a secret manager. Check permissions before moderation actions and verify signatures on HTTP interactions. [Report vulnerabilities privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

Voice connections and IPv6 are unsupported. For JSON routes without a typed method, use `client.rest().request(..)`. See [security and limits](docs/security-and-limits.md) for live test coverage and deployment guidance.

## Issues and license

Bug reports and ideas are welcome in [issues](https://github.com/infinitytmbots/discord.blood/issues). This is an independent project, not made by the Blood team or Discord.

discord is [MIT licensed](LICENSE).
