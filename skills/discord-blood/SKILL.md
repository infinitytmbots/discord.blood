---
name: discord-blood
description: Build, change, test or debug a Discord bot with discord.blood, the Discord library for the Blood language. Use when a task is about a Discord bot in Blood, or touches `discord.cli.run`, `discord.SlashCommand`, `discord.Components`, `discord.Modals`, `discord.Context`, `discord.Fake` or `discord.kit`.
---

# discord.blood

A command is a struct: its fields are the options, its `///` comments are the descriptions, and its `run` function is the handler. A bot with one command runs that command. With more, one enum, `Bot`, lists the commands, buttons, forms and events, and `on_event` hands each to its function. **You can run commands without a token**, so check your work before you say that it's done.

## The loop

```sh
blood check                                # what is wrong with the code and the commands
blood run -- try                           # lists the commands
blood run -- try "/unban who:500"          # uses one, and prints the answer with its buttons, embeds and files
blood test                                 # commands, clicks and forms, against a fake Discord
```

In `try` and in tests, users, roles and channels are ids, and any id exists. `try` can't run a command that reads something from Discord, such as old messages, or one from a menu: write a test for those.

The token belongs to the user. Don't ask for it, print it or write it into a file. `blood run -- check` tests the login, and `blood run` starts the bot. Both read `DISCORD_TOKEN`.

## Look things up

In a project that has the library:

```sh
blood map --sig 'discord.Context.*'        # what a handler can do
blood map --sig 'discord.rest.Client.*'    # all requests, which ctx.api() has
blood map --sig 'discord.*Embed*'          # search by name
blood show --docs discord.MessageOptions   # one thing, with its comments
```

The guides are listed at https://discord.bloodpkgs.org/llms.txt. Blood itself comes with a skill: `share/skill/SKILL.md` in the toolchain.

## A new bot

`blood new mybot`, then replace `package.blood` and run `blood pkg lock`:

```rust
Package {
    name: "mybot"
    entry: "mybot.main"
    deps: [
        Dep {
            name: "discord"
            source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.5.1", path: "discord" }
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

This is all of `main.blood`:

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
    provide { discord.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, c: Since => try c.run(ctx) }
    }
}
```

The bot tells Discord about its commands only with `register`: `.Global`, or `.Guild(id)` for one server. The default is `.No`.

## Buttons, forms and events

Buttons and forms are enums. What one must remember goes into its fields, so it still works after a restart.

```rust
@derive(discord.Components, Copy)
enum Click {
    @discord.Components(permission: .BanMembers)
    Unban { who: discord.UserId },
    Cancel,
}

@derive(discord.Events)
enum Bot { Unban(Unban), Click(Click) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Unban(c) => c.run(ctx)?,
        .Click(c) => c.run(ctx)?,
    }
}
```

```rust
fn Unban.run(c: Unban, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply(discord.MessageOptions {
        content: "Let ${c.who.mention()} come back?"
        components: [.buttons([
            discord.Button.new(.Success, Click.Unban { who: c.who.id }, "Yes"),
            discord.Button.new(.Secondary, Click.Cancel, "Cancel"),
        ])]
    })?
}
```

In `Click.run`, `ctx.update(..)` changes the message with the button. `main` calls `discord.cli.run(discord.Options { register: .Global }) { ctx, event => try on_event(ctx, event) }`.

| For | Write |
|---|---|
| an optional option | `count: u64 = 1`, or `reason: Option<str>`, after the required ones |
| limits | `@discord.SlashCommand(min: 1, max: 10)`, or `max_length: 100`, over an option |
| fixed choices | an enum with `@derive(discord.Choices, Copy)` as the type of the option |
| suggestions while typing | `@discord.SlashCommand(autocomplete)` over the option, `Autocomplete(discord.Autocomplete)` in `Bot`, and `ctx.respond(list)?` |
| subcommands | an enum with `@derive(discord.SlashCommand)` that holds structs: `enum Note { Show(ShowNote), List(ListNotes) }` |
| a form | an enum with `@derive(discord.Modals)`, opened with `ctx.show_modal(Form.Feedback { .. })?` as the first answer |
| messages and joins | variants that are called like the event: `MessageCreate(discord.Message)`, `GuildMemberAdd(discord.Member)`. The user must enable privileged intents in the Developer Portal |
| who may use it | `@discord.SlashCommand(permission: .BanMembers)` or `guild_only` over a command. Discord checks it there, and a server's admins can change it. **Everyone who sees a button can click it**, so give it the same with `@discord.Components(..)`, and a form with `@discord.Modals(..)` |
| an answer when a check doesn't hold | `Blocked(discord.Blocked)` in `Bot` |
| an answer to what can't be read | `Invalid(discord.Invalid)` in `Bot`, such as `.NotAMember(user)`, or `.Outdated(name)` for an old button |
| an ephemeral reply | `ctx.reply("..", ephemeral: true)?` |
| anything on Discord that isn't an answer | `ctx.api()`, such as `ctx.api().create_message(channel, "Hi")?` |
| making something | `ctx.api().create_channel(guild, .{ name: "x" })?`. See `discord.NewChannel`, `NewRole`, `NewThread` and so on |
| changing something | `ctx.api().edit_channel(id, .{ topic: .Set("x") })?`. What is left out stays. `.Clear` removes a value, and what can't be empty takes `.Some(x)`. See `discord.ChannelEdit`, `RoleEdit` and so on |
| a private channel | overwrites for `guild.everyone()`, the member **and the bot**, or it locks itself out: see the cheat sheet |
| waiting for the next message | `ctx.client.wait_for(30_000) { event => .. }`. It blocks one of 32 handlers, so use buttons or forms for anything many users do at once |
| what the bot keeps | nothing, unless the options say so, such as `cache: [.Messages]`. `ctx.before()` is then the state before a change |
| music and other audio | the package `discord.voice`: see [the guide](https://discord.bloodpkgs.org/guides/voice.html) before you write any of it, because it needs a dependency with `allow_ffi: true`, the library libdave, and `discord.voice.run() { .. }` in `main`. Then `discord.voice.join(ctx.client, guild, channel)?`, `play(guild, discord.voice.Audio.open("song.opus")?)?`, `wait(guild)`, `stop(guild)` and `leave(guild)`. It plays only Opus: convert with `ffmpeg -i song.mp3 -c:a libopus song.opus`. The queue is the bot's own: copy from `examples/jukebox`. Tests provide `discord.voice.Calls.Fake` |
| a server the bot was added to | `GuildCreate(discord.GuildCreate)` with `is_new` |

## Ready-made parts

The library itself has no cooldowns, confirmations, pages, role checks, `/help` or texts for errors, so don't look for them there and don't write your own. They are in the package `discord.kit`:

| Need | Part |
|---|---|
| refuse something with a reason, from any function | `fail .Refused("I don't have that song.")` |
| answer when something fails | the `catch` below, with `discord.kit.tell` |
| a cooldown | `discord.kit.cooldown(ctx, "daily", seconds: 86_400)?`, or `seconds: 5, per: .Channel` or `.Guild` |
| ask before doing something | `discord.kit.ask(ctx, "Ban ${c.who.mention()}?", "Ban", Click.Ban { who: c.who.id })?`, and `discord.kit.once(ctx)?` as the first line for the click |
| before a ban, kick, timeout or role change | `discord.kit.check_rank(ctx, who)?`, where `who` is a `discord.UserId`. Answer first, with `once` or `ctx.defer_reply()?` |
| a list that is too long for a message | `discord.kit.Page.of(list, number)`, which has ten items a page, or `Page.of(list, number, 5)`. A message holds 2000 characters. Then `page.buttons() { n => Click.Help { page: n } }`, and `discord.kit.show(ctx, ..)?` for both the command and the click |
| a `/help` | `discord.kit.help(discord.commands<Bot>())`, which is a list of lines for `Page.of` |

Add it to `deps`:

```rust
Dep {
    name: "discord.kit"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.5.1", path: "kit" }
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
```

A part fails when something isn't allowed. Functions that use one have `fails { discord.Error, discord.kit.Error }`, also the one with your `match`, here `handle`. `main` calls `on_event`, which says why:

```rust
fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    handle(ctx, event) catch {
        discord.kit.Error.Refused(text) => discord.kit.tell(ctx, text)?,
        discord.kit.Error.Cooldown { until } => {
            discord.kit.tell(ctx, "Try again ${discord.time_mention(until, .Relative)}.")?
        },
        discord.kit.Error.UserTooLow => discord.kit.tell(ctx, "You need a higher role than they have.")?,
        discord.kit.Error.BotTooLow => discord.kit.tell(ctx, "I need a higher role than they have.")?,
        discord.kit.Error.ClickedAlready => return,
        e => {
            discord.kit.tell(ctx, "That didn't work.") ?? ()
            fail e
        },
    }
}
```

A whole bot with all of them is `examples/moderation`. [The guide](https://discord.bloodpkgs.org/guides/kit.html) shows each part.

## Tests

```rust
test "/since answers with a date" {
    provide { discord.Live } {
        let fake = discord.Fake.new()?
        defer fake.close()
        assert fake.run("/since who:500") { ctx, c: Since => try c.run(ctx) }? is .Handled
        assert fake.reply().content.starts_with("user500 joined Discord on <t:")
    }
}
```

- `fake.reply()` is the last answer, with its `content`, `embeds`, `components`, `files` and `ephemeral`.
- With a `Bot`, write `{ ctx, event => try on_event(ctx, event) }`. `fake.handle(fake.click(Click.Cancel)) { .. }` clicks, and `fake.handle(fake.submit(Form.Feedback { .. })) { .. }` sends a form.
- The user has no permissions by default. Call `fake.allow([.BanMembers])` before a command that needs them.
- Always check the result, such as `is .Handled`. A command that fails doesn't fail the test.
- If the bot reads from Discord, give the answer: `fake.api().reply("GET /users/@me", .Json(r#"{"id":"1","username":"mybot"}"#))`.
- `discord.kit.check_rank` reads the server, the member and the bot. In the fake, the person has the id 500 and the bot 1, so this lets them act on user 9:

```rust
fake.api().reply("GET /guilds/200", .Json(r#"{"id":"200","owner_id":"500","roles":[{"id":"21","position":2}]}"#))
fake.api().reply("GET /guilds/200/members/9", .Json(r#"{"user":{"id":"9"},"roles":[]}"#))
fake.api().reply("GET /guilds/200/members/1", .Json(r#"{"user":{"id":"1"},"roles":["21"]}"#))
```

- For `discord.kit.once`, a second click on the same button in one test is a double click, and does nothing.

## Common mistakes

- Every command and option needs a `///` comment, except commands in menus.
- Discord waits 3 seconds for the first answer. Call `ctx.defer_reply()?` before slow work or several requests. For an ephemeral answer, it's `ctx.defer_reply(ephemeral: true)?`.
- If the function fails, the reason goes to standard error, and the user gets no response. To send one, use the `catch` under [Ready-made parts](#ready-made-parts).
- `permission` doesn't compare roles. Before a bot bans or edits a member, call `discord.kit.check_rank`.
- The bot needs permissions of its own, and a role above those it manages. Say which to choose under **Installation** in the Developer Portal.
- The bot also gets its own messages: leave out those with `message.author.bot`.
- Several events are handled at once, so a service of the bot must be a `shareable service`.
- A closure can't be inside the one for `discord.cli.run`. Move the work into a function.
- When you rename a variant of a button enum, keep `@discord.Components(name: "old")`, or buttons in old messages stop working.
- A `match` without `_` over one of Discord's enums needs the arm `.Other(_)`.
