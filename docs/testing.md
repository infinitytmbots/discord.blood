---
title: Testing
description: "Test Discord bots in Blood without a network or a token: script answers with discord.Fake, break connections and check what was sent."
nav_order: 5
---

# Testing

`discord.Fake` stands in for Discord. Give its client and an event to your code, then look at what was sent.

```rust
test "ping" {
    provide { discord.Live } {
        let fake = discord.Fake.new(discord.ClientOptions {}, true)?
        defer fake.close()
        handle(fake.client(), fake.message("!ping"))?
        handle(fake.client(), fake.command("ping"))?
        assert fake.sent().len() == 1 && fake.sent()[0].body.contains("Pong!")
    }
}
```

- `fake.message(text)`, `fake.command(name, options)` and `fake.click(custom_id, values)` make events, from a user named Ada.
- `fake.sent()` lists every request with its `route`, `query`, JSON `body`, `files` and audit log `reason`.

The second argument to `Fake.new` enables strict interaction replies. A second default acknowledgment fails with code 40060. Create a new fake interaction for each command. The fake echoes registered commands for both individual and bulk registration. Script explicit replies to test Discord-generated IDs, nullable fields, or error responses.

## Set answers

```rust
test "a missing channel is reported" {
    provide { discord.Live } {
        let fake = discord.Fake.new()?
        defer fake.close()
        fake.api().reply("POST /channels/5/messages", .Status { status: 404, json: r#"{"code":10003,"message":"Unknown Channel"}"# })
        let sent = try fake.client().send(discord.model.ChannelId.new(5), "hi")
        assert sent is .Err(e) && e.is_not_found()
    }
}
```

An answer is `.Json(text)`, `.Status { status, json }`, `.TooManyRequests { retry_after_ms, global }`, `.Limited { .. }` with rate limit headers, `.Disconnect` or `.Unreachable`.

## Run the whole bot

`client.run` works too. `fake.gateway()` sends events and breaks connections:

```rust
test "the bot survives a broken connection" {
    provide { discord.Live } {
        let fake = discord.Fake.new()?
        defer fake.close()
        let client = fake.client()
        let resumed = std.sync.Atomic.new(false)
        client.run { event =>
            if event is .Ready(_) { fake.gateway().fail_with(.Break) }
            if event is .Resumed { .. } {
                resumed.store(true, .Release)
                client.stop()
            }
        }?
        assert resumed.load(.Acquire)
    }
}
```

`fail_with` also takes `.Close(code)`, `.GoSilent`, `.ForgetSession`, `.RefuseConnection` and `.AskToReconnect`.

{: .warning }
> The fake doesn't check permissions or whether Discord would accept a message. Try new kinds of messages in a real server once.
