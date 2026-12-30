---
title: 7. Permissions and errors
seo_title: Command permissions and errors in Blood
description: "Permissions and errors in Discord commands in Blood: who may do what, and what happens when something fails."
nav_order: 8
redirect_from: /errors.html
---

# Permissions and errors

At the end of this page, `/clear` removes messages, but only for members with Manage Messages.

```rust
/// Removes messages from this channel
@derive(discord.SlashCommand)
@discord.SlashCommand(permission: .ManageMessages)
struct Clear {
    /// How many
    @discord.SlashCommand(min: 2, max: 100)
    count: u64 = 10,
    /// Shown in the audit log
    reason: Option<str>,
}

fn Clear.run(c: Clear, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.defer_reply(ephemeral: true)?
    let channel = ctx.channel_id()?
    let messages = ctx.api().get_messages(channel, discord.rest.MessageQuery { limit: c.count })?
    // Discord removes many at once only if none is older than two weeks.
    let oldest = std.sys.Clock.wall().ns - 14 * 86_400_000_000_000
    let recent = [m.id for m in messages if m.id.created_at().ns > oldest]
    if recent.len() < 2 { return ctx.reply("There is nothing to remove.")? }
    ctx.api().bulk_delete_messages(channel, recent, c.reason ?? "")?
    ctx.reply("Removed ${recent.len()} messages.")?
}
```

## Checks

These go over a command:

| | |
|---|---|
| `permission: .ManageMessages` | The permission a member needs. Implies `guild_only` |
| `guild_only`, `dm_only` | Only in servers, or only in direct messages |
| `nsfw` | Only in channels for adults |

For several permissions, write `permissions: "BanMembers | KickMembers"`.

Discord does all of this, so your function isn't even called. Server admins can change who may use a command under **Server Settings → Integrations**. If a command must never be open to others, whatever an admin decides, check the permission in your function as well.

## What Discord doesn't check

Anyone who may use a command may use all of its subcommands, and anyone who sees a button can click it. If that is too much, check it in your function. [`discord.kit`](kit.html#set-up) has a function for that:

```rust
/// Someone clicked on "Close" under a report.
fn close_report(ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    discord.kit.check_permission(ctx, .ManageMessages) catch {
        _ => return ctx.reply("You need Manage Messages for this.", ephemeral: true)?,
    }
    ctx.update("This report is closed.")?
}
```

Buttons from an enum [say who may click them](components.html#buttons-that-remember-something), so they need no such line. Without the kit, look at the `permissions` in `ctx.interaction()?.member`. If a bot has many such checks, let one function [answer for all of them](kit.html#say-why).

## When something can't be read

If the bot can't read what someone sent, your function isn't called. The reason is logged, and the user sees "The application did not respond". To respond instead, add `Invalid(discord.Invalid)` to `Bot`, and these lines to `match`:

```rust
.Invalid(.NotAMember(_)) => ctx.reply("They aren't in this server.", ephemeral: true)?,
.Invalid(_) => ctx.reply("This is out of date. Please try again.", ephemeral: true)?,
```

`NotAMember` occurs when an option of type `discord.Member` gets a user who isn't in the server. `_` covers the rest, mostly buttons from an older version of the bot.

## The bot's permissions

The bot needs permissions as well: for `/clear`, **Manage Messages**. You choose them [for the install link](setup.html#4-create-the-app-on-discord), and a server's admins can change them later in the bot's role. Without them, the request fails. To know before, look at `ctx.interaction()?.app_permissions`.

**The role hierarchy applies as well.** The bot can't kick, ban or edit members whose highest role is at or above its own, nor assign such roles. Move the bot's role up under **Server Settings → Roles**.

Discord doesn't compare the role of the member who ran the command. Check it yourself, or moderators can use the bot against each other. [`discord.kit.check_rank`](kit.html#ask-first-and-compare-roles) does it, and [`discord.kit.check_role`](kit.html#give-roles) before the bot gives someone a role.

## Error handling

If a handler fails, the error is logged and the bot continues with the next event:

```text
/clear failed: GET /channels/5/messages failed: Missing Access (status 403, code 50001)
```

[Something doesn't work](troubleshooting.html#while-it-runs) explains the most common codes. The user sees "The application did not respond", or after `ctx.defer_reply` a permanent "thinking…".

To handle an error where it happens, write `try` before the call instead of `?` after it. You get `.Ok` with the result, or `.Err` with the error:

```rust
fn clean_up(client: discord.Client, message: discord.Message) -> str needs { discord.Io } {
    match (try client.api().delete_message(message.channel_id, message.id)) {
        .Ok(_) => "deleted",
        .Err(e) if e.is_not_found() => "already gone",
        .Err(e) if e.is_missing_permissions() => "I'm not allowed to do that",
        .Err(e) => "failed: $e",
    }
}
```

## A global error handler

To respond to every failure, wrap `on_event` and call the wrapper in `main`:

```rust
/// Catches what goes wrong in `on_event`, for example to send it to a log of your own.
fn handle(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    on_event(ctx, event) catch {
        e => {
            std.sys.Stdio.eprintln("for my log: $e")
            ctx.reply("That didn't work, and we know about it.")?
        },
    }
}
```

If the bot may have answered already, or you want functions that refuse something with a reason, use [`discord.kit`](kit.html#say-why).

## Retries and rate limits

The library waits for rate limits, reconnects, and retries idempotent requests. If the connection breaks during any other request, such as creating a message, it may or may not have been executed. `e.is_outcome_unknown()` is true in that case, so check before you retry.

[All errors](../docs/discord-types.html#error)

Next: [Messages and other events](events.html)
