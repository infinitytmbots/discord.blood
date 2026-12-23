---
title: Testing
description: "Test a command handler without a token, simulate gateway reconnects and check worker redelivery with a local Redis server."
nav_order: 5
---

# Testing

Pass a `discord.Fake` client and a simulated event to your handler. Inspect `fake.sent()` to check the route, payload and number of requests. The fake does not check permissions or validate messages against Discord.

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

Use `fake.gateway()` to interrupt a simulated connection during `client.run`. This test checks that the client reports a resumed session.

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

## Testing shards and workers

From the repository root, run the [client tests](https://github.com/infinitytmbots/discord.blood/blob/main/discord/client_tests.blood) with a simulated gateway.

```sh
blood test discord/client_tests.blood
```

One test sends a message through each of 64 simulated shards. Eight tasks share a client and read events concurrently. The test checks that the handlers receive 64 ready events and 64 messages. Other tests check shard range assignments and routing commands to the right shard.

To exercise the [worker example](scaling.html#events-for-other-processes), point `DISCORD_TEST_REDIS` at a disposable Redis instance. The tests write keys and streams. Without this variable, the cases that need a server return early.

```sh
DISCORD_TEST_REDIS=redis://127.0.0.1:6399 BLOOD_NO_VERDICT_CACHE=1 blood test redis
```

The [worker tests](https://github.com/infinitytmbots/discord.blood/blob/main/redis/docs_tests.blood) use real Redis streams with simulated Discord connections. One checks that the worker replies in the right channel. Another interrupts the REST request and checks that a second worker can claim the pending event.

## Testing against Discord

Run the [ping example](index.html#run-the-included-bot) in a test server to check registration and replies with a real token. For a new payload, check the rendered message and who got notified. For moderation commands, try an account that lacks the required permission as well as one that has it. See [live test coverage](security-and-limits.html#limits).
