---
title: Commands over HTTP
seo_title: Discord interactions over HTTP in Blood
description: "Answer Discord slash commands from a web server in Blood, without a connection that stays open."
parent: When you need more
nav_order: 6
redirect_from: /http-interactions.html
---

# Commands over HTTP

Normally, the bot keeps a connection to Discord open. Discord can also send commands, clicks and forms to a web address of yours. The bot then gets no messages or other events, and doesn't show up as online.

Your commands stay the same. In `main`, `discord.cli.serve` takes the place of `discord.cli.run`:

```rust
/// Commands arrive over HTTP, without a connection to the gateway.
fn web() -> u8 needs { discord.Io, std.sys.Env, std.sys.Net, std.sys.Poll } {
    let public_key = std.sys.Env.var("DISCORD_PUBLIC_KEY") ?? ""
    discord.cli.serve(discord.Endpoint { public_key }) { ctx, event => try on_event(ctx, event) }
}
```

1. Copy the public key from the app's page in the Developer Portal into the environment variable `DISCORD_PUBLIC_KEY`. It isn't secret. The bot still needs `DISCORD_TOKEN`.
2. The bot listens on port 8080, for `/interactions`. Discord wants `https://`, so put a web server with a certificate in front, and let it pass that path on.
3. Start the bot. Then enter the address, such as `https://example.com/interactions`, as **Interactions Endpoint URL** in the Developer Portal. Discord tests it at once.

`Endpoint` also takes `port` and `path`. Only programs on the same machine can connect, unless you set `public: true`, as in a container. The second argument of `serve` is the options, with `register` as usual.

## What it does for you

- It refuses requests that Discord didn't sign, or that are older than five minutes.
- An interaction that comes twice is handled once. If several processes share the work, give them [a store that they share](scaling.html#several-processes).
- Up to 1,024 events wait for a free handler. If there are more, the server answers with status 503, and the user sees that the command failed.

## In your own web server

`discord.Web(client, key, "/interactions")` is an `http.App` for Blood's `http` package, and `client.receive(key, req)` handles a request in a route of your own. Call `client.prepare<Bot>()?` first, run `client.work { ctx, event => .. }` next to your server, and call `client.stop()` at the end.

Next: [The parts alone](parts.html)
