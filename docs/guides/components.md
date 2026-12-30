---
title: 5. Buttons and menus
seo_title: Discord buttons and select menus in Blood
description: "Buttons and select menus for Discord bots in Blood that still work after a restart."
nav_order: 6
redirect_from: /components.html
---

# Buttons and menus

At the end of this page, `/lamp` has two buttons, `/party` shows select menus, and `/unban` asks before it lifts a ban.

## Buttons

```rust
/// Switches the lamp
@derive(discord.SlashCommand, Copy)
struct Lamp {}

fn Lamp.run(_: Lamp, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply(discord.MessageOptions {
        content: "The lamp is off."
        components: [.buttons([
            discord.Button.new(.Success, "on", "On"),
            discord.Button.new(.Secondary, "off", "Off"),
        ])]
    })?
}

fn on_click(ctx: discord.Context, click: discord.ComponentData) needs { discord.Io } fails { discord.Error } {
    match click.custom_id {
        "on" => ctx.update("The lamp is on.")?,
        "off" => ctx.update("The lamp is off.")?,
        _ => ctx.reply("This button is out of date.", ephemeral: true)?,
    }
}

@derive(discord.Events)
enum Bot { Lamp(Lamp), Click(discord.ComponentData) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Lamp(c) => c.run(ctx)?,
        .Click(click) => on_click(ctx, click)?,
    }
}
```

- `discord.Button.new` takes a color, an id, and the label. The colors are `.Primary` (blue), `.Secondary` (gray), `.Success` (green) and `.Danger` (red).
- The id is any text of up to 100 characters. Discord sends it back with each click, as `custom_id`. The buttons of one message need different ids.
- `ctx.update` changes the message that the button is on. `ctx.reply` would add a new one. If you want both, call `update` first.

**Anyone who can see a button can click it.** To restrict it to one user, compare `ctx.user()?.id`, or make the message ephemeral. To restrict it by permission, [check that yourself](errors.html#what-discord-doesnt-check).

`discord.Button.link("https://..", "Open")` opens a page. Your bot isn't told about the click.

## Menus

A string select with your own options, and a user select:

```rust
/// Plans a party
@derive(discord.SlashCommand)
struct Party {
    /// Where it is
    place: str,
}

fn Party.run(c: Party, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply(discord.MessageOptions {
        content: "What do we need in ${c.place}?"
        components: [
            .ActionRow([.StringSelect(discord.StringSelect {
                custom_id: "snacks"
                options: discord.options<Snack>()
                max_values: 3
            })]),
            .ActionRow([.EntitySelect(discord.EntitySelect {
                kind: .User
                custom_id: "guests"
                max_values: 10
            })]),
        ]
    })?
}

@derive(discord.Choices, Copy)
enum Snack { Crisps, Nuts, Cake }

fn on_click(ctx: discord.Context, click: discord.ComponentData) needs { discord.Io } fails { discord.Error } {
    match click.custom_id {
        "snacks" => ctx.reply("We need ${std.text.join(click.values, ", ")}.")?,
        "guests" => {
            let names = [u.display_name() for u in click.resolved.users.values()]
            ctx.reply("Coming: ${std.text.join(names, ", ")}")?
        },
        _ => ctx.reply("This menu is out of date.", ephemeral: true)?,
    }
}
```

- A pick arrives like a click, so `Bot` has `Click(discord.ComponentData)` here, too.
- `click.values` has what was picked: the values of the options, or the ids of users, roles or channels. `click.resolved` has those users, roles and channels themselves.
- `discord.options<Snack>()` derives the options from the enum. `max_values` is the maximum number of selections.
- `kind` can also be `.Role`, `.Channel` or `.Mentionable`.
- Each menu needs an `.ActionRow` of its own. A message has up to five rows.

## Buttons that remember something

"Yes, unban them" has to know who. The bot could keep that in a variable, but then the button is dead after a restart. So put it into the id, which Discord keeps with the message.

You can write and read such ids yourself, for example `"unban 81"`. Or let `discord.kit` do it. Add the package [as described there](kit.html#set-up), and describe the buttons with an enum:

```rust
/// Lifts someone's ban, after asking you
@derive(discord.SlashCommand)
@discord.SlashCommand(permission: .BanMembers)
struct Unban {
    /// Who may come back
    who: discord.User,
}

fn Unban.run(c: Unban, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply(discord.MessageOptions {
        content: "Let ${c.who.mention()} come back?"
        components: [.buttons([
            discord.Button.new(.Success, Click.Unban { who: c.who.id }, "Yes"),
            discord.Button.new(.Secondary, Click.Cancel, "Cancel"),
        ])]
    })?
}

@derive(discord.kit.Components, Copy)
enum Click {
    @discord.kit.Components(permission: .BanMembers)
    Unban { who: discord.UserId },
    @discord.kit.Components(everyone)
    Cancel,
}

fn Click.run(c: Click, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    match c {
        .Unban { who } => {
            ctx.api().unban_member(ctx.guild_id()?, who)?
            ctx.update(done("${discord.user_mention(who)} may come back."))?
        },
        .Cancel => ctx.update(done("Nothing happened."))?,
    }
}

/// Changes the question to its answer, and takes the buttons away.
fn done(text: str) -> discord.MessageEdit {
    discord.MessageEdit { content: .Some(text.clone()), components: .Some([]) }
}

@derive(discord.Events)
enum Bot { Unban(Unban), Click(discord.kit.Clicked<Click>) }
```

- `Click.Unban { who }` becomes the id `unban:81`, and a click on it comes back as the same variant.
- Discord has checked who may use `/unban`, but [it doesn't check who clicks](errors.html#what-discord-doesnt-check). So each variant says who may: `permission: .BanMembers`, for example, or `everyone`. The compiler refuses one that says neither.
- `discord.kit.Clicked<Click>` is a click that isn't checked yet. Only `check` gives you the click, and it fails if the person lacks the permission:

```rust
.Click(c) => {
    let click = c.check(ctx) catch { _ => return ctx.reply("You need Ban Members for this.", ephemeral: true)? }
    click.run(ctx)?
},
```

- If something else decides, such as who has asked, write `everyone` and compare in your function.
- Fields can be strings, integers, `bool`s, ids such as `discord.UserId`, and enums with `discord.Choices`, or an `Option` of these. All of it together has up to 100 characters, and each `:` or `%` in a text takes three. Users can read it, so don't put secrets there.
- For a menu, add a `Vec` with what was picked: `Guests { picked: Vec<discord.User> }`. Its id is `Click.Guests { picked: [] }.custom_id()`.

Buttons in old messages keep their ids. If you rename a variant, keep the old name with `@discord.kit.Components(name: "unban")`. Don't reorder the fields or change what they mean, or an old button does something else than it says. Add a new variant instead.

For questions like this one, and for pages with ◀ and ▶, there are [more ready-made parts](kit.html).

Next: [Forms](forms.html)
