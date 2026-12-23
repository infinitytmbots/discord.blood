---
title: Individual packages
description: "Use only the Discord HTTP API or only the gateway from Blood, without the full client."
nav_order: 8
---

# Using individual packages

For a script that only sends messages, install `discord.rest`. Use the package folder as `--path` and review the grants that `blood pkg add` prints.

```sh
blood pkg add github:infinitytmbots/discord.blood@v0.1.0 --path rest --name discord.rest
```

## Only the HTTP API

This function posts a message without opening a gateway connection.

```rust
fn post(token: std.Redacted<str>, channel: discord.model.ChannelId) needs { discord.rest.Io } fails { discord.model.Error } {
    let api = discord.rest.Client.new(token)?
    defer api.close()
    let _ = api.create_message(channel, "The build is green.")?
}
```

`provide { discord.rest.Live }` in `main`.

For a JSON route without a typed method, `request` uses the same rate limits and errors.

```rust
fn lobby(api: discord.rest.Client, id: discord.model.Snowflake) -> str needs { discord.rest.Io } fails { discord.model.Error } {
    api.request(.Get, "/lobbies/$id")?
}
```

`discord.rest.Client.bearer(token)` acts for a user who has logged in with OAuth2. `discord.model.authorization_url` makes the link, and `exchange_code`, `refresh_token` and `revoke_token` handle the tokens. `Client.without_token()` is enough for webhooks.

For [PKCE](https://docs.discord.com/developers/topics/oauth2#pkce), generate a fresh random verifier for each login and pass its S256 challenge to `authorization_url`. Check the returned `state` against the browser session and the issuer `iss` against `https://discord.com`. Use `exchange_code_pkce` to exchange the code without a client secret. Only apps with **Public Client** enabled can use `refresh_public_token`. Confidential clients use `refresh_token` with their secret. Discord excludes `role_connections.write` from PKCE.

## Only the gateway

With a single shard, keep calling `next_event` even when the channel is quiet. That call also sends heartbeats.

```rust
fn listen(token: std.Redacted<str>) needs { discord.gateway.Io, std.sys.Stdio } fails { discord.model.Error } {
    let shard = discord.gateway.Shard.new(token, discord.gateway.Config { intents: [.GuildMessages] })?
    defer shard.close()
    while true {
        let event = shard.next_event(1000)? ?? continue
        if event is .MessageCreate(m) { std.sys.Stdio.eprintln("${m.author.username}: ${m.content}") }
    }
}
```

`discord.rest.FakeApi` and `discord.gateway.FakeGateway` are the two halves of `discord.Fake`.

## Find a familiar operation

| Task | [discord.js](https://discord.js.org/docs/packages/discord.js/main) | [Discordeno](https://discordeno.js.org/) | [Twilight](https://twilight.rs/) | Blood |
|---|---|---|---|---|
| Start a bot | `Client.login` | [`bot.start()`](https://discordeno.js.org/docs/examples/node) | `Shard` | `client.run` |
| Consume interactions | `interactionCreate` | `interactionCreate` | `Event::InteractionCreate` | `.InteractionCreate(i)` |
| Send the first answer | `interaction.reply` | [`interaction.respond`](https://discordeno.js.org/docs/examples/reactionroles) | `create_response` | `client.reply(i, text)?` |
| Register one guild command | guild command manager | REST helpers | interaction client | `client.rest().create_guild_command(..)?` |
| Limit cached data | cache settings | desired properties | cache configuration | `ClientOptions.cache` and `ignore_events` |
| Consume events directly | shard events | gateway | [`next_event`](https://docs.rs/twilight-gateway/latest/twilight_gateway/struct.Shard.html) | `client.connect()` and `client.next_event()` |

These operations play similar roles across libraries. In Blood, the bot owns the client and closes it with `defer client.close()`. Register commands separately from startup. See [which commands registration replaces](commands.html).
