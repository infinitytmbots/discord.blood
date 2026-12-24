# discord

**discord** is a library for writing Discord bots in [Blood](https://blood-lang.org/). You describe your commands with an enum and answer them in one function. The library does the rest.

[Guide](https://infinitytmbots.github.io/discord.blood/) · [Cheat sheet](https://infinitytmbots.github.io/discord.blood/cheat-sheet.html) · [Something doesn't work](https://infinitytmbots.github.io/discord.blood/troubleshooting.html) · [API reference](https://infinitytmbots.github.io/discord.blood/reference/) · [Coming from discord.js, discord.py or poise](https://infinitytmbots.github.io/discord.blood/coming-from.html)

> [!WARNING]
> **Not for production yet.** Blood 0.0.21 uses unaudited TLS and cryptography. Use a test bot. See [what has been tested](https://infinitytmbots.github.io/discord.blood/security-and-limits.html#limits).

## Your first bot

This is all of it. It adds `/since`, which shows since when someone has been on Discord.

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

- `Slash` lists the commands. `Since` becomes `/since`, and `who` is what people fill in. The `///` comments are what they read in Discord.
- `on_command` answers. If you forget a command here, the program doesn't compile.
- `needs { discord.Io }` says that the function talks to Discord, and `fails { discord.Error }` that this can go wrong. The `?` after a call means: if it goes wrong, stop here. The library then tells the person that something went wrong, and prints the reason for you.
- `main` starts the bot. `provide { discord.Live }` connects it to the real Discord. You can copy `main` as it is.

## Run it

You need Blood 0.0.21. The [setup guide](https://infinitytmbots.github.io/discord.blood/setup.html) shows how to install it.

**1. Make a project.** Run `blood new mybot`, and put the code above into `mybot/main.blood`. Replace `mybot/package.blood` with this. It says where the library is, and what it may use, such as the network.

```rust
Package {
    name: "mybot"
    entry: "mybot.main"
    deps: [
        Dep {
            name: "discord"
            source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.2.0", path: "discord" }
            caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
        }
    ]
    grants: [
        Grant { via: ["discord", "http"], caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { via: ["discord", "http", "schedule"], caps: [.Clock] }
        Grant { via: ["discord", "http", "tls"], caps: [.Fs] }
        Grant { via: ["discord", "http", "tls.io"], caps: [.Fs, .Net] }
    ]
}
```

**2. Try it without Discord.** You need no account for this.

```sh
cd mybot
blood pkg lock
blood run -- try /since who:500
```

```text
user500 joined Discord on <t:1420070400:D>
```

Discord shows `<t:..>` as a date in the reader's language.

**3. Put it on Discord.** Create an app in the [Developer Portal](https://discord.com/developers/applications). Under **Installation**, add the `bot` scope and open the link to invite the bot to your server. Copy the token from the **Bot** page. It is the bot's password, so keep it out of your code. This asks for it without showing it:

```sh
read -rs DISCORD_TOKEN && export DISCORD_TOKEN
blood run -- check
blood run
```

`check` tests the login and changes nothing. `blood run` starts the bot. Now type `/since` in your server. If it doesn't show up, restart the Discord app.

## Next steps

Each step is a small addition. What you have written stays.

| | |
|---|---|
| [Options](https://infinitytmbots.github.io/discord.blood/commands.html) | Numbers, choices, limits, subcommands, suggestions while typing |
| [Replies](https://infinitytmbots.github.io/discord.blood/messages.html) | Embeds, private answers, slow commands, files |
| [Buttons and menus](https://infinitytmbots.github.io/discord.blood/components.html), [forms](https://infinitytmbots.github.io/discord.blood/forms.html) | Ask people something |
| [Checks and errors](https://infinitytmbots.github.io/discord.blood/errors.html) | Permissions, cooldowns, saying no |
| [Messages and other events](https://infinitytmbots.github.io/discord.blood/events.html) | React to more than commands |
| [A database](https://infinitytmbots.github.io/discord.blood/database.html), [tests](https://infinitytmbots.github.io/discord.blood/testing.html), [a server](https://infinitytmbots.github.io/discord.blood/hosting.html) | Remember things, and stay online |

The [examples](examples) folder has whole bots, such as one for [moderation](https://infinitytmbots.github.io/discord.blood/examples.html).

## When the bot grows

You don't need any of this at first, and your commands stay the same:

- [Split the commands over several files](https://infinitytmbots.github.io/discord.blood/modules.html)
- [Run in several processes, or behind Redis](https://infinitytmbots.github.io/discord.blood/scaling.html)
- [Receive commands over HTTP](https://infinitytmbots.github.io/discord.blood/http-interactions.html)
- [Use only the HTTP API or the gateway](https://infinitytmbots.github.io/discord.blood/parts.html)

## About

Voice isn't supported. [Security and limits](https://infinitytmbots.github.io/discord.blood/security-and-limits.html) says what the library checks for you and what has been tested. [Report a vulnerability privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

[Changelog](CHANGELOG.md) · [Moving from 0.1.0](https://infinitytmbots.github.io/discord.blood/migrating.html) · [Issues](https://github.com/infinitytmbots/discord.blood/issues) · [MIT license](LICENSE)

Independent of Discord and the Blood team.
