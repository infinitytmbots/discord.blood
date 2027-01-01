---
title: 1. Set up
seo_title: Set up your first Discord bot in Blood
description: "Install Blood, create a Discord app, and run your first bot. No knowledge of Blood needed."
nav_order: 2
redirect_from: /setup.html
---

# Set up

At the end of this page, your bot answers `/since` in your own server.

## 1. Install Blood

[Blood](https://blood-lang.org/) is the language the bot is written in. It needs the C compiler Clang: version 18 or newer, or 17 or newer from Apple.

**macOS** (15 or newer, Apple silicon) **and Linux** (x86-64 or arm64):

```sh
xcode-select --install       # only on macOS
sudo apt install clang curl  # only on Debian 13, Ubuntu 24.04 and newer
curl -fsSLO https://raw.githubusercontent.com/anomalyco/blood/v0.0.30/tools/install/install.sh
sh install.sh --version 0.0.30
export PATH="$HOME/.blood/bin:$PATH"
blood --version
```

The last line should print `blood 0.0.30`. Add the `export` line to `~/.zshrc` or `~/.bashrc`, so that new terminals find Blood, too. On older versions of Debian and Ubuntu, get a newer Clang from [apt.llvm.org](https://apt.llvm.org/).

**Windows**: Blood has an experimental version. See [its instructions](https://github.com/anomalyco/blood#install).

We have run this library on macOS, and its tests also run on Ubuntu. We haven't tried it on Windows.

## 2. Make a project

```sh
blood new mybot
cd mybot
```

**`main.blood`** is the bot. Replace what is in it. The [end of this page](#what-the-code-means) explains it.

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
    provide { discord.Live, tls.awslc.Sys, tls.awslc.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, c: Since => try c.run(ctx) }
    }
}
```

**`package.blood`** says what the bot is built from. Replace what is in it, too:

```rust
Package {
    name: "mybot"
    entry: "mybot.main"
    toolchain: "0.0.30"
    deps: [
        Dep {
            name: "discord"
            source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.7.1", path: "discord" }
            caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
        }
        Dep { name: "tls", source: .Blood, caps: [.Fs] }
        Dep { name: "tls.awslc", source: .Blood, allow_ffi: true, caps: [.Fs, .Random] }
    ]
    grants: [
        Grant { source: .Blood, via: ["discord", "http"], caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { source: .Blood, via: ["discord", "http", "schedule"], caps: [.Clock] }
        Grant { source: .Blood, via: ["discord", "http", "tls.io"], caps: [.Fs, .Net] }
    ]
}
```

`toolchain` is the version of Blood that this version of the library needs. `caps` and `grants` list what the library and the packages inside it may use, such as the network (`.Net`). `allow_ffi` lets `tls.awslc` use C.

Now let Blood download the library. This also writes `package.lock`, which has the exact versions:

```sh
blood pkg lock
```

## 3. Try it without Discord

```sh
blood run -- try /since who:500
```

```text
user500 joined Discord on <t:1420070400:D>
```

`try` runs the handler against a fake Discord, so any id works. In Discord, `<t:..>` shows up as a date in the reader's language.

## 4. Create the app on Discord

1. Open the [Developer Portal](https://discord.com/developers/applications) and click **New Application**.
2. Under **Installation**, find **Default Install Settings**. For **Guild Install**, add the scope `bot`. A *guild* is Discord's word for a server.
3. Under **Permissions**, select what the bot itself is allowed to do. `/since` needs none. A bot that bans people needs **Ban Members**.
4. Copy the **Install Link** on the same page, open it, and add the bot to a server of yours. You need the permission **Manage Server** there.
5. On the **Bot** page, click **Reset Token** and copy the token.

**The token is the bot's password.** Whoever has it controls your bot. Never put it into your code, a chat or a screenshot. If it gets out, click **Reset Token** again: the old one stops working.

## 5. Start the bot

The bot reads the token from the environment variable `DISCORD_TOKEN`. These commands wait for you to paste it, and don't show it. The terminal forgets it when you close it.

macOS and Linux:

```sh
read -rs DISCORD_TOKEN && export DISCORD_TOKEN
```

Windows, in PowerShell 7:

```powershell
$env:DISCORD_TOKEN = Read-Host "Token" -MaskInput
```

Test it. This changes nothing on Discord:

```sh
blood run -- check
```

```text
The token is right: this is mybot.
Not registered yet: since.
They are registered when the bot starts.
Connected. The bot is in one server.
```

*Registering* means telling Discord which commands the bot has. The bot does that when you start it:

```sh
blood run
```

It prints `registered since`. Go to your server, type `/since`, and pick someone. If the command isn't there, restart the Discord app.

The bot runs until you press Ctrl+C.

## What the code means

- `struct Since` is the command `/since`. `@derive(discord.SlashCommand)` makes the compiler write what Discord needs to know about it.
- `who` is an *option*, an argument of the command.
- The `///` comments are the descriptions that Discord shows. They are required: without them, the bot doesn't compile.
- In `Since.run`, `c` holds the parsed options. `ctx`, the context, has the interaction and the methods to respond.
- `needs { discord.Io }` says that the function talks to Discord. `fails { discord.Error }` says that this can go wrong. The `?` after `ctx.reply(..)` means: if it did, stop here and pass the error on.
- `main` is where the program starts. `provide { .. }` says what the bot really uses: `discord.Live` is the real Discord client, and `tls.awslc` encrypts its connections with [AWS-LC](security-and-limits.html#tls). [Tests](testing.html) use a fake Discord.
- `discord.cli.run` calls what is in the last braces for every command. If the command fails, it prints the reason, and the bot goes on.
- `register: .Global` registers the commands for all servers when the bot starts. Without it, the bot registers nothing.

Next: [Commands](commands.html)
