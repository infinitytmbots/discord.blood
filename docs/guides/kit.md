---
title: Ready-made parts
seo_title: Cooldowns, confirmations, pages and /help for Discord bots in Blood
description: "Cooldowns, confirmations, role checks, pages, a /help and answers to errors for Discord bots in Blood, with discord.kit."
parent: When you need more
nav_order: 3
---

# Ready-made parts

The package `discord.kit` has parts that many bots need, and that the library leaves out because every bot wants them a little different. It is optional. At the end of this page, `/daily` has a cooldown, `/ban` asks first and compares roles, and `/help` has pages.

| You need | Use |
|---|---|
| to refuse something, from any function | `fail .Refused("I don't have that song.")` |
| to answer when something goes wrong | [one `catch`](#say-why) with `discord.kit.tell` |
| a cooldown | `discord.kit.cooldown(ctx, "daily", seconds: 86_400)?` |
| to ask before doing something | `discord.kit.ask(..)?`, and `discord.kit.once(ctx)?` for the click |
| to compare roles before a ban, kick or timeout | `discord.kit.check_rank(ctx, who)?` |
| a long list with ◀ and ▶ | `discord.kit.Page.of(list, number)` and `discord.kit.show(ctx, ..)?` |
| a `/help` | `discord.kit.help(discord.commands<Bot>())` |

## Set up

Add the package to `deps` in your [`package.blood`](setup.html#2-make-a-project), and run `blood pkg lock`:

```rust
Dep {
    name: "discord.kit"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.5.1", path: "kit" }
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
```

## Say why

The parts don't answer anyone. They fail, and one function around yours says why, in your words:

```rust
/// Everything that the bot says when something isn't done.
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

- `handle` is the function with your `match`. `main` still calls `on_event`.
- The compiler refuses this if you leave out one of the errors.
- The last arm is for everything unexpected, such as a missing permission. The user gets an answer, and `fail e` keeps the error in the log.
- `tell` answers privately where Discord allows it, also if the bot has answered already.

Functions that use a part, or refuse something themselves, have `discord.kit.Error` in `fails`.

## Cooldowns

```rust
fn Daily.run(_: Daily, ctx: discord.Context) needs { discord.Io } fails { discord.Error, discord.kit.Error } {
    discord.kit.cooldown(ctx, "daily", seconds: 86_400)?
    ctx.reply("Here are your 100 points.")?
}
```

Each user has their own. `per: .Channel` or `per: .Guild` after `seconds` makes everyone there share it. Commands with the same name, here `"daily"`, share one too.

Cooldowns are in the memory of the bot, so a restart ends them. With [Redis](scaling.html), they stay, and hold for all processes. If a bot gives something away once a day, keep the time in [your database](database.html) instead, together with what you gave.

## Ask first, and compare roles

```rust
fn Ban.run(c: Ban, ctx: discord.Context) needs { discord.Io } fails { discord.Error, discord.kit.Error } {
    if c.who.bot { fail .Refused("I don't ban other bots.") }
    discord.kit.ask(ctx, "Ban ${c.who.mention()}?", "Ban", Click.Ban { who: c.who.id })?
}

@derive(discord.Components, Copy)
enum Click {
    @discord.Components(permission: .BanMembers)
    Ban { who: discord.UserId },
    Help { page: u64 },
}

/// Someone clicked on "Ban".
fn ban(ctx: discord.Context, who: discord.UserId) needs { discord.Io } fails { discord.Error, discord.kit.Error } {
    discord.kit.once(ctx)?
    discord.kit.check_rank(ctx, who)?
    ctx.api().ban_member(ctx.guild_id()?, who)?
    ctx.update("${discord.user_mention(who)} is banned.")?
}
```

- Only the person who used the command sees the question. To cancel, they use Discord's "Dismiss message".
- `once` takes the button away and lets only the first click through.
- `check_rank` fails unless both the person and the bot have a higher role than the member. Discord checks this only for the bot. It asks Discord a few times, so answer first: `once` does that, and otherwise `ctx.defer_reply()?`.

## Pages and /help

```rust
fn show_help(ctx: discord.Context, number: u64) needs { discord.Io } fails { discord.Error } {
    let page = discord.kit.Page.of(discord.kit.help(discord.commands<Bot>()), number)
    discord.kit.show(ctx, discord.MessageOptions {
        content: std.text.join(page.items, "\n")
        components: page.buttons() { n => Click.Help { page: n } }
        ephemeral: true
    })?
}
```

Call it for the command and for the button:

```rust
.Help(_) => show_help(ctx, 1)?,
.Click(.Ban { who }) => ban(ctx, who)?,
.Click(.Help { page }) => show_help(ctx, page)?,
```

- This works for any list. A page has ten items, or as many as you say: `Page.of(list, number, 5)`. `page.number` and `page.total` are there for a text such as "Page 2 of 7".
- `show` answers a command, and changes the message for a click.
- The number of the page is in the button, so old buttons work after a restart.
- `help` lists every command and subcommand, also those that not everyone may use: a server's admins can change that, so the bot doesn't know.

## Tests

In a [test](testing.html), a second click on the same button is a double click, and `once` stops it. `check_rank` reads the server and its members, so give it answers. The person in the fake has the id 500, and the bot 1:

```rust
fake.api().reply("GET /guilds/200", .Json(r#"{"id":"200","owner_id":"500","roles":[{"id":"21","position":2}]}"#))
fake.api().reply("GET /guilds/200/members/9", .Json(r#"{"user":{"id":"9"},"roles":[]}"#))
fake.api().reply("GET /guilds/200/members/1", .Json(r#"{"user":{"id":"1"},"roles":["21"]}"#))
```

## Change a part

Each part is one short file in [`kit`](https://github.com/infinitytmbots/discord.blood/tree/main/kit), and uses only what your bot can use, too. If you want a second button, another arrow or several uses per minute, copy the file into your bot and change it.

[All of it](../docs/discord-kit.html) · [A bot that uses it](examples.html)

Next: [A moderation bot](examples.html)
