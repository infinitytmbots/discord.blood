---
title: 2. Options
description: "Options for Discord slash commands in Blood: text, numbers, choices, limits, subcommands and suggestions."
nav_order: 3
---

# Options

At the end of this page, your bot takes orders: `/order drink:Tea count:2 note:with milk`.

Put this into `main.blood`, in place of `Slash` and `on_command`. `main` stays as it is.

```rust
@derive(discord.Commands)
enum Slash {
    /// Orders something to drink
    Order {
        /// What you want
        drink: Drink,
        /// How many
        @discord.Commands(min: 1, max: 10)
        count: u64,
        /// Anything special?
        @discord.Commands(max_length: 100)
        note: Option<str>,
    },
}

@derive(discord.Choices, Copy)
enum Drink { Coffee, Tea, @discord.Choices(name: "Hot chocolate") Chocolate }

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Order { drink, count, note } => {
            let name = match drink { .Coffee => "coffee", .Tea => "tea", .Chocolate => "hot chocolate" }
            ctx.reply("$count x $name, ${note ?? "nothing special"}")?
        },
    }
}
```

Try it: `blood run -- try /order drink:Tea count:2`

- Each field of `Order` is an option. Its type decides what people can fill in.
- `Option<str>` means that people can leave it out. `??` says what to use then. These options come last.
- `min`, `max` and `max_length` are limits. Discord doesn't let people send anything else.
- `Drink` is a list to pick from. `name` is for when people should read something other than the variant's name.

If something is wrong, such as a missing comment, Blood says so when you build the bot, with the name of the command and option.

## All types

| Type | What people fill in |
|---|---|
| `str` | Text. Limits: `min_length`, `max_length` |
| `i64`, `u64`, `f64` | A number. Limits: `min`, `max`. A `u64` is a whole number from 0. |
| `bool` | True or false |
| `discord.User` | Anyone |
| `discord.Member` | Someone in the server, with their roles |
| `discord.Role` | A role |
| `discord.Channel` | A channel. `channels` offers only some kinds. |
| `discord.Mentionable` | A user or a role |
| `discord.Attachment` | A file. `file_types: "image .pdf"` offers only some. |
| an enum with `@derive(discord.Choices)` | One of up to 25 choices |

To name several kinds of channel, put `|` between them:

```rust
@discord.Commands(channels: "GuildText | PublicThread")
channel: Option<discord.Channel>,
```

The command's name is the variant's name in lower case, so `RollDice` is `/roll_dice`. `@discord.Commands(name: "roll")` changes it.

## Subcommands

A variant that holds another enum becomes a command with subcommands. These are `/note show` and `/note list`:

```rust
@derive(discord.Commands)
enum Slash {
    /// Notes of this server
    Note(Note),
}

@derive(discord.Commands)
enum Note {
    /// Shows a note
    Show {
        /// Its name
        name: str,
    },
    /// Lists all notes
    List,
}

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Note(.Show { name }) => ctx.reply("This is the note $name.")?,
        .Note(.List) => ctx.reply("There are no notes yet.")?,
    }
}
```

An enum inside `Note` would be a group, as in `/note admin delete`. Discord allows nothing deeper.

## Suggestions while typing

With `autocomplete`, Discord asks the bot for suggestions while someone types. The bot checks the command and subcommand permissions, owner and server restrictions before answering. Typing doesn't start a cooldown.

Put the command and the request for suggestions in one enum. In `main`, use `discord.run { ctx, action => try on_action(ctx, action) }`.

```rust
@derive(discord.Commands)
enum Slash {
    /// Shows the weather
    Weather {
        /// Which city
        @discord.Commands(autocomplete)
        city: str,
    },
}

@derive(discord.Events)
enum Action { Command(Slash), Autocomplete(discord.Autocomplete) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    match action {
        .Command(.Weather { city }) => ctx.reply("It is sunny in $city.")?,
        .Autocomplete(typing) => ctx.respond(cities(typing.text))?,
    }
}

/// The cities that start with what someone has typed.
fn cities(start: str) -> Vec<str> { [city.clone() for city in ["Berlin", "Bern", "Kochi"] if city.starts_with(start)] }
```

People can still send something that you didn't suggest.

## Commands in menus

A command can also be in the menu that opens with a right click on a user or message. It has one field, for what was clicked, and needs no comment:

```rust
@discord.Commands(menu: .User, name: "Show avatar")
Avatar { user: discord.User },
```

For messages, write `menu: .Message` and `message: discord.Message`.

[Everything `@discord.Commands` can say](reference/discord.html#commandsattrs)

Next: [Replies](messages.html)
