# discord

**A Discord bot library for Blood.**

[Documentation](https://infinitytmbots.github.io/discord.blood/) · [Get started](#get-started) · [Examples](#examples) · [Sharding](#sharding) · [Security](#security) · [Limits](#limits) · [Changelog](CHANGELOG.md)

> [!WARNING]
> **Not for production yet.** [Blood 0.0.20](https://blood-lang.org/) uses unaudited TLS and cryptography. Use a dedicated test bot. See [Limits](#limits).

Use `discord.Client` to receive gateway events and reply to interactions. For scripts that only need the HTTP API, use `discord.rest.Client`.

- **Typed APIs.** Commands, components, polls, forums, webhooks, OAuth2 and more. Use raw events or requests for unsupported routes.
- **Interactions.** Use `reply` for messages, commands and button clicks. Use `wait_for` to collect the next matching event.
- **Stays connected.** It tracks heartbeat acknowledgments and tries to resume after disconnects. Events can be missed or repeated.
- **Rate limits.** The client learns buckets and respects retry delays within its wait budget.
- **Retries.** Message nonces reduce duplicates. Check `is_outcome_unknown()` before repeating a write.
- **Sharding.** One process can run all recommended shards. Use Redis to split them across processes or send events to workers.
- **Easy to test.** [`discord.Fake`](#test-without-discord) stands in for Discord, so tests need no network and no token.

## Get started

Create an app in the [Developer Portal](https://discord.com/developers/applications), copy the token from its **Bot** page into your secret manager. Under **Installation**, add the `bot` scope and open the link to invite it.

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

Save the manifest as `package.blood` and the program as `main.blood`. Run `blood pkg lock`.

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

The capabilities are those of Blood's own `http` package. This library itself reads no files and starts no programs.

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

## Examples

Functions that use the client declare `needs { discord.Io }`.

### Commands with options

```rust
fn commands() -> Vec<discord.model.Command> {
    [
        discord.model.Command.new("roll", "Rolls a die")
            .with_option(discord.model.CommandOption.new(.Integer, "sides", "How many sides").required()),
        discord.model.Command.new("ban", "Bans someone")
            .with_option(discord.model.CommandOption.new(.User, "who", "User to ban"))
            .with_option(discord.model.CommandOption.new(.String, "user_id", "User ID if they are outside the server"))
            .with_default_member_permissions([.BanMembers]),
    ]
}

fn on_command(client: discord.Client, i: discord.model.Interaction, c: discord.model.CommandData) needs { discord.Io } fails { discord.model.Error } {
    match c.name {
        "roll" => {
            let sides = std.num.max(c.get_integer("sides") ?? 6, 1)
            let _ = client.reply(i, "You rolled ${std.sys.Clock.now().to_i64() % sides + 1}")?
        },
        "ban" => {
            let guild = i.guild_id ?? return
            client.defer_reply(i, true)?
            let target: Option<discord.model.UserId> = match (c.get("who"), c.get_string("user_id")) {
                (.Some(.User(id)), .None) => .Some(id),
                (.None, .Some(text)) => (try discord.model.UserId.from_str(text)).ok(),
                _ => .None,
            }
            let .Some(id) = target else {
                let _ = client.edit_reply(i, "Choose one user or enter one valid user ID.")?
                return
            }
            if !client.can_ban_member(i, id)? {
                let _ = client.edit_reply(i, "Check both Ban Members permissions and role positions.")?
                return
            }
            client.rest().ban_member(guild, id, 0, "Requested by ${i.user.id}")?
            let _ = client.edit_reply(i, "User banned.")?
        },
        _ => (),
    }
}
```

Use `client.rest().create_guild_command(client.application_id()?, guild, command)?` to add or update one command. `set_guild_commands` **replaces the whole guild list**. `set_commands` replaces the global list. Run these during deployment only.

Choose `who` for a member or enter `user_id` for someone outside the server. Register the updated `/ban` command to expose both options. The handler checks the caller’s and bot’s current permissions, then requires both to outrank a current member. Only a [confirmed Unknown Member](https://docs.discord.com/developers/topics/opcodes-and-status-codes#json-json-error-codes) skips the target role check. Other lookup errors abort the action.

### Embeds, buttons and private replies

```rust
fn ask(client: discord.Client, i: discord.model.Interaction) needs { discord.Io } fails { discord.model.Error } {
    let _ = client.reply(i, discord.model.MessageOptions {
        embeds: [discord.model.Embed.new().with_title("Delete everything?").with_color(0xC4162F)],
        components: [.buttons([discord.model.Button.new(.Danger, "yes", "Delete"), discord.model.Button.new(.Secondary, "no", "Keep")])],
        ephemeral: true,
    })?
}

fn on_click(client: discord.Client, i: discord.model.Interaction, c: discord.model.ComponentData) needs { discord.Io } fails { discord.model.Error } {
    let text = if c.custom_id == "yes" { "Deleted." } else { "Kept." }
    client.update(i, discord.model.MessageEdit { content: .Some(text), embeds: .Some([]), components: .Some([]) })?
}
```

### Work that takes longer

Discord wants an answer within three seconds. Say "thinking…" first, and you have 15 minutes.

```rust
fn report(client: discord.Client, i: discord.model.Interaction) needs { discord.Io } fails { discord.model.Error } {
    client.defer_reply(i)?
    let text = "a long report"
    let _ = client.edit_reply(i, discord.model.MessageEdit { files: [discord.model.File.new("report.txt", std.bytes.of_str(text))] })?
}
```

### Tell errors apart

```rust
fn clean_up(client: discord.Client, message: discord.model.Message) -> str needs { discord.Io } {
    match (try client.delete(message)) {
        .Ok(_) => "deleted",
        .Err(e) if e.is_not_found() => "already gone",
        .Err(e) if e.is_missing_permissions() => "I'm not allowed to do that",
        .Err(e) => "failed: $e",
    }
}
```

Before you repeat something that must not happen twice, ask `e.is_outcome_unknown()`. It is true when the request may have worked although it failed.

### Test without Discord

```rust
test "ping" {
    provide { discord.Live } {
        let fake = discord.Fake.new(discord.ClientOptions {}, true)?
        defer fake.close()
        handle(fake.client(), fake.message("!ping"))?
        handle(fake.client(), fake.command("ping"))?
        assert fake.sent().len() == 1 && fake.sent()[0].body.contains("Pong!")
    }
}
```

Your code gets a real client, with its rate limits, retries and reconnects. [Testing](https://infinitytmbots.github.io/discord.blood/testing.html) shows how to script answers and break connections.

## Sharding

A **shard** is one connection to Discord that gets the events of some of your servers. Discord wants one for every 2500 servers at most.

You don't have to do anything: the client asks Discord how many shards it recommends and runs them all, logging them in at the pace Discord allows. Below about 1000 servers that is one.

When one process isn't enough, start several and give each a part of the shards:

```rust
fn part_two() -> discord.ClientOptions {
    discord.ClientOptions { intents: [.Guilds], shards: .Range { first: 8, count: 8, total: 16 } }
}
```

These processes must agree on who logs in next and how many requests they send together. For that they need a store that they share. The `discord.redis` package has one:

```rust
provide { discord.Host, discord.redis.Live("redis://localhost:6379") } { .. }
```

[Scaling](https://infinitytmbots.github.io/discord.blood/scaling.html) has the details. It also shows how to handle events with several tasks, or in worker processes that can restart while the connection stays.

## Packages

Most bots only need `discord`. Each part can also be installed by itself, with its folder as `path`.

| Package | Folder | |
|---|---|---|
| `discord` | `discord` | the client that most bots use |
| `discord.model` | `model` | messages, embeds, commands, events and permissions, without I/O |
| `discord.rest` | `rest` | the HTTP API: rate limits, retries, uploads |
| `discord.gateway` | `gateway` | one shard at a time: login, heartbeats, resuming |
| `discord.store` | `store` | what a bot remembers, in memory |
| `discord.redis` | `redis` | the same in Redis, for several processes, and events for workers |

## Security

- **Keep the token in a secret manager.** Pass it through the environment. Formatting an event prints its name. Raw payloads, application errors and test request records can contain credentials or personal data.
- **It only goes to Discord**, or to a proxy that you set. Certificates are always checked, plain-text connections are refused unless you allow them for the proxy, and an address for resuming that isn't Discord's is ignored.
- **Messages ping users only.** `@everyone` and roles in a text stay quiet unless you pass `allowed_mentions: .all()`, because the text may come from someone else.
- **Coordinate logins.** Shards sharing a store reserve a start against Discord’s reported budget. A resume uses no new start.
- **Coordinate outbound traffic.** Bots using the same public IP should share a store and `rest.egress` value. The default pause threshold is 9,000 invalid requests. Other applications, in-flight requests and store failures can affect that count.
- **Check current permissions and role positions.** Command defaults can be overridden. Use `client.can_ban_member(i, target)?` before a member ban. Recheck sensitive actions with REST even when the cache has data.
- **Verify HTTP requests.** Check the signature over the original bytes and the timestamp with `Verifier.verify_at`. Deduplicate interaction IDs before side effects.
- **Redis must be private.** Whoever can write to it controls your bots. Whoever can read it sees what the cache has, and with workers everything that Discord sends.

Please report vulnerabilities [privately](https://github.com/infinitytmbots/discord.blood/security/advisories/new).

## Limits

- **Live testing.** On Blood 0.0.20, the ping example connected to Discord, registered a server command and answered two `/ping` interactions. Session resume and recovery after a disconnect have only been tested with simulated connections.
- **No voice.** The bot can't join voice channels, but it gets the events about them.
- **IPv4 only.** Blood's `http` package refuses IPv6 addresses.
- **Coverage is partial.** The Social SDK and Slack and GitHub webhook formats are examples of gaps. Use `client.rest().request(..)` for unwrapped JSON routes.
- **The number of shards is fixed while the bot runs.** To change it, restart. Discord tells you with a refused login when there are too few.
- **Validation is optional.** Call `command.validate()?`, `message_options.validate()?` or `component.validate()?` for common local checks. Discord still checks the complete payload.
- Inside `client.run { .. }` Blood allows no other closure. Call a function of your own, as in the examples.

## Finding the API

Start with the [task guide](docs/parts.md) or the [combined reference for agents](docs/llms-full.txt). The slash-only [starter](examples/ping/main.blood) runs without a privileged intent or a separate worker.

## Coming from discord.js

| discord.js | This library |
|---|---|
| `new Client({ intents })`, `client.login(token)` | `discord.Client.new(token, options)?`, `client.run { event => .. }?` |
| `client.on(Events.MessageCreate, ..)` | `match event { .MessageCreate(m) => .. }` |
| `message.reply("hi")`, `interaction.reply("hi")` | `client.reply(message, "hi")?`, `client.reply(interaction, "hi")?` |
| `deferReply`, `editReply`, `followUp`, `showModal`, `respond` | `defer_reply`, `edit_reply`, `follow_up`, `show_modal`, `respond` |
| `interaction.options.getString("x")` | `command.get_string("x")` |
| `new EmbedBuilder().setTitle("T")` | `discord.model.Embed.new().with_title("T")` |
| `client.guilds.fetch(id)`, `guild.members.fetch()` | `client.guild(id)?`, from the cache if possible, and `client.fetch_members(id)?` |
| `message.awaitMessageComponent({ filter, time })` | `client.wait_for(time) { event => .. }` |
| `createMessageCollector`, `createReactionCollector` | `client.collector()`, then `next(timeout) { event => .. }` |
| `makeCache`, `Partials` | the option `cache`. What isn't cached is asked for, or arrives as ids |
| `guild.channels.create(..)`, `guild.scheduledEvents` and other managers | methods of `client.rest()`, such as `create_channel(guild, ..)?` |
| `new WebhookClient({ url })` | `discord.model.parse_webhook_url(url)?`, `client.rest().execute_webhook(..)?` |
| `Collection` | Blood's own `Map` and `Vec` |
| `ShardingManager` | built in: see [Sharding](#sharding) |

## Issues and license

Bug reports and ideas are welcome in [issues](https://github.com/infinitytmbots/discord.blood/issues). This is an independent project, not made by the Blood team or Discord.

discord is [MIT licensed](LICENSE).
