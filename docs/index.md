---
title: Start here
description: "Write a Discord bot in Blood, step by step: your first command, replies, buttons, forms, a database and a server."
nav_order: 1
permalink: /
---

{% include hero.html %}

## A whole bot

```rust
namespace mybot

/// Shows since when someone has been on Discord
@derive(discord.SlashCommand)
struct Since {
    /// Whose account
    who: discord.User,
}

fn Since.run(c: Since, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("${c.who.display_name()} joined Discord on ${discord.time_mention(c.who.id.created_at(), .LongDate)}")?
}

pub fn main() -> u8 {
    provide { discord.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, c: Since => try c.run(ctx) }
    }
}
```

It has one command, `/since`, which shows when an account was created. The next page explains each line.

{: .warning }
> **Not for production yet.** Nobody has audited the TLS and cryptography of Blood 0.0.23. Use a test bot. See [Security and limits](security-and-limits.html).

## The guide

Read these in order, and stop when your bot does what you want. You don't need to know Blood, but it helps if you have programmed before.

1. [Set up](setup.html): from an empty folder to a bot that answers
2. [Commands](commands.html): options, choices and subcommands
3. [Replies](messages.html): embeds, private answers, files
4. [Channels, roles and messages](actions.html): everything besides answering
5. [Buttons and menus](components.html)
6. [Forms](forms.html)
7. [Permissions and errors](errors.html): who may do what, and what happens when something fails
8. [Messages and other events](events.html)
9. [A database](database.html)
10. [Tests](testing.html)
11. [Put it online](hosting.html)

## Look something up

- [Cheat sheet](cheat-sheet.html): common tasks in a line or two
- [Something doesn't work](troubleshooting.html): messages you may see, and what to do
- [Coming from discord.js, discord.py or poise](coming-from.html)
- [Reference](reference/): every function and type

[When you need more](more.html) is about bigger bots.

Next: [Set up](setup.html)
