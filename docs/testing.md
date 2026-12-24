---
title: 9. Tests
description: "Test Discord commands, buttons and forms in Blood without a token or network."
nav_order: 10
---

# Tests

At the end of this page, `blood test` checks your bot in a second, without Discord.

Put this into a new file `main_tests.blood`, next to `main.blood`:

```rust
namespace mybot

test "/since answers with a date" {
    provide { discord.Live } {
        let fake = discord.Fake.new()?
        defer fake.close()
        fake.run("/since who:500") { ctx, command => try on_command(ctx, command) }?
        assert fake.reply().content.starts_with("user500 joined Discord on <t:")
    }
}
```

- `discord.Fake` is a pretend Discord.
- `fake.run` types a command, and goes the whole way: it reads the options, makes the [checks](errors.html#checks) and calls your function.
- `fake.reply()` is what the bot said last. Look at its `content`, `embeds`, `components` and `ephemeral`.

People, roles, channels and files are given by a number, and exist.

## Permissions

The person has no permissions at first, and the bot has all.

```rust
fake.allow([.ManageMessages])
fake.allow_bot([.SendMessages])
fake.leave_server()   // from here on, in direct messages
```

## Clicks, forms and messages

Make the event, and let the bot handle it:

```rust
fake.handle(fake.click(Click.Cancel)) { ctx, action => try on_action(ctx, action) }
```

| | |
|---|---|
| `fake.click(Click.Cancel)` | A click. For a menu, add what was picked: `fake.click(.., ["nuts"])` |
| `fake.submit(Form.Feedback { .. })` | A form, filled in like this |
| `fake.typing("/weather city:Ber")` | Someone is typing. `fake.suggestions()` is what the bot offered. |
| `fake.message("!hello Ada")` | A message |

`fake.form()` is the form that the bot opened. `fake.sent()` lists everything the bot sent to Discord.

## When Discord says no

Tell the fake what to answer to a request:

```rust
test "a missing channel is reported" {
    provide { discord.Live } {
        let fake = discord.Fake.new()?
        defer fake.close()
        fake.api().reply("POST /channels/5/messages", .Status { status: 404, json: r#"{"code":10003,"message":"Unknown Channel"}"# })
        let sent = try fake.client().send(discord.ChannelId.new(5), "hi")
        assert sent is .Err(e) && e.is_not_found()
    }
}
```

`fake.gateway()` sends events and breaks the connection. [All of it](reference/discord.html#fake)

Next: [Put it online](hosting.html)
