---
title: 6. Checks and errors
description: "Permissions, cooldowns and error messages for Discord commands in Blood."
nav_order: 7
---

# Checks and errors

At the end of this page, `/clear` removes messages, but only for those who may, and not all the time.

```rust
@derive(discord.Commands)
enum Slash {
    /// Removes messages from this channel
    @discord.Commands(permission: .ManageMessages, bot_permission: .ManageMessages, cooldown: 10)
    Clear {
        /// How many
        @discord.Commands(min: 2, max: 100)
        count: u64,
        /// Shown in the audit log
        reason: Option<str>,
    },
}

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Clear { count, reason } => {
            ctx.defer_reply(true)?
            let channel = ctx.channel_id()?
            let messages = ctx.client.rest().get_messages(channel, discord.rest.MessageQuery { limit: count })?
            if messages.len() < 2 { fail .Refused("There is nothing to remove.") }
            ctx.client.rest().bulk_delete_messages(channel, [m.id for m in messages], reason ?? "")?
            ctx.reply("Removed ${messages.len()} messages.")?
        },
    }
}
```

## Checks

These go on a command, button or form. If one doesn't hold, your function isn't called, and the person is told why.

| | |
|---|---|
| `permission: .ManageMessages` | What the person needs |
| `bot_permission: .ManageMessages` | What the bot needs |
| `cooldown: 10` | How many seconds a person waits before using it again |
| `guild_only`, `dm_only` | Only in servers, or only in direct messages |
| `owner_only` | Only you, or the admins and developers of your team |
| `nsfw` | Only in channels for adults |

If it takes several permissions, write `permissions` or `bot_permissions` with a text: `permissions: "BanMembers | KickMembers"`.

## Say no

For everything else, check it yourself:

```rust
fail .Refused("There is nothing to remove.")
```

Only the person sees the text. Your function ends there. If you already called `ctx.defer_reply()?`, the bot deletes the public loading message before sending the reason privately. Use `ctx.defer_reply(true)?` when the answer should always be private.

## When something goes wrong

If your function fails in any other way, the bot goes on. The person reads "Something went wrong", and the reason is printed where the bot runs, often with what to do about it:

```text
/clear failed: GET /channels/5/messages failed: Missing Access (status 403, code 50001). The bot can't see this channel or server. Invite it, or let its role view the channel.
```

To do something about an error yourself, use `try`:

```rust
fn clean_up(client: discord.Client, message: discord.Message) -> str needs { discord.Io } {
    match (try client.delete(message)) {
        .Ok(_) => "deleted",
        .Err(e) if e.is_not_found() => "already gone",
        .Err(e) if e.is_missing_permissions() => "I'm not allowed to do that",
        .Err(e) => "failed: $e",
    }
}
```

## One place for all errors

Put a function around yours, and call it in `main` instead:

```rust
/// Catches what goes wrong in `on_command`, for example to send it to a log of your own.
fn handle(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    on_command(ctx, command) catch {
        discord.Error.Refused(why) => fail .Refused(why),
        e => {
            std.sys.Stdio.eprintln("for my log: $e")
            fail .Refused("That didn't work, and we know about it.")
        },
    }
}
```

## Your own words

The texts can be changed, and `translations` has them in other languages:

```rust
discord.run(discord.Options { words: discord.Words { cooldown: "Slow down! {}" } }) { ctx, command => try on_command(ctx, command) }
```

<details markdown="block">
<summary>What the library does by itself</summary>

- **Rate limits:** Discord allows only so many requests. The library waits when it has to, up to a minute.
- **Broken connections:** it reconnects and catches up. A request is sent again only if that can't do anything twice.
- **Too many refusals:** Discord blocks programs that keep sending requests it refuses. The library stops before that and waits.
- `e.is_outcome_unknown()` is true if a request may have worked although it failed. Check before you repeat it.

</details>

[All errors](reference/discord-types.html#error)

Next: [Messages and other events](events.html)
