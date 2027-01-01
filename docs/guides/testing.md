---
title: 10. Tests
seo_title: Test a Discord bot without a token
description: "Test Discord commands, buttons and forms in Blood without a token or network."
nav_order: 11
redirect_from: /testing.html
---

# Tests

At the end of this page, `blood test` checks your bot without Discord.

Put this into a new file `main_tests.blood`, next to `main.blood`. It tests the bot from the first page:

```rust
namespace mybot

test "/since answers with a date" {
    provide { discord.Live, tls.Disabled } {
        let fake = discord.Fake.new()?
        defer fake.close()
        assert fake.run("/since who:500") { ctx, c: Since => try c.run(ctx) }? is .Handled
        assert fake.reply().content.starts_with("user500 joined Discord on <t:")
    }
}

test "/since fails when Discord refuses the answer" {
    provide { discord.Live, tls.Disabled } {
        let fake = discord.Fake.new()?
        defer fake.close()
        let refused = r#"{"code":50035,"message":"Invalid Form Body"}"#
        fake.api().reply("POST /interactions/9000/token-9000/callback", .Status { status: 400, json: refused })
        assert fake.run("/since who:500") { ctx, c: Since => try c.run(ctx) }? is .Failed { .. }
    }
}
```

- `discord.Fake` is a fake Discord client. Users, roles, channels and files are referenced by id, and any id exists.
- `tls.Disabled` refuses every encrypted connection. The fake needs none.
- `fake.run` executes a command. `is .Handled` means that the handler ran without an error. Always assert it: a failing handler doesn't fail the test.
- As on Discord, the first answer must come within three seconds. After slow work without `ctx.defer_reply()?`, it fails with `.TooLate`. `blood run -- try` says so, too.
- `fake.reply()` is what the bot said last, with its `content`, `embeds`, `components`, `files` and `ephemeral`.
- The second test lets Discord refuse the answer. `r#"..."#` is a text in which quotation marks need no `\`.

If your bot has an enum `Bot`, write `{ ctx, event => try on_event(ctx, event) }` after `fake.run(..)`. A service of yours goes into `provide { discord.Live, tls.Disabled, Points.Memory }`.

## Permissions

By default, the user has no permissions and the bot has all:

```rust
fake.allow([.ManageMessages])
fake.allow_bot([.SendMessages])
fake.leave_server()   // from here on, in direct messages
```

`fake.run` fails for a command that Discord would hide from the user, so call `fake.allow` first. `fake.allow_bot` changes only `app_permissions`: requests still work.

## Clicks, forms and messages

Make the event, and let the bot handle it:

```rust
assert fake.handle(fake.click(Click.Cancel)) { ctx, event => try on_event(ctx, event) } is .Handled
```

| | |
|---|---|
| `fake.click(Click.Cancel)` | A click on a button |
| `fake.click(Pick.Snacks { picked: [] }, ["nuts"])` | A pick in a menu |
| `fake.submit(Form.Feedback { .. })` | A form submission with these values |
| `fake.typing("/weather city:Ber")` | An autocomplete interaction. `fake.suggestions()` has the response |
| `fake.message("!hello Ada")` | A message |

`fake.form()` is the form that the bot has opened. `fake.sent()` lists every request that the bot has made.

The fake enforces Discord's documented limits, but not every rule, so the real API can still reject a request.

## See what it looks like

This is optional. [BludCord](https://github.com/binoverfl0w/bludcord), a Discord client in Blood, can draw what your bot sends as a picture, without a token or an account. You or your AI agent can then check a message like a web page. It is a separate project, not part of the library.

BludCord's releases don't have this yet, so build [the branch `bot-gaps`](https://github.com/binoverfl0w/bludcord/tree/bot-gaps). Its README says what it needs.

```sh
blood run -- try --json "/since who:500" > reply.json
bludcord --preview reply.json --shot reply.png
```

`try --json` writes the command and every request that the bot made. Pictures and files that the bot uploads aren't in there: put them into a folder and add `--files FOLDER`. `--wide 380` is about as wide as a phone.

`try` stops after one command. To see a message after a click, write the file in a test, after `fake.handle(..)`:

```rust
std.sys.write_text("reply.json", fake.transcript())?
```

The pictures come close to Discord, but aren't exact. Polls look different, for example.

## Stub API responses

Requests that read data, such as old messages, need a stubbed response, or they fail. This one returns an unknown channel:

```rust
test "a missing channel is reported" {
    provide { discord.Live, tls.Disabled } {
        let fake = discord.Fake.new()?
        defer fake.close()
        fake.api().reply(
            "POST /channels/5/messages", .Status { status: 404, json: r#"{"code":10003,"message":"Unknown Channel"}"# },
        )
        let sent = try fake.client().api().create_message(discord.ChannelId.new(5), "hi")
        assert sent is .Err(e) && e.is_not_found()
    }
}
```

For a successful response, use `.Json(r#"{"id":"1","username":"mybot"}"#)` in place of `.Status { .. }`.

`fake.gateway()` sends events and breaks the connection. [All of it](../docs/discord.html#fake)

Next: [Put it online](hosting.html)
