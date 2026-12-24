---
title: Start here
description: "Write a Discord bot in Blood, step by step: your first command, replies, buttons, forms, a database and a server."
nav_order: 1
permalink: /
---

# Discord bots in Blood

You describe your commands with an enum and answer them in one function. This is a whole bot:

```rust
namespace mybot

@derive(discord.Commands)
enum Slash {
    /// Shows since when someone has been on Discord
    Since {
        /// Whose account
        who: discord.User,
    },
}

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Since { who } => ctx.reply("${who.display_name()} joined Discord on ${discord.time_mention(who.id.created_at(), .LongDate)}")?,
    }
}

pub fn main() -> u8 {
    provide { discord.Live } {
        discord.run { ctx, command => try on_command(ctx, command) }
    }
}
```

It adds `/since` to a server, which shows since when someone has been on Discord.

{: .warning }
> **Not for production yet.** Blood 0.0.21 uses unaudited TLS and cryptography. Use a test bot. See [Security and limits](security-and-limits.html).

## The guide

Read these in order, or stop when your bot does what you want. Each page adds something small to the bot above.

1. [Set up](setup.html): from an empty folder to a bot that answers
2. [Options](commands.html): what people fill in
3. [Replies](messages.html): embeds, private answers, files
4. [Buttons and menus](components.html)
5. [Forms](forms.html)
6. [Checks and errors](errors.html): who may do what, and what happens if something fails
7. [Messages and other events](events.html)
8. [A database](database.html)
9. [Tests](testing.html)
10. [Put it online](hosting.html)

## Look something up

- [Cheat sheet](cheat-sheet.html): common tasks in a line or two
- [Something doesn't work](troubleshooting.html): messages you may see, and what to do
- [Coming from discord.js, discord.py or poise](coming-from.html)
- [Reference](reference/): every function and type

[When you need more](more.html) has the rest: several files, several processes, Redis, HTTP. You can ignore it until then.

Next: [Set up](setup.html)
