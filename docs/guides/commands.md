---
title: 2. Commands
seo_title: Slash commands in Blood
description: "Slash commands for Discord bots in Blood: options, choices, limits, subcommands, suggestions and menu commands."
nav_order: 3
redirect_from: /commands.html
---

# Commands

At the end of this page, your bot has a second command, `/order`, with a choice, a number and a note.

## Options

Put this into `main.blood`, under `Since.run`:

```rust
/// Orders something to drink
@derive(discord.SlashCommand)
struct Order {
    /// What you want
    drink: Drink,
    /// How many
    @discord.SlashCommand(min: 1, max: 10)
    count: u64 = 1,
    /// Anything special?
    @discord.SlashCommand(max_length: 100)
    note: Option<str>,
}

@derive(discord.Choices, Copy)
enum Drink { Coffee, Tea, @discord.Choices(name: "Hot chocolate") Chocolate }

fn Order.run(c: Order, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    let name = match c.drink { .Coffee => "coffee", .Tea => "tea", .Chocolate => "hot chocolate" }
    ctx.reply("${c.count} x $name, ${c.note ?? "nothing special"}")?
}
```

- `drink` has fixed choices, one for each variant of the enum. `name` changes the label. `Copy` makes the enum a value type that is copied implicitly.
- `count` is optional and defaults to 1. A default has to fit `min` and `max`.
- `note` is optional, too: `Option<str>` is `.None` if it isn't given, and `??` supplies a fallback.
- `min`, `max` and `max_length` are validated by the Discord client.
- Required options come before optional ones.

## A second command

With two commands, list them in an enum, and pick the right function in `on_event`:

```rust
@derive(discord.Events)
enum Bot { Since(Since), Order(Order) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Since(c) => c.run(ctx)?,
        .Order(c) => c.run(ctx)?,
    }
}
```

Then let `main` call `on_event`:

```rust
pub fn main() -> u8 {
    provide { discord.Live, tls.awslc.Sys, tls.awslc.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, event => try on_event(ctx, event) }
    }
}
```

Try it:

```sh
blood run -- try /order drink:Tea count:2
```

```text
2 x tea, nothing special
```

A command exists if it is in `Bot`, and `match` must have a line for each, or the program doesn't compile. Nothing warns you about a command that isn't in `Bot`, but `blood run -- try` lists those that are. **Most of the next pages leave this part out.** Add their commands to `Bot` and `on_event` in the same way.

## Types of options

| Type | Value |
|---|---|
| `str` | Text. Limits: `min_length`, `max_length` |
| `i64`, `u64` | A whole number. A `u64` can't be negative. Limits: `min`, `max` |
| `f64` | A number with decimals. Limits: `min`, `max`, which are whole numbers |
| `bool` | True or false |
| `discord.User` | Any user, also outside the server |
| `discord.Member` | A member of the server, with roles and nickname |
| `discord.Role` | A role |
| `discord.Channel` | A channel. `channels` limits the kinds |
| `discord.Mentionable` | A user or a role |
| `discord.Attachment` | A file. `file_types: "image .pdf"` limits the kinds |
| an enum with `@derive(discord.Choices)` | One of up to 25 choices |

To allow several kinds of channel, put `|` between them:

```rust
@discord.SlashCommand(channels: "GuildText | PublicThread")
channel: Option<discord.Channel>,
```

The command is called like the struct, in lower case: `RollDice` is `/roll_dice`. To choose another name, write `@discord.SlashCommand(name: "roll")` over the struct.

## Subcommands

An enum that holds commands is a command with subcommands. This makes `/note show` and `/note list`:

```rust
/// Notes of this server
@derive(discord.SlashCommand)
@discord.SlashCommand(guild_only)
enum Note { Show(ShowNote), List(ListNotes) }

/// Shows a note
@derive(discord.SlashCommand)
struct ShowNote {
    /// Its name
    name: str,
}

fn ShowNote.run(c: ShowNote, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("This is the note ${c.name}.")?
}

/// Lists all notes
@derive(discord.SlashCommand, Copy)
struct ListNotes {}

fn ListNotes.run(_: ListNotes, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("There are no notes yet.")?
}

@derive(discord.Events)
enum Bot { Note(Note) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Note(.Show(c)) => c.run(ctx)?,
        .Note(.List(c)) => c.run(ctx)?,
    }
}
```

`_` stands for a value that you don't use, here a command without options.

`guild_only` means that the command works only in servers, not in direct messages. What is over `Note` holds for all its subcommands. Another enum inside `Note` makes a group, as in `/note admin delete`. Discord allows nothing deeper.

## Suggestions while typing

For a list that is longer than 25 or changes, mark a text option with `autocomplete`. Discord then sends an autocomplete interaction while the user types, which needs its own variant in `Bot`:

```rust
/// Shows the weather
@derive(discord.SlashCommand)
struct Weather {
    /// Which city
    @discord.SlashCommand(autocomplete)
    city: str,
}

fn Weather.run(c: Weather, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("It is sunny in ${c.city}.")?
}

@derive(discord.Events)
enum Bot { Weather(Weather), Autocomplete(discord.Autocomplete) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Weather(c) => c.run(ctx)?,
        .Autocomplete(typing) => ctx.respond(cities(typing.text))?,
    }
}

/// The cities that start with what someone has typed.
fn cities(start: str) -> Vec<str> { [city.clone() for city in ["Berlin", "Bern", "Kochi"] if city.starts_with(start)] }
```

`typing.text` is what is there so far, and `typing.option` the name of the option. Discord takes up to 25 suggestions.

Suggestions aren't enforced: validate `c.city` in `run`.

## Commands in menus

A command can also appear in the menu that opens with a right click on a user or a message, under **Apps**. It has one field, for what was clicked, and no comments:

```rust
@derive(discord.SlashCommand)
@discord.SlashCommand(menu: .User, name: "Show avatar")
struct Avatar { user: discord.User }
```

For messages, write `menu: .Message` and `message: discord.Message`. `try` lists these commands, but can't use them.

[Everything `@discord.SlashCommand` can say](../docs/discord.html#slashcommandattrs)

Next: [Replies](messages.html)
