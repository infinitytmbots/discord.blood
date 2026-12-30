---
title: The parts alone
seo_title: Discord webhooks and HTTP API in Blood
description: "Post to a Discord webhook, or use only the HTTP API or only the gateway from Blood, without the full client."
parent: When you need more
nav_order: 9
redirect_from: /parts.html
---

# The parts alone

These parts of the library work without the rest.

## Webhooks

A *webhook* is an address that posts into one channel, without a bot. In Discord, you make one in the settings of the channel, under **Integrations**. The address is as secret as a token.

```rust
fn notify(url: str, text: str) needs { discord.rest.Io } fails { discord.Error } {
    let (id, token) = discord.parse_webhook_url(url)?
    let api = discord.rest.Client.without_token()?
    defer api.close()
    let _ = api.execute_webhook(id, token, text, discord.WebhookOptions { username: "Build" })?
}
```

`main` needs only `provide { discord.rest.Live, tls.awslc.Sys, tls.awslc.Live }` for this. A bot can make webhooks itself: `ctx.api().create_webhook(channel, .{ name: "Build" })`.

## Only the HTTP API

This posts a message as your bot, without connecting to the gateway, the connection that brings events:

```rust
fn post(token: std.Redacted<str>, channel: discord.ChannelId) needs { discord.rest.Io } fails { discord.Error } {
    let api = discord.rest.Client.new(token)?
    defer api.close()
    let _ = api.create_message(channel, "The build is green.")?
}
```

`discord.rest.Client` is what `ctx.api()` gives you.

If a route has no function yet, `request` sends and returns JSON, with the same rate limits and errors:

```rust
fn lobby(api: discord.rest.Client, id: discord.Snowflake) -> str needs { discord.rest.Io } fails { discord.Error } {
    api.request(.Get, "/lobbies/$id")?
}
```

### Logging in with Discord

`discord.rest.Client.bearer(token)` acts for a user who has logged in to your website with Discord (OAuth2). `discord.authorization_url` makes the link, and `exchange_code`, `refresh_token` and `revoke_token` handle the tokens. When the user comes back, check that `state` is the one you sent from this browser, and that `iss` is `https://discord.com`.

An app that can't keep a secret uses [PKCE](https://docs.discord.com/developers/topics/oauth2#pkce), with `.None` in place of the client secret. See [`authorization_url`](../docs/discord-types.html#fn-authorization_url).

## Only the gateway

This prints messages as they arrive:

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

`next_event` waits up to a second here, and returns `.None` if nothing came. Keep calling it also when it is quiet, because it tells Discord that the program is still there.

## Only the client

If your bot is a part of a bigger program, make a `discord.Client` yourself, and call `client.run { ctx, event => .. }`. It does the same as `discord.cli.run`, without the command line. `client.connect()`, `client.next_event()` and `client.handle(event) { .. }` do it [step by step](../docs/discord.html#client).

Next: [Rich Presence](rpc.html)
