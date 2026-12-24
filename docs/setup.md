---
title: 1. Set up
description: "Install Blood, create a Discord app, and run your first bot. No knowledge of Blood needed."
nav_order: 2
---

# Set up

At the end of this page, your bot answers `/since` in your own server.

## 1. Install Blood

[Blood](https://blood-lang.org/) is the language the bot is written in. You also need the C compiler Clang, version 16 or newer.

**macOS** (15 or newer, Apple silicon) **and Linux** (x86-64 or arm64):

```sh
xcode-select --install       # only on macOS
sudo apt install clang curl  # only on Debian and Ubuntu
curl -fsSLO https://raw.githubusercontent.com/anomalyco/blood/v0.0.21/tools/install/install.sh
sh install.sh --version 0.0.21
export PATH="$HOME/.blood/bin:$PATH"
blood --version
```

The last line should print `blood 0.0.21`. Add the `export` line to `~/.zshrc` or `~/.bashrc`, so that new terminals find Blood, too.

**Windows**: Blood has an experimental version for Windows. See [its instructions](https://github.com/anomalyco/blood#install).

We have run this library on macOS. Its tests also run on Ubuntu when the code changes. We haven't tried it on Windows.

## 2. Make a project

```sh
blood new mybot
cd mybot
```

This makes a folder with a few files. Two of them matter.

**`main.blood`** is the bot. Replace what is in it:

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

**`package.blood`** says what the bot is built from. Replace what is in it:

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

`caps` and `grants` list what the library and the parts inside it may use, such as the network (`.Net`). Blood asks for this, so that no library can do something behind your back. You won't have to touch it again.

Then let Blood download the library. This writes `package.lock`, which pins the exact versions.

```sh
blood pkg lock
```

## 3. Try it without Discord

```sh
blood run -- try /since who:500
```

You should see:

```text
user500 joined Discord on <t:1420070400:D>
```

There is no user 500. `try` makes one up, so that you can test commands before the bot is on Discord. It can't look up real things, such as old messages. Discord shows `<t:..>` as a date in the reader's language. `blood run -- try` lists all commands.

## 4. Create the app on Discord

1. Open the [Developer Portal](https://discord.com/developers/applications) and click **New Application**.
2. Under **Installation**, find **Default Install Settings** for **Guild Install**, and add the scope `bot`. A *guild* is Discord's word for a server.
3. Copy the **Install Link** on that page, open it, and add the bot to a server of yours.
4. On the **Bot** page, click **Reset Token** and copy the token.

**The token is the bot's password.** Whoever has it controls your bot. Never put it in your code, a chat or a screenshot. If it gets out, click **Reset Token** again.

## 5. Start the bot

Tell the terminal the token. These commands wait for you to paste it, and don't show it.

macOS and Linux:

```sh
read -rs DISCORD_TOKEN && export DISCORD_TOKEN
```

Windows, in PowerShell 7:

```powershell
$env:DISCORD_TOKEN = Read-Host "Token" -MaskInput
```

Check that everything fits together. This changes nothing on Discord:

```sh
blood run -- check
```

```text
The token is right: this is mybot.
Not registered yet, or changed: since. This happens when the bot starts.
Connected. The bot is in one server.
```

Start it:

```sh
blood run
```

It prints `registered: since`. Go to your server, type `/since`, and pick someone. If the command doesn't show up, restart the Discord app.

The bot runs until you press Ctrl+C. The token is forgotten when you close the terminal.

## What the code means

- `enum Slash` lists the commands. `Since` becomes `/since`. `@derive(discord.Commands)` turns the list into something Discord understands.
- `who: discord.User` is an *option*, something people fill in. Discord shows a list of users for it.
- The `///` comments are what people read in Discord. Without them, the bot doesn't compile.
- `on_command` is called when someone uses a command. `ctx` is short for context: who did what, and the way to answer. `match` picks the command, and Blood checks that you have thought of all of them.
- `needs { discord.Io }` says that the function talks to Discord. `fails { discord.Error }` says that this can go wrong. `?` means: if this went wrong, stop here and pass the error on.
- `main` is where the program starts. `provide { discord.Live }` gives it the real Discord. In [tests](testing.html), a pretend one takes its place.

Next: [Options](commands.html)
