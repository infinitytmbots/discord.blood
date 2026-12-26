---
title: Several files
description: "Split the slash commands of a Discord bot in Blood over several files."
parent: When you need more
nav_order: 1
---

# Several files

When `main.blood` gets long, give each topic a file of its own. A command is a struct with its function, so you can move both together.

If every variant calls `c.run(ctx)?`, generate `Bot` and `on_event` together. From the repository root:

```sh
blood run routes.main -- --output examples/scaled/routes.blood scaled Ping Echo
blood run routes.main -- --check examples/scaled/routes.blood scaled Ping Echo
blood run scaled.main -- try ping
```

After the optional file flag and path, give the namespace followed by the command types in order.
Qualified names like `club.music.Play club.games.Quiz` need public types and public `run` methods.
Each final name must be unique. Blood checks handler signatures when you compile the bot.

Omit `--output` and its path to preview the code. Use a separate file: `--output` replaces it.
Regenerate when the list changes. Use `--check` to detect stale output without writing anything.
The bot has no runtime dependency on the generator.

For a shared check, a fallback or additional services, write the match yourself, as below.

**`music.blood`**:

```rust
namespace club.music

/// Plays a song
@derive(discord.SlashCommand)
pub struct Play {
    /// Which song
    song: str,
}

pub fn Play.run(c: Play, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("Now playing: ${c.song}")?
}

/// Stops the music
@derive(discord.SlashCommand, Copy)
pub struct Stop {}

pub fn Stop.run(_: Stop, ctx: discord.Context) needs { discord.Io } fails { discord.Error } { ctx.reply("Silence.")? }
```

**`main.blood`** puts them together. `games.blood` isn't shown here, and looks like `music.blood`:

```rust
namespace club

@derive(discord.Events)
enum Bot {
    Play(club.music.Play),
    Stop(club.music.Stop),
    Quiz(club.games.Quiz),
    Other(discord.CommandData),
}

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    if ctx.command() is .Some(name) && !is_open(ctx, name)? {
        return ctx.reply("`/$name` is only in our own server for now.")?
    }
    match event {
        .Play(c) => c.run(ctx)?,
        .Stop(c) => c.run(ctx)?,
        .Quiz(c) => c.run(ctx)?,
        .Other(data) => ctx.reply("Nobody has told me yet what /${data.name} does.")?,
    }
}

/// Runs before every command.
fn is_open(ctx: discord.Context, name: str) -> bool fails { discord.Error } {
    let is_new = name == "quiz"
    !is_new || ctx.interaction()?.guild_id == .Some(discord.GuildId.new(200))
}

pub fn main() -> u8 {
    provide { discord.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, event => try on_event(ctx, event) }
    }
}
```

- The `namespace` is the name of your package, and then that of the file.
- `pub` lets other files use the command.
- Two commands can't have the same name. If they do, the bot stops when it starts, and says which.
- If `Bot` gets too long, a file can have an enum with `@derive(discord.Events)` of its own. `Bot` then has one variant that holds it.

## Something before every command

`on_event` sees every event first, so rules of your own can go there. In the example, `is_open` lets `/quiz` run only in one server. `ctx.command()` is the command as typed, such as `note show`, or `.None` if the event isn't a command.

## Commands that come while the bot runs

A bot can make commands while it runs, with `ctx.api().create_guild_command(..)`. They aren't in your enum, so `Other(discord.CommandData)` takes them. Put it after your own commands. `data.get_string("name")` and the like read the options.

Next: [Registering and translating](registering.html)
