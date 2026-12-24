---
title: Commands over HTTP
description: "Answer Discord slash commands from a web server in Blood, without a connection that stays open."
parent: When you need more
nav_order: 5
---

# Commands over HTTP

Discord can send commands, clicks and forms to a web address instead. The bot needs no connection that stays open, but gets no messages or other events.

Only the start is different. `discord.serve` takes the place of `discord.run`:

```rust
/// Commands arrive over HTTP, without a connection to the gateway.
fn web() -> u8 needs { discord.Io, std.sys.Env, std.sys.Net, std.sys.Poll } {
    let public_key = std.sys.Env.var("DISCORD_PUBLIC_KEY") ?? ""
    discord.serve(discord.Endpoint { public_key }) { ctx, command => try on_command(ctx, command) }
}
```

1. Copy the public key from the app's page in the Developer Portal into `DISCORD_PUBLIC_KEY`. It isn't secret.
2. Discord needs `https://`. Put a server with a certificate in front, and let it pass `/interactions` on to port 8080.
3. Start the bot, then enter the address, such as `https://example.com/interactions`, as **Interactions Endpoint URL** in the Developer Portal.

`Endpoint` also takes `port` and `path`. In a container, set `public: true`, or only programs on the same machine can connect.

## What it does for you

- It refuses requests that Discord didn't sign, or that are older than five minutes.
- It answers each request at once, and your function answers through Discord's API. So files and `ctx.defer_reply()?` work as usual.
- If the queue of 1,024 events is full, the server responds with 503 and asks the store to release the claim so another delivery can be accepted. Don't rely on Discord retrying.
- An interaction that comes twice is handled once. Several processes need [a store that they share](scaling.html#several-processes) for that.

## In your own web server

`discord.Web(client, key, "/interactions")` is an `http.App`, and `client.receive(key, req)` handles a request in a route of your own. Call `client.prepare<Slash>()?` first, and run `client.work { ctx, command => .. }` next to your server. Call `client.stop()` at shutdown to finish queued work and let the workers exit. Your `package.blood` needs Blood's `http` package then.

Next: [The parts alone](parts.html)
