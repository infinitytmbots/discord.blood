---
title: The parts
description: "Use only the Discord HTTP API or only the gateway from Blood, without the full client."
nav_order: 8
---

# The parts

## Find a familiar operation

| Task | [discord.js](https://discord.js.org/docs/packages/discord.js/main) | [Discordeno](https://discordeno.js.org/) | [Twilight](https://twilight.rs/) | Blood |
|---|---|---|---|---|
| Start a bot | `Client.login` | [`bot.start()`](https://discordeno.js.org/docs/examples/node) | `Shard` | `client.run` |
| Consume interactions | `interactionCreate` | `interactionCreate` | `Event::InteractionCreate` | `.InteractionCreate(i)` |
| Send the first answer | `interaction.reply` | [`interaction.respond`](https://discordeno.js.org/docs/examples/reactionroles) | `create_response` | `client.reply(i, text)?` |
| Register one guild command | guild command manager | REST helpers | interaction client | `client.rest().create_guild_command(..)?` |
| Limit cached data | cache settings | desired properties | cache configuration | `ClientOptions.cache` and `ignore_events` |
| Consume events directly | shard events | gateway | [`next_event`](https://docs.rs/twilight-gateway/latest/twilight_gateway/struct.Shard.html) | `client.connect()` and `client.next_event()` |

These are conceptual matches. In Blood the bot owns the client and closes it with `defer client.close()`. Match event variants, use typed IDs and declare `needs { discord.Io }`. Register commands independently of startup. See [commands](commands.html) for replacement semantics.

The client is made of packages that also work alone. Install one with its folder as `path`, and let `blood pkg add` print the grants:

```sh
blood pkg add github:infinitytmbots/discord.blood@v0.1.0 --path rest --name discord.rest
```

## Only the HTTP API

For scripts and web servers that act as a bot but don't listen.

```rust
fn post(token: std.Redacted<str>, channel: discord.model.ChannelId) needs { discord.rest.Io } fails { discord.model.Error } {
    let api = discord.rest.Client.new(token)?
    defer api.close()
    let _ = api.create_message(channel, "The build is green.")?
}
```

`provide { discord.rest.Live }` in `main`.

For a call without a method, use `request`. It has the same rate limits and errors:

```rust
fn lobby(api: discord.rest.Client, id: discord.model.Snowflake) -> str needs { discord.rest.Io } fails { discord.model.Error } {
    api.request(.Get, "/lobbies/$id")?
}
```

`discord.rest.Client.bearer(token)` acts for a user who has logged in with OAuth2. `discord.model.authorization_url` makes the link, and `exchange_code`, `refresh_token` and `revoke_token` handle the tokens. `Client.without_token()` is enough for webhooks.

For [PKCE](https://docs.discord.com/developers/topics/oauth2#pkce), generate a fresh random verifier for each login and pass its S256 challenge to `authorization_url`. Check the returned `state` against the browser session and the issuer `iss` against `https://discord.com`. Use `exchange_code_pkce` to exchange the code without a client secret. Only apps with **Public Client** enabled can use `refresh_public_token`. Confidential clients use `refresh_token` with their secret. Discord excludes `role_connections.write` from PKCE.

## Only the gateway

One shard, and a loop that asks for the next event. Heartbeats go out inside `next_event`, so keep calling it.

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
