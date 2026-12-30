---
title: discord.kit
description: "Reference for discord.kit in Blood: ready-made parts: buttons and forms from an enum, cooldowns, questions, role checks, pages, a /help, and answers to errors."
nav_order: 10
nav_exclude: true
redirect_from: /reference/discord-kit.html
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord.kit

Guide: [Ready-made parts](../guides/kit.html)

Ready-made parts: buttons and forms from an enum, cooldowns, questions, role checks, pages, a /help, and answers to errors.

**Contents:** [`ask`](#fn-ask), [`once`](#fn-once), [`ComponentsAttrs`](#componentsattrs), [`Components`](#components), [`Clicked`](#clicked), [`InCustomId`](#incustomid), [`Picked`](#picked), [`Per`](#per), [`Cooldown`](#cooldown), [`cooldown`](#fn-cooldown), [`Error`](#error), [`tell`](#fn-tell), [`ModalsAttrs`](#modalsattrs), [`Modals`](#modals), [`InputOptions`](#inputoptions), [`FormInput`](#forminput), [`help`](#fn-help), [`Page`](#page), [`show`](#fn-show), [`check_permission`](#fn-check_permission), [`check_rank`](#fn-check_rank), [`check_role`](#fn-check_role)
{: .contents }

<h2 id="fn-ask">ask</h2>

```rust
pub fn ask<I: discord.CustomId>(ctx: discord.Context, question: str, button: str, then: I) needs { discord.Io } fails { discord.Error }
```

Asks the person with a red button, which only they see. `then` is what a click means:

```rust
discord.kit.ask(ctx, "Ban ${c.who.mention()}?", "Ban", Click.Ban { who: c.who.id })?
```

Discord puts "Dismiss message" below it, so it needs no button to cancel. In the function for the click,
call [`check_permission`](#fn-check_permission) first, because roles can change before the click, and then [`once`](#fn-once).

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

<h2 id="componentsattrs">ComponentsAttrs</h2>

```rust
pub struct ComponentsAttrs {
    /// Who may click it: those who have this permission in the channel.
    pub permission: discord.Permission = .Administrator,
    /// Anyone who sees it may click it. Say this too if your function decides, for example by comparing users.
    pub everyone: bool = false,
    /// What the id starts with, if it isn't the variant's name in lower case. Keep the old name here
    /// when you rename a variant, so that buttons in old messages still work.
    pub name: str = "",
}
```

What `@discord.kit.Components(..)` can say about a variant. Each needs `permission` or `everyone`.

<h2 id="components">Components</h2>

```rust
pub trait Components {
    /// The click. Fails with `std.NotFound` if its id isn't one of the enum's, and with discord.Invalid if it
    /// is, but the rest of the id or what was picked can't be read, as with a button of an older version of the bot.
    /// This checks nobody: see Clicked.
    fn read(data: discord.ComponentData) -> Self fails { std.NotFound, discord.Invalid };
    /// The permission that a click on it needs, or `.None` if everyone may.
    fn permission(x: Self) -> Option<discord.Permission>;
    /// What the variants take, for discord.Events.ids.
    fn ids() -> Vec<str>;
}
```

Makes an enum the bot's buttons and menus. Each variant is one, and its fields are kept in the
`custom_id`, so that a click still means something after a restart, or in another process:

```rust
@derive(discord.kit.Components)
enum Click {
    @discord.kit.Components(permission: .BanMembers)
    ConfirmBan { who: discord.UserId },
    @discord.kit.Components(everyone)
    Cancel,
    @discord.kit.Components(everyone)
    PickRoles { picked: Vec<discord.Role> },
}

discord.Button.new(.Danger, Click.ConfirmBan { who }, "Ban")
```

**Whoever sees a button can click it,** and Discord checks nothing. So each variant says who may, and the compiler
refuses one that doesn't. Your enum of `discord.Events` holds a [`Clicked`](#clicked), as in
`Click(discord.kit.Clicked<Click>)`, which checks it before it gives you the click.

Where a text is wanted, such as in a
`discord.StringSelect`, write `Click.PickRoles { picked: [] }.custom_id()`.

A field can be a `str`, `i64`, `u64`, `bool`, an id such as `discord.UserId`, an enum with
`discord.Choices`, or an `Option` of these. An id has room for 100 characters, and a `:` or `%` in a text takes
three. A `Vec` isn't kept: it is what people picked in a menu.

The id has the fields in their order, as in `confirm_ban:81`. Buttons in old messages keep theirs, so add a
variant instead of giving a field another place or meaning.

Anyone can read what is in the id, so don't put secrets there.

<h2 id="clicked">Clicked</h2>

```rust
pub struct Clicked<T> {}  // private fields
```

A click that isn't checked yet. It goes into your enum of `discord.Events`, and [`Clicked.check`](#clicked-check) gives out
the click if the person may do that:

```rust
@derive(discord.Events)
enum Bot { Ban(Ban), Click(discord.kit.Clicked<Click>) }

.Click(c) => c.check(ctx)?.run(ctx)?,
```

<h3 id="clicked-check">Clicked.check</h3>

```rust
pub fn Clicked.check<T: Components + std.Clone>(c: Clicked<T>, ctx: discord.Context) -> T fails { Error }
```

The click. Fails with `Error.MissingPermission` if the person doesn't have the permission that its variant needs:
see [`Components`](#components) and [`check_permission`](#fn-check_permission).

<h2 id="incustomid">InCustomId</h2>

```rust
pub trait InCustomId {
    /// Without a `:`, which separates the parts.
    fn to_part(x: Self) -> str;
    /// `.None` if `to_part` can't have written this.
    fn from_part(move text: str) -> Option<Self>;
}
```

A type that can be kept in a `custom_id`.

<h2 id="picked">Picked</h2>

```rust
pub trait Picked {
    /// What `values` stand for. `name` is the menu's, for discord.Invalid.Outdated.
    fn picked(name: str, values: Vec<str>, resolved: discord.Resolved) -> Vec<Self> from {} fails { discord.Invalid };
}
```

What people can pick in a menu of a message.

<h2 id="per">Per</h2>

```rust
pub enum Per {
    /// Each user has their own, which holds in all servers.
    User,
    /// Everyone in the channel.
    Channel,
    /// Everyone in the server. This fails in direct messages, so put `guild_only` on the command.
    Guild,
    /// Everyone together. For a limit that belongs to something else, put that into the name.
    Everyone,
}
```

Who shares a cooldown.

<h2 id="cooldown">Cooldown</h2>

```rust
pub struct Cooldown {
    pub seconds: u64,
    pub per: Per = .User,
    /// How often it can be used in that time, from 1 to 100. Each use counts for `seconds` from when it happened.
    pub uses: u64 = 1,
}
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
// Three times in ten minutes, for the whole server.
discord.kit.cooldown(ctx, "feed", seconds: 600, uses: 3, per: .Guild)?
// Each member can get three awards a day, whoever gives them.
discord.kit.cooldown(ctx, "award ${member.id}", seconds: 86_400, uses: 3, per: .Everyone)?
```

Commands with the same `name` share a cooldown. Call this after the checks that can refuse the command, or people
wait for something they didn't get.

It is kept in the bot's `discord.store.Store`. With `discord.redis`, all processes share it, and together they
never allow more than `uses`. In memory, it is gone after a restart, so a bot that gives something away once a day
should keep the time in its database. When all are taken, each of the `uses` costs two questions to the store, so keep
them few.

<h2 id="error">Error</h2>

```rust
pub enum Error {
    /// A reason in the bot's own words: `fail .Refused("I don't have that song.")`.
    Refused(str),
    /// See cooldown. `until` is when it ends.
    Cooldown { until: std.time.Timestamp },
    /// See check_permission. The person doesn't have it.
    MissingPermission(discord.Permission),
    /// See check_rank and check_role. The person's highest role is too low.
    UserTooLow,
    /// See check_rank and check_role. The bot's highest role is too low.
    BotTooLow,
    /// See check_role. Nobody can give this role to anyone, or take it away.
    RoleNotGivable,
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
        discord.kit.Error.MissingPermission(_) => discord.kit.tell(ctx, "You aren't allowed to do that.")?,
        discord.kit.Error.UserTooLow => discord.kit.tell(ctx, "You need a higher role for that.")?,
        discord.kit.Error.BotTooLow => discord.kit.tell(ctx, "I need a higher role for that.")?,
        discord.kit.Error.RoleNotGivable => discord.kit.tell(ctx, "Nobody can give or take that role.")?,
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

<h2 id="modalsattrs">ModalsAttrs</h2>

```rust
pub struct ModalsAttrs {
    /// What the id starts with, if it isn't the variant's name in lower case.
    pub name: str = "",
    /// What is over the form, if it isn't the comment. At most 45 characters.
    pub title: str = "",

    /// Keeps the field in the form's `custom_id` instead of asking for it. The person can read it.
    pub state: bool = false,
    /// What is over the input, if it isn't the comment. At most 45 characters.
    pub label: str = "",
    /// Smaller text under the label.
    pub description: str = "",
    /// Shown until something is filled in.
    pub placeholder: str = "",
    /// Several lines of text instead of one.
    pub paragraph: bool = false,
    pub min_length: i64 = 0,
    pub max_length: i64 = 0,
    /// How many to pick or upload, for a `Vec`.
    pub min: i64 = 0,
    pub max: i64 = 0,
    /// Something must be picked, though the field is an `Option` or a `Vec`.
    pub required: bool = false,
    /// Which kinds of channel to offer, such as `"GuildText | GuildVoice"`.
    pub channels: str = "",
    /// Which files to offer: `image`, `video`, `audio` or endings, as in `"image .pdf"`.
    pub file_types: str = "",
}
```

What `@discord.kit.Modals(..)` can say about a form, on its variant, or about an input, on its field.

<h2 id="modals">Modals</h2>

```rust
pub trait Modals {
    /// The form that was sent. Fails with `std.NotFound` if its id isn't one of the enum's.
    fn read(data: discord.ModalData) -> Self fails { std.NotFound, discord.Invalid };
}
```

Makes an enum the bot's forms. Each variant is one, and its fields are the inputs:

```rust
@derive(discord.kit.Modals)
enum Form {
    /// Report someone
    Report {
        @discord.kit.Modals(state)
        who: discord.UserId,
        /// What happened?
        @discord.kit.Modals(paragraph, max_length: 500)
        what: str,
    },
}

ctx.show_modal(Form.Report { who, what: "" })?
```

The form opens with the values you give it, and comes back as the same variant with what the person
wrote. An input is a `str`, a `bool` for a checkbox, an enum with `discord.Choices` for a menu, or a
`discord.User`, `discord.Member`, `discord.Role`, `discord.Channel`, `discord.Mentionable` or
`discord.Attachment` in an `Option` or `Vec`. Discord allows five.

<h2 id="inputoptions">InputOptions</h2>

```rust
pub struct InputOptions {
    pub custom_id: str,
    pub required: bool = false,
    pub placeholder: str = "",
    pub paragraph: bool = false,
    pub min_length: Option<u64> = .None,
    pub max_length: Option<u64> = .None,
    pub min_values: u64 = 0,
    pub max_values: u64 = 1,
    pub channel_types: Vec<discord.ChannelType> = [],
    pub file_types: Vec<str> = [],
}
```

What the attributes of an input say.

<h2 id="forminput">FormInput</h2>

```rust
pub trait FormInput {
    fn input(now: Vec<Self>, options: InputOptions) -> discord.Component;
    fn sent(data: discord.ModalData, custom_id: str) -> Vec<Self> fails { discord.Invalid };
}
```

A type that a form can ask for. It always handles a list, which has one value at most unless the
field is a `Vec`.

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

<h2 id="fn-check_permission">check_permission</h2>

```rust
pub fn check_permission(ctx: discord.Context, permission: discord.Permission) fails { Error }
```

Fails with `Error.MissingPermission` unless the person has `permission` in the channel. Call it first in the
function for a subcommand, button, menu or form:

```rust
discord.kit.check_permission(ctx, .BanMembers)?
ctx.api().unban_member(ctx.guild_id()?, who)?
```

Discord checks permissions only for a whole command, with `permission` in `discord.SlashCommandAttrs`. Everyone
who sees a button can click it, and everyone who may use a command can use all of its subcommands. The suggestions
while someone types need the check, too, if they show what isn't for everyone.

Administrators have every permission. In direct messages nobody has any, and a message or another event doesn't say,
so there it always fails. This asks Discord nothing.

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
doesn't look at permissions: `permission` on the command and [`check_permission`](#fn-check_permission) do.

The owner is above everyone. Nobody is above themselves. Someone who isn't in the server is below everyone, so that
they can be banned.

This asks Discord up to four times, so answer first, with `discord.Context.defer_reply` or [`once`](#fn-once).

<h2 id="fn-check_role">check_role</h2>

```rust
pub fn check_role(ctx: discord.Context, role: discord.RoleId) needs { discord.Io } fails { discord.Error, Error }
```

Fails with `Error.UserTooLow` or `Error.BotTooLow` unless both the person and the bot have a higher role than
`role`. Call it before the bot gives a role to somebody, or takes it away:

```rust
discord.kit.check_role(ctx, c.role.id)?
ctx.api().add_member_role(ctx.guild_id()?, c.who.id, c.role.id)?
```

Discord compares roles only for the bot, so without this, moderators could use the bot to give out roles that they
can't give themselves. It doesn't look at permissions: put `permission: .ManageRoles` on the command.

Nobody can give out `@everyone`, or a role that belongs to a bot or another integration. That fails with
`Error.RoleNotGivable`, as does a role that the server doesn't have any more.

This asks Discord up to three times, so answer first, with `discord.Context.defer_reply` or [`once`](#fn-once).

{% endraw %}
