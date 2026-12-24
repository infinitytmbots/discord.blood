---
title: Several files
description: "Split the slash commands of a Discord bot in Blood over several files."
parent: When you need more
nav_order: 1
---

# Several files

When the list of commands gets long, give each topic a file of its own, with its own enum and function.

**`music.blood`**:

```rust
namespace club.music

@derive(discord.Commands)
pub enum Command {
    /// Plays a song
    Play {
        /// Which song
        song: str,
    },
    /// Stops the music
    Stop,
}

pub fn on_command(ctx: discord.Context, command: Command) needs { discord.Io } fails { discord.Error } {
    match command {
        .Play { song } => ctx.reply("Now playing: $song")?,
        .Stop => ctx.reply("Silence.")?,
    }
}
```

`games.blood` looks the same. **`main.blood`** puts them together:

```rust
namespace club

@derive(discord.Commands)
enum Slash {
    @discord.Commands(flatten)
    Music(club.music.Command),
    @discord.Commands(flatten)
    Games(club.games.Command),
}

@derive(discord.Events)
enum Action { Command(Slash), Other(discord.CommandData) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    if ctx.command() is .Some(name) { check(ctx, name)? }
    match action {
        .Command(.Music(command)) => club.music.on_command(ctx, command)?,
        .Command(.Games(command)) => club.games.on_command(ctx, command)?,
        .Other(data) => ctx.reply("Nobody has told me yet what /${data.name} does.")?,
    }
}

/// Runs before every command.
fn check(ctx: discord.Context, name: str) fails { discord.Error } {
    let is_new = name == "quiz"
    if is_new && ctx.guild_id()? != discord.GuildId.new(200) { fail .Refused("`/$name` is only in our own server for now.") }
}

pub fn main() -> u8 {
    provide { discord.Live } {
        discord.run { ctx, action => try on_action(ctx, action) }
    }
}
```

- `flatten` adds the commands of the other enum as they are. Without it, they would be subcommands: `/music play`.
- If two files have a command with the same name, the bot doesn't compile, and the message names both.
- Buttons and forms work the same way: give `Action` one variant for each enum.

## Something before every command

`check` in the example runs before every command and can say no. `ctx.command()` is the command as people type it, such as `note show`. Use it for rules of your own.

## Commands that aren't in an enum

A bot can add commands while it runs, for one server, with `ctx.client.rest().create_guild_command(..)`. `Other(discord.CommandData)` gets those. Put it after your enums. `data.get_string("name")` and the like read the options.

When the bot starts, it leaves such commands alone.

Next: [Registering and translating](registering.html)
