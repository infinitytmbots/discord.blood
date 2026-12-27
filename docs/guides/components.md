---
title: 5. Buttons and menus
seo_title: Discord buttons and select menus in Blood
description: "Buttons and select menus for Discord bots in Blood that still work after a restart."
nav_order: 6
redirect_from: /components.html
---

# Buttons and menus

At the end of this page, `/unban` asks before it lifts a ban, and `/party` shows select menus.

## Buttons

Buttons are the variants of an enum. A click is its own interaction, so `Click` is in `Bot`, too.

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

@derive(discord.Components, Copy)
enum Click {
    @discord.Components(permission: .BanMembers)
    Unban { who: discord.UserId },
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
enum Bot { Unban(Unban), Click(Click) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Unban(c) => c.run(ctx)?,
        .Click(c) => c.run(ctx)?,
    }
}
```

- `discord.Button.new` takes a color, what a click means, and the label. The colors are `.Primary` (blue), `.Secondary` (gray), `.Success` (green) and `.Danger` (red).
- `Click.Unban { who }` carries its state. Discord stores it with the button, so it survives a restart of the bot.
- `ctx.update` changes the message that the button is on. `ctx.reply` would add a new one. If you want both, call `update` first.

**Anyone who can see a button can click it.** That is why `Unban` in `Click` has the [`permission`](errors.html#checks), too: the bot checks it at each click. To restrict it to one user, keep their id in the variant and compare it with `ctx.user()?.id`, or make the message ephemeral. For questions like this one, and for pages with ◀ and ▶, there are [ready-made parts](kit.html).

The state is encoded into the `custom_id`. Fields can be strings, integers, `bool`s, ids such as `discord.UserId`, and enums with `discord.Choices`, or an `Option` of these. The limit is 100 characters in total. Clients can read it, so don't put secrets there.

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
                custom_id: discord.custom_id(Pick.Snacks { picked: [] })
                options: discord.options<Snack>()
                max_values: 3
            })]),
            .ActionRow([.EntitySelect(discord.EntitySelect {
                kind: .User
                custom_id: discord.custom_id(Pick.Guests { picked: [] })
                max_values: 10
            })]),
        ]
    })?
}

@derive(discord.Components)
enum Pick {
    Snacks { picked: Vec<Snack> },
    Guests { picked: Vec<discord.User> },
}

@derive(discord.Choices, Copy)
enum Snack { Crisps, Nuts, Cake }

fn Pick.run(p: Pick, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    match p {
        .Snacks { picked } => ctx.reply("${picked.len()} kinds of snacks.")?,
        .Guests { picked } => ctx.reply("Coming: ${std.text.join([u.display_name() for u in picked], ", ")}")?,
    }
}
```

- Add `Pick(Pick)` to `Bot`, and its line to `on_event`.
- `picked` is empty when you create the menu, and holds the selected values when the interaction arrives.
- `custom_id` says which variant of `Pick` the menu belongs to.
- `discord.options<Snack>()` derives the options from the enum. `max_values` is the maximum number of selections.
- `kind` can also be `.Role`, `.Channel` or `.Mentionable`.
- Each menu needs an `.ActionRow` of its own. A message has up to five rows.

## When you change them

Buttons in old messages stop working if you rename their variant or change its fields. To rename one, keep the old name with `@discord.Components(name: "unban")`.

Next: [Forms](forms.html)
