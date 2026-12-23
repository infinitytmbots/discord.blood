---
title: Get started
description: "Install the Discord bot library for the Blood programming language, and write a bot that answers a slash command."
nav_order: 1
permalink: /
---

# discord

Run a Discord bot in [Blood](https://blood-lang.org) and give it a `/ping` command in one test server.

{: .warning }
> **Not for production yet.** [Blood 0.0.20](https://blood-lang.org/) uses unaudited TLS and cryptography. Use a dedicated test bot. See [Security and limits](security-and-limits.html).

## Create a bot on Discord

1. Create an app in the [Developer Portal](https://discord.com/developers/applications).
2. On its **Bot** page, copy the token into your secret manager.
3. Under **Installation**, add the `bot` scope, and open the link to invite the bot to your server.

## Install

### Run the included bot

From the repository root, set `DISCORD_TOKEN` to your bot token and `DISCORD_GUILD_ID` to the ID of your test server. The example needs no privileged intents.

```sh
blood pkg lock
blood test examples/ping
blood run ping.main -- register
blood run ping.main
```

Run `/ping` in the test server. The bot replies `Pong!`. The `register` step creates or updates only that server’s `/ping` command. On later starts, run just `blood run ping.main`.

### Start a separate project

The standalone manifest below requires the public `v0.1.0` tag. Until it is published, use the checkout above.

Put this in your `package.blood`, then run `blood pkg lock`. The `caps` and `grants` let the bot use the network.

```rust
Package {
    name: "app"
    entry: "app.main"
    deps: [
        Dep {
            name: "discord"
            source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.1.0", path: "discord" }
            caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler]
        }
    ]
    grants: [
        Grant { via: ["discord", "discord.gateway"], caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { via: ["discord", "discord.rest"], caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { via: ["discord", "discord.store"], caps: [.Clock] }
        Grant { via: ["discord", "http"], caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { via: ["discord", "http", "schedule"], caps: [.Clock] }
        Grant { via: ["discord", "http", "tls"], caps: [.Fs] }
        Grant { via: ["discord", "http", "tls.io"], caps: [.Fs, .Net] }
    ]
}
```

## First program

```rust
namespace app

pub fn main() -> u8 {
    provide { discord.Live } {
        let token = std.Redacted.new(std.sys.Env.var("DISCORD_TOKEN") ?? "")
        let mode = std.sys.Env.arg(0)
        let result = match mode {
            .None => try start(token),
            .Some("register") => try register(token),
            _ => {
                std.sys.Stdio.eprintln("Use no argument to run the bot or register to install /ping in a test server.")
                return 1
            },
        }
        if result is .Err(e) {
            std.sys.Stdio.eprintln("$e")
            return 1
        }
        0
    }
}

fn start(token: std.Redacted<str>) needs { discord.Io, std.sys.Stdio } fails { discord.model.Error } {
    let client = discord.Client.new(token, discord.ClientOptions {})?
    defer client.close()
    client.run { event =>
        if (try handle(client, event)) is .Err(e) { std.sys.Stdio.eprintln("$e") }
    }?
}

fn handle(client: discord.Client, event: discord.model.Event) needs { discord.Io } fails { discord.model.Error } {
    if event is .InteractionCreate(i) && i.data is .Command(cmd) && cmd.kind is .ChatInput && cmd.name == "ping" {
        let _ = client.reply(i, "Pong!")?
    }
}

fn register(token: std.Redacted<str>) needs { discord.Io, std.sys.Env } fails { discord.model.Error } {
    let id = std.sys.Env.var("DISCORD_GUILD_ID") ?? ""
    let guild = discord.model.GuildId.from_str(id) catch {
        std.Malformed { .. } => fail .Config("Set DISCORD_GUILD_ID to your test server's ID."),
    }
    let client = discord.Client.new(token, discord.ClientOptions {})?
    defer client.close()
    register_ping(client, guild)?
}

fn register_ping(client: discord.Client, guild: discord.model.GuildId) needs { discord.Io } fails { discord.model.Error } {
    let _ = client.rest().create_guild_command(client.application_id()?, guild, discord.model.Command.new("ping", "Replies with Pong!"))?
}
```

Set `DISCORD_TOKEN` in the environment and `DISCORD_GUILD_ID` to a test server ID. Run `blood run app.main -- register` once to create or update just `/ping` in that server. Start the bot with `blood run app.main`. Normal startup never modifies commands. Keep the token out of shell history and source control.

## Four things to know

- Functions that use the client declare `needs { discord.Io }`.
- Data types live in `discord.model`. Inside a `match` you rarely need their names: write `.MessageCreate(m)`.
- Without the right [intents](messages.html#intents), events or message texts don't arrive.
- A client must be closed. Forgetting is a compile error, and `defer client.close()` takes care of it.

## Where next

- [Messages](messages.html): send, reply, edit, react, embeds and files
- [Commands](commands.html): slash commands, buttons, menus and modals
- [Errors](errors.html)
- [Testing](testing.html): test your bot without Discord
- [Scaling](scaling.html): shards, many tasks, many processes, and the cache
- [Interactions over HTTP](http-interactions.html): commands without a gateway connection
- [The parts](parts.html): only the HTTP API, or only the gateway
- [Security and limits](security-and-limits.html): read this before you deploy
- [Reference](reference/): every public function and type
