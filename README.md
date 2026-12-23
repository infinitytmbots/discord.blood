# discord

A Discord bot library for [Blood](https://blood-lang.org/). The [example bot](examples/ping/main.blood) replies to `/ping` with `Pong!` and ignores ordinary messages, including `!ping`.

[Documentation](https://infinitytmbots.github.io/discord.blood/) · [Start a new project](docs/index.md#start-a-separate-project) · [API reference](docs/reference/index.md)

> [!WARNING]
> **Not for production yet.** Blood 0.0.20 uses unaudited TLS and cryptography. Use a dedicated test bot.

The [live test](docs/security-and-limits.md#limits) covered connecting to Discord, registering a command in one server and answering two `/ping` interactions. Tests for disconnects and session resume use a simulated gateway.

## Get started

The handler checks the command type so a button or context menu item named `ping` won't trigger a reply.

```rust
fn handle(client: discord.Client, event: discord.model.Event) needs { discord.Io } fails { discord.model.Error } {
    if event is .InteractionCreate(i) && i.data is .Command(cmd) && cmd.kind is .ChatInput && cmd.name == "ping" {
        let _ = client.reply(i, "Pong!")?
    }
}
```

From the repository root, run the [example tests](examples/ping/main_tests.blood) without a bot token.

```sh
blood pkg lock
blood test examples/ping
```

### Run it in a test server

1. Create an application in the [Developer Portal](https://discord.com/developers/applications). Under **Installation**, add the `bot` scope and use the install link to invite it. The example needs no privileged intents.
2. Set `DISCORD_TOKEN` from the **Bot** page and `DISCORD_GUILD_ID` to the test server's ID in your environment.
3. [Register the command](examples/ping/register.blood) once, then start the bot.

```sh
blood run ping.main -- register
blood run ping.main
```

Try `/ping` in that server. Registration creates or updates just that server's `/ping` command. On subsequent starts, run only `blood run ping.main`.

## Examples

- [Read slash command options, handle a button or defer a reply](docs/examples.md)
- [Add autocomplete and forms](docs/commands.md)
- [Send embeds, attachments and webhooks](docs/messages.md)
- [Test a handler offline](docs/testing.md) and [handle API errors](docs/errors.md)
- [Split shards across processes or send events to Redis workers](docs/scaling.md)

## Packages

Most bots only need `discord`. For a webhook sender or a single gateway connection, [install an individual package](docs/parts.md) using its folder as `path`.

| Package | Folder | Use it for |
|---|---|---|
| `discord` | `discord` | Running a bot, managing shards and replying to events |
| `discord.model` | `model` | Parsing events and building messages without I/O |
| `discord.rest` | `rest` | HTTP requests, rate limits, retries and uploads |
| `discord.gateway` | `gateway` | One shard's login, heartbeats and session |
| `discord.store` | `store` | In-memory cache and coordination between tasks |
| `discord.redis` | `redis` | Sharing state and handing events to workers across processes |

## Security

The [ban example](docs/examples.md#commands-with-options) calls `client.can_ban_member(i, id)?` to check the caller's and bot's current permissions and role positions. A server admin can override a command's default permissions.

If you receive [interactions over HTTP](docs/http-interactions.md), call `Verifier.verify_at` on the original request bytes before parsing JSON. The example uses `Store.set_if_absent` to reject repeated command IDs. Share that store across replicas.

[Report a vulnerability privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

The client receives voice state events but can't join voice channels. Connections require IPv4. For JSON routes without a typed method, use `client.rest().request(..)`.

[CI](.github/workflows/ci.yml) runs the store and worker tests against Redis 7. The [offline client](docs/testing.md) records requests but can't tell you whether Discord will accept a payload or grant a permission.

[Security and limits](docs/security-and-limits.md) · [Changelog](CHANGELOG.md) · [Issues](https://github.com/infinitytmbots/discord.blood/issues) · [MIT license](LICENSE)

Independent of Discord and the Blood team.
