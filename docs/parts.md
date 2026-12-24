---
title: The parts alone
description: "Use only the Discord HTTP API or only the gateway from Blood, without the full client."
parent: When you need more
nav_order: 6
---

# The parts alone

`discord.rest` and `discord.gateway` are in the same package as the client, and work without it.

## Only the HTTP API

This function posts a message without opening a gateway connection.

```rust
fn post(token: std.Redacted<str>, channel: discord.ChannelId) needs { discord.rest.Io } fails { discord.Error } {
    let api = discord.rest.Client.new(token)?
    defer api.close()
    let _ = api.create_message(channel, "The build is green.")?
}
```

`provide { discord.rest.Live }` in `main`.

For a JSON route without a typed method, `request` uses the same rate limits and errors.

```rust
fn lobby(api: discord.rest.Client, id: discord.Snowflake) -> str needs { discord.rest.Io } fails { discord.Error } {
    api.request(.Get, "/lobbies/$id")?
}
```

`discord.rest.Client.bearer(token)` acts for a user who has logged in with OAuth2. `discord.authorization_url` makes the link, and `exchange_code`, `refresh_token` and `revoke_token` handle the tokens. `Client.without_token()` is enough for webhooks.

For [PKCE](https://docs.discord.com/developers/topics/oauth2#pkce), generate a fresh random verifier for each login and pass its S256 challenge to `authorization_url`. Check the returned `state` against the browser session and the issuer `iss` against `https://discord.com`. Use `exchange_code_pkce` to exchange the code without a client secret. Only apps with **Public Client** enabled can use `refresh_public_token`. Confidential clients use `refresh_token` with their secret. Discord excludes `role_connections.write` from PKCE.

## Only the gateway

With a single shard, keep calling `next_event` even when the channel is quiet. That call also sends heartbeats.

```rust
fn listen(token: std.Redacted<str>) needs { discord.gateway.Io, std.sys.Stdio } fails { discord.Error } {
    let shard = discord.gateway.Shard.new(token, discord.gateway.Config { intents: [.GuildMessages] })?
    defer shard.close()
    while true {
        let event = shard.next_event(1000)? ?? continue
        if event is .MessageCreate(m) { std.sys.Stdio.eprintln("${m.author.username}: ${m.content}") }
    }
}
```

`discord.rest.FakeApi` and `discord.gateway.FakeGateway` are the two halves of `discord.Fake`.

## Only the client

`client.connect()` opens the connections, and `client.next_event()` returns events to as many tasks as you like. `client.handle(event) { .. }` does for one event what `client.run` does for all. `client.for_each_event { .. }` calls you with one event after the other.
