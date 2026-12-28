---
title: discord.kit
description: "Reference for discord.kit in Blood: ready-made parts: cooldowns, questions, role checks, pages, a /help, and answers to errors."
nav_order: 8
nav_exclude: true
version: 0.5.1
search_exclude: true
sitemap: false
canonical_url: https://discord.bloodpkgs.org/docs/discord-kit.html
---

<!-- Kept by tools/api from 0.5.1. -->

{% include old_version.html %}

{% raw %}

# discord.kit


Ready-made parts: cooldowns, questions, role checks, pages, a /help, and answers to errors.

**Contents:** [`ask`](#fn-ask), [`once`](#fn-once), [`Per`](#per), [`Cooldown`](#cooldown), [`cooldown`](#fn-cooldown), [`Error`](#error), [`tell`](#fn-tell), [`help`](#fn-help), [`Page`](#page), [`show`](#fn-show), [`check_rank`](#fn-check_rank)
{: .contents }

<h2 id="fn-ask">ask</h2>

```rust
pub fn ask<I: discord.CustomId>(ctx: discord.Context, question: str, button: str, then: I) needs { discord.Io } fails { discord.Error }
```

Asks the person with a red button, which only they see. `then` is what a click means:

```rust
discord.kit.ask(ctx, "Ban ${c.who.mention()}?", "Ban", Click.Ban { who: c.who.id })?
```

Discord puts "Dismiss message" below it, so it needs no button to cancel. Call [`once`](#fn-once) first in the function for
the click. Give the variant the same `permission` as the command, because roles can change before the click.

Only commands, clicks and forms can be answered like this. After a public `discord.Context.defer_reply` and for
messages it fails, because everyone would see the question.

<h2 id="fn-once">once</h2>

```rust
pub fn once(ctx: discord.Context) needs { discord.Io } fails { discord.Error, Error }
```

Lets a click do its work only once. It takes the buttons off the message, and fails with
`Error.ClickedAlready` if somebody was faster, also in another process:

```rust
fn pay(ctx: discord.Context, points: u64) needs { discord.Io, Points } fails { discord.Error, discord.kit.Error } {
    discord.kit.once(ctx)?
    Points.take(ctx.user()?.id, points)
    ctx.update("Paid.")?
}
```

This is the first answer to the click, so you have 15 minutes for the rest. End it with
`discord.Context.update`, which changes the question to its result.

<h2 id="per">Per</h2>

```rust
pub enum Per {
    /// Each user has their own, which holds in all servers.
    User,
    /// Everyone in the channel.
    Channel,
    /// Everyone in the server. This fails in direct messages, so put `guild_only` on the command.
    Guild,
}
```

Who shares a cooldown.

<h2 id="cooldown">Cooldown</h2>

```rust
pub struct Cooldown { pub seconds: u64, pub per: Per = .User }
```

How long a [`cooldown`](#fn-cooldown) is, and for whom.

<h2 id="fn-cooldown">cooldown</h2>

```rust
pub fn cooldown(ctx: discord.Context, name: str, options: Cooldown) needs { discord.store.Store, std.sys.Clock } fails { discord.Error, Error }
```

Starts a cooldown, or fails with `Error.Cooldown` while it lasts:

```rust
discord.kit.cooldown(ctx, "daily", seconds: 86_400)?
discord.kit.cooldown(ctx, "search", seconds: 5, per: .Channel)?
```

Commands with the same `name` share a cooldown. Call this after the checks that can refuse the command, or people
wait for something they didn't get.

It is kept in the bot's `discord.store.Store`. With `discord.redis`, all processes share it. In memory, it is
gone after a restart, so a bot that gives something away once a day should keep the time in its database.

<h2 id="error">Error</h2>

```rust
pub enum Error {
    /// A reason in the bot's own words: `fail .Refused("I don't have that song.")`.
    Refused(str),
    /// See cooldown. `until` is when it ends.
    Cooldown { until: std.time.Timestamp },
    /// See check_rank. The person needs a higher role than the other one has.
    UserTooLow,
    /// See check_rank. The bot needs a higher role than the other one has.
    BotTooLow,
    /// See once. Usually there is nothing to say, because the first click does the work.
    ClickedAlready,
}
```

Why the bot doesn't do something. Your functions fail with `.Refused`, and the other parts of the kit with the
rest. The kit has no words for them: the bot catches them in one place, and says what it wants.

```rust
fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    handle(ctx, event) catch {
        discord.kit.Error.Refused(text) => discord.kit.tell(ctx, text)?,
        discord.kit.Error.Cooldown { until } => {
            discord.kit.tell(ctx, "Try again ${discord.time_mention(until, .Relative)}.")?
        },
        discord.kit.Error.UserTooLow => discord.kit.tell(ctx, "You need a higher role than they have.")?,
        discord.kit.Error.BotTooLow => discord.kit.tell(ctx, "I need a higher role than they have.")?,
        discord.kit.Error.ClickedAlready => (),
        e => {
            discord.kit.tell(ctx, "That didn't work.") ?? ()
            fail e
        },
    }
}
```

The compiler refuses a `catch` that leaves one out. `fail e` keeps other errors in the log.

<h2 id="fn-tell">tell</h2>

```rust
pub fn tell(ctx: discord.Context, text: str) needs { discord.Io } fails { discord.Error }
```

Tells the person something, whatever the bot has answered so far.

Only they see it, except after a public `discord.Context.defer_reply` and as the reply to a message, where
Discord has no private answer. After a form, while someone is typing an option, and for events that nobody
waits for, nobody can be told, so this does nothing.

<h2 id="fn-help">help</h2>

```rust
pub fn help(commands: [discord.Command]) -> Vec<str>
```

One line for each command and subcommand that people can type, such as `` `/note show` Shows a note ``. Use it with
[`Page`](#page) for a `/help`, because long lists don't fit into one message:

```rust
let page = discord.kit.Page.of(discord.kit.help(discord.commands<Bot>()), number)
```

It has all commands, also those that need a permission: a server's admins can change who may use them, so the bot
doesn't know. Leave some out by filtering the list of commands first.

<h2 id="page">Page</h2>

```rust
pub struct Page<T> {
    /// What is on this page. Empty only if the whole list is.
    pub items: Vec<T>,
    /// Counts from 1.
    pub number: u64,
    /// How many pages there are, at least 1.
    pub total: u64,
}
```

A part of a list. The number of the page goes into the buttons, so they still work after a restart, and the list
is read again for each page:

```rust
fn show_songs(ctx: discord.Context, number: u64) needs { discord.Io, Songs } fails { discord.Error } {
    let page = discord.kit.Page.of(Songs.all(), number)
    discord.kit.show(ctx, discord.MessageOptions {
        content: "${std.text.join(page.items, "\n")}\nPage ${page.number} of ${page.total}"
        components: page.buttons() { n => Click.Songs { page: n } }
    })?
}
```

Call that function with 1 for the command, and for `Click.Songs { page }` with `page`.

<h3 id="page-of">Page.of</h3>

```rust
pub fn Page.of<T: std.Clone>(all: [T], number: u64, size: u64 = 10) -> Page<T>
```

Page `number` of a list, with up to `size` items. If the list has become shorter and the page is gone, this is the
last one. Mind Discord's limit of 2000 characters when you choose the size.

<h3 id="page-buttons">Page.buttons</h3>

```rust
pub fn Page.buttons<T, I: discord.CustomId>(p: Page<T>, id: u64 -> I) -> Vec<discord.Component>
```

A row with ◀ and ▶, or nothing if there is only one page. `id` says which button leads to a page.

Everyone who sees them can click them. If the list is only for one person, send it with `ephemeral`.

<h2 id="fn-show">show</h2>

```rust
pub fn show(ctx: discord.Context, message: discord.MessageOptions) needs { discord.Io } fails { discord.Error }
```

Answers a command or form with a message. For a click or a pick in a menu, it changes the message with the button
or menu instead, and replaces everything on it. So one function can show the first page and the ones after it.

<h2 id="fn-check_rank">check_rank</h2>

```rust
pub fn check_rank(ctx: discord.Context, target: discord.UserId) needs { discord.Io } fails { discord.Error, Error }
```

Fails with `Error.UserTooLow` or `Error.BotTooLow` unless both the person and the bot have a higher role than
`target`. Call it before the bot bans, kicks, mutes or edits a member:

```rust
discord.kit.check_rank(ctx, who)?
ctx.api().ban_member(ctx.guild_id()?, who)?
```

Discord compares roles only for the bot, so without this, moderators could use the bot against each other. It
doesn't look at permissions: `permission` on the command or button does.

The owner is above everyone. Nobody is above themselves. Someone who isn't in the server is below everyone, so that
they can be banned.

This asks Discord up to four times, so answer first, with `discord.Context.defer_reply` or [`once`](#fn-once).

{% endraw %}
