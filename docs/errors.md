---
title: Errors
description: "What each error of the Discord library for Blood means, what is retried, and when a request may have worked although it failed."
nav_order: 4
---

# Errors

Everything fails with `discord.model.Error`. Printing one gives a sentence for people. Keep raw bodies, headers and token-bearing URLs out of logs.

```rust
fn clean_up(client: discord.Client, message: discord.model.Message) -> str needs { discord.Io } {
    match (try client.delete(message)) {
        .Ok(_) => "deleted",
        .Err(e) if e.is_not_found() => "already gone",
        .Err(e) if e.is_missing_permissions() => "I'm not allowed to do that",
        .Err(e) => "failed: $e",
    }
}
```

| Error | What it means |
|---|---|
| `Config` | The token doesn't look like one, or an option is wrong. Nothing was sent. |
| `Unauthorized` | Discord refused the token. The client sends nothing more. |
| `Api` | Discord refused the request. It has the `status`, Discord's `code` and `message`, and `details` on wrong fields. |
| `RateLimited` | Waiting would take longer than `rest.max_wait_ms`, one minute by default. |
| `Network` | The connection failed. If `sent` is true, the request may have worked. |
| `Decode` | The request worked, but the answer wasn't as documented. Please report it. |
| `Closed` | Discord ended the gateway connection for good, such as for an intent that isn't turned on. |
| `SessionLimit` | The bot has logged in too often today. |
| `Store` | The shared store failed for over a minute, so shards can't agree on who logs in. |

## What happens by itself

- **Rate limits** are waited out within the configured budget. An initial interaction response bypasses the bot’s global limit but respects an explicit retry delay. Its retry budget is at most three seconds from the start of the request. Discord’s clock starts when the interaction arrives, so defer early.
- **Uncertain writes** include 408 responses, server errors and connections lost after sending. Use `e.is_outcome_unknown()` and check the result before retrying.
- **Broken connections and errors on Discord's side:** the request is sent again, up to three times, if that can't do anything twice. New messages carry a random number by which Discord recognizes the second one. `follow_up`, webhooks, edits that add files, calls that create something, and `rest().request` with `.Post` or `.Patch` are only sent again if they surely didn't arrive.
- **Too many refusals:** Discord blocks an address after 10,000 refused requests in ten minutes. At 9,000 the client pauses, and says `RateLimited`.
- **The gateway** reconnects and resumes. You see `.Disconnected`, then `.Resumed`, or `.Ready` for a new session.

`client.run` only fails when trying again can't help. One failed `reply` doesn't stop it: your handler decides.
