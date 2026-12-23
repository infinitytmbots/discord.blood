---
title: Interactions over HTTP
description: "Answer Discord slash commands from a web server in Blood, without a gateway connection, and check Discord's signatures."
nav_order: 7
---

# Interactions over HTTP

Discord can send commands and clicks to a web address instead of the gateway. A bot that only answers those needs no connection of its own. It gets no other events.

Every request is signed. **You must check that**, or anyone could send your bot commands in someone else's name. Discord tests it too, and refuses an address that accepts wrong signatures.

```rust
layer Interactions(key: discord.model.Verifier): http.App needs { discord.store.Store, std.sys.Clock } {
    fn routes(mut b: http.RouterBuilder) fails { http.RouteConflict } { b.add(.Post, "/interactions", 0)? }
    fn handle(mut req: http.Request) -> http.Response { answer(key, req) }
}

fn answer(key: discord.model.Verifier, req: http.Request) -> http.Response needs { discord.store.Store, std.sys.Clock } {
    let signature = req.header("x-signature-ed25519") ?? ""
    let timestamp = req.header("x-signature-timestamp") ?? ""
    if !key.verify_at(signature, timestamp, req.body_bytes(), std.sys.Clock.wall()) { return http.Response.status_json(401) }
    let interaction = discord.model.Interaction.from_json(req.body_bytes()) catch { std.json.Bad { .. } => return http.Response.status_json(400) }
    let response: discord.rest.Response = match interaction.data {
        .Ping => .Pong,
        _ => {
            let id = "discord:${interaction.application_id}:interaction:${interaction.id}"
            let first = discord.store.Store.set_if_absent(id, "1", 601_000) catch { discord.store.Error { .. } => return http.Response.status_json(503) }
            if !first { return http.Response.status_json(409) }
            .Message(discord.model.MessageOptions { content: "Pong!" })
        },
    }
    http.Response.text(200, response.to_body()).with_content_type("application/json")
}
```

In `main`, take the public key from the app's page in the Developer Portal:

```rust
let key = discord.model.Verifier.new(public_key)?
provide { discord.Live, Interactions(key) } { http.serve(8080)? }
```

This example allows five minutes of clock skew in either direction. It claims each non-ping ID before running the command. Share a store across replicas, synchronize their clocks and make any external writes idempotent. A failed attempt can leave its ID claimed.

Then set the address, such as `https://example.com/interactions`, as **Interactions Endpoint URL** in the Developer Portal. Discord needs `https://`, so put a server with a certificate in front.

- Answer within three seconds. For longer work, return `.DeferredMessage { ephemeral: false }`, and later call `edit_response` of a `discord.rest.Client`.
- An answer can't have files here. Defer it, and send them with `edit_response`.
- `package.blood` needs Blood's `http` package as a dependency of your own.
