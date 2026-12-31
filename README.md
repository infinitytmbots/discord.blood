[![discord.blood: the agent-first library for modern Discord bots](docs/assets/banner.png)](https://discord.bloodpkgs.org/)

[![Current version](https://img.shields.io/github/v/tag/infinitytmbots/discord.blood?label=current&color=dc1f3a&labelColor=131211)](https://github.com/infinitytmbots/discord.blood/releases)

**discord.blood** is a library for writing Discord bots in [Blood](https://blood-lang.org/), a programming language. A command is a struct: its fields are the options, and the function below it is the handler. The compiler reports mistakes that Discord would refuse, such as a missing description, and you can try commands without a token. So an agent that writes your bot can check its own work.

From the makers of [Discortics](https://discortics.com/), a Discord bot in more than 90,000 servers.

Tell your agent:

```text
Build a Discord bot with https://github.com/infinitytmbots/discord.blood and read its skill.
```

[Guide](https://discord.bloodpkgs.org/guides/) · [Cheat sheet](https://discord.bloodpkgs.org/guides/cheat-sheet.html) · [Benchmarks](#benchmarks) · [Something doesn't work](https://discord.bloodpkgs.org/guides/troubleshooting.html) · [Docs](https://discord.bloodpkgs.org/docs/) · [Coming from discord.js, discord.py or poise](https://discord.bloodpkgs.org/guides/coming-from.html)

> [!WARNING]
> **Not for production yet.** Blood is early pre-alpha, and nobody has audited its cryptography, nor its bindings to AWS-LC, which encrypts the connection to Discord. Use a test bot.
>
> Each release is tried on the real Discord before it comes out, with commands, buttons, menus, forms, replies, voice and the REST API. More than 850 tests run without it. See [what has been tested](https://discord.bloodpkgs.org/guides/security-and-limits.html#limits).

![Code on the left, Discord on the right. A doc comment, a struct and its field become the command /hello with its description and its option, and the bot answers "Hello, ada!"](docs/assets/demo.gif)

## Your first bot

A complete bot with one command, `/since`, which shows when an account was created.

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

`Since` is the command, and `Since.run` its handler. The `///` comments are the descriptions that Discord shows. The setup guide explains [what each line means](https://discord.bloodpkgs.org/guides/setup.html#what-the-code-means).

## Run it

You need Blood 0.0.28. The [setup guide](https://discord.bloodpkgs.org/guides/setup.html) shows how to install it.

**1. Make a project.** Run `blood new mybot`, and put the code above into `mybot/main.blood`. Then replace `mybot/package.blood` with this:

```rust
Package {
    name: "mybot"
    entry: "mybot.main"
    toolchain: "0.0.28"
    deps: [
        Dep {
            name: "discord"
            source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.7.0", path: "discord" }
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

**2. Try it without Discord.** You need no account for this.

```sh
cd mybot
blood pkg lock
blood run -- try /since who:500
```

```text
user500 joined Discord on <t:1420070400:D>
```

In Discord, `<t:..>` shows up as a date in the reader's language.

**3. Put it on Discord.** Create an app in the [Developer Portal](https://discord.com/developers/applications). Under **Installation**, add the scope `bot` for **Guild Install**, then open the install link and add the bot to your server. Copy the token from the **Bot** page. It is the bot's password, so keep it out of your code. The first line asks for it without showing it:

```sh
read -rs DISCORD_TOKEN && export DISCORD_TOKEN
blood run -- check
blood run
```

`check` tests the login and changes nothing. After `blood run`, type `/since` in your server. If you don't see it, restart the Discord app.

## Benchmarks

We sent simulated Discord traffic to the same bot written with each library.
Events per second and CPU time are medians of three runs at full speed with 10,000 servers and default settings.
RAM is the whole bot's memory after connecting to 90,000 servers and keeping them with their channels and roles (one run).

<!-- benchmarks:start -->

| Library | Language | Events/s (10k) | CPU/event (10k) | RAM, servers kept (90k) |
|---|---|---:|---:|---:|
| **discord.blood** | Blood | 1,008,000 | 3.9 µs | 1,142 MB |
| Twilight 0.18 | Rust | 805,000 | 4.0 µs | 6,536 MB |
| Discordeno 21.0.0 | JavaScript | 229,000 | 4.4 µs | 2,133 MB |
| Serenity 0.12.5 | Rust | 131,000 | 20.8 µs | 3,644 MB |
| Discord.Net 3.20.2 | C# | 58,000 | 36.4 µs | 6,966 MB |
| discord.js 14.29.0 | JavaScript | 51,000 | 24.5 µs | 5,541 MB |
| D++ 10.1.7 | C++ | 28,000 | 51.5 µs | 1,780 MB |

<!-- benchmarks:end -->

The JavaScript bots used one core. The others could use four. Libraries differ in what they cache and which events they deliver.

[Interactive charts](https://discord.bloodpkgs.org/guides/benchmarks.html) · [Full results and caveats](benchmarks/results/results.md) · [Run the benchmarks](benchmarks/README.md)

## Next steps

| | |
|---|---|
| [Commands](https://discord.bloodpkgs.org/guides/commands.html) | Options, choices, limits, subcommands, suggestions while typing |
| [Replies](https://discord.bloodpkgs.org/guides/messages.html) | Embeds, private answers, slow commands, files |
| [Channels, roles and messages](https://discord.bloodpkgs.org/guides/actions.html) | Everything besides answering |
| [Buttons and menus](https://discord.bloodpkgs.org/guides/components.html), [forms](https://discord.bloodpkgs.org/guides/forms.html) | Interactive messages and modals |
| [Permissions and errors](https://discord.bloodpkgs.org/guides/errors.html) | Who may do what, and what happens when something fails |
| [Messages and other events](https://discord.bloodpkgs.org/guides/events.html) | React to more than commands |
| [Voice](https://discord.bloodpkgs.org/guides/voice.html) | Play and receive audio in voice channels |
| [A database](https://discord.bloodpkgs.org/guides/database.html), [tests](https://discord.bloodpkgs.org/guides/testing.html), [a server](https://discord.bloodpkgs.org/guides/hosting.html) | Remember things, and stay online |

The [examples](examples) folder has whole bots, such as one for [moderation](https://discord.bloodpkgs.org/guides/examples.html).

The package `discord.kit` has [ready-made parts](https://discord.bloodpkgs.org/guides/kit.html): buttons and forms that remember something, cooldowns, questions with a button, role checks, pages, a `/help`, and answers when something fails.

For bigger bots, there are pages about [several files](https://discord.bloodpkgs.org/guides/modules.html), [several processes](https://discord.bloodpkgs.org/guides/scaling.html), [messages between them through Redis](https://discord.bloodpkgs.org/guides/brokers.html), [commands over HTTP](https://discord.bloodpkgs.org/guides/http-interactions.html), and [the HTTP API or the gateway alone](https://discord.bloodpkgs.org/guides/parts.html).

For games and desktop programs, `discord.rpc` shows on the user's profile what they are doing: see [Rich Presence](https://discord.bloodpkgs.org/guides/rpc.html).

## About

The library plays and receives audio in voice channels, as Opus packets. Decoding them is up to the bot. Discord requires end-to-end encryption for calls (DAVE), and `discord.voice` does it with [libdave](https://github.com/discord/libdave), Discord's official library. Its keys come from [MLS](https://www.rfc-editor.org/rfc/rfc9420), an open standard, and [Trail of Bits audited](https://discord.bloodpkgs.org/guides/security-and-limits.html#voice) its design and code in 2024. [Security and limits](https://discord.bloodpkgs.org/guides/security-and-limits.html) says what it checks for you and what has been tested. Vulnerabilities are [reported privately](SECURITY.md).

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Moving from older versions](https://discord.bloodpkgs.org/guides/migrating.html) · [Issues](https://github.com/infinitytmbots/discord.blood/issues) · [MIT license](LICENSE)

discord.blood operates solely on a non-profit basis. The license lets you use it for anything, also commercially. Independent of Discord and the Blood team.

## Cross-platform distribution for standalone bots

Ship standalone binaries verified with [BloodVessel](https://github.com/z99wE/BloodVessel): `bloodvessel digest bot-bin` → `sha256:…`, `bloodvessel verify bot-bin sha256:… <size>` before publishing releases; content-addressed store + re-hash on read for CI artifacts. Install: `npm i -g bloodvessel`.
