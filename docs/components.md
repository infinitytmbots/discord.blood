---
title: 4. Buttons and menus
description: "Buttons and select menus for Discord bots in Blood that still work after a restart."
nav_order: 5
---

# Buttons and menus

At the end of this page, `/give` asks "Yes" or "Cancel" before it gives someone a role.

Buttons are an enum, too. A click is something else to answer than a command, so `Action` holds both.

```rust
@derive(discord.Commands)
enum Slash {
    /// Gives a role to someone, after asking you
    @discord.Commands(permission: .ManageRoles)
    Give {
        /// Which role
        role: discord.Role,
        /// To whom
        who: discord.Member,
    },
}

@derive(discord.Components, Copy)
enum Click {
    @discord.Components(permission: .ManageRoles)
    Give { role: discord.RoleId, who: discord.UserId },
    Cancel,
}

@derive(discord.Events)
enum Action { Command(Slash), Click(Click) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    match action {
        .Command(.Give { role, who }) => {
            let user = who.user ?? return
            ctx.reply(discord.MessageOptions {
                content: "Give ${role.name} to ${user.mention()}?"
                components: [.buttons([
                    discord.Button.new(.Success, Click.Give { role: role.id, who: user.id }, "Yes"),
                    discord.Button.new(.Secondary, Click.Cancel, "Cancel"),
                ])]
            })?
        },
        .Click(.Give { role, who }) => {
            ctx.client.rest().add_member_role(ctx.guild_id()?, who, role)?
            ctx.update(done("${discord.user_mention(who)} has a new role."))?
        },
        .Click(.Cancel) => ctx.update(done("Nothing happened."))?,
    }
}

/// Changes the question to its answer, and takes the buttons away.
fn done(text: str) -> discord.MessageEdit { discord.MessageEdit { content: .Some(text.clone()), components: .Some([]) } }
```

Use it in `main`: `discord.run { ctx, action => try on_action(ctx, action) }`

- The button keeps `role` and `who`. When someone clicks, you get them back. This works after a restart, too, because Discord stores them with the button.
- `ctx.update` changes the message that the button is on.

**Everyone who sees a button can click it.** That is why `Give` asks for the permission again. You can also compare `ctx.user()?.id` with an id that you keep in the button, or make the message `ephemeral`.

A button can keep texts, numbers, `bool`s, ids such as `discord.UserId`, and enums with `discord.Choices`. There is room for 100 characters in all. People can read them, so don't put secrets there.

## Menus

A field with `Vec` is what people picked. This menu offers snacks, and the other one lets people pick guests:

```rust
@derive(discord.Commands)
enum Slash {
    /// Plans a party
    Party {
        /// Where it is
        place: str,
    },
}

@derive(discord.Components)
enum Pick {
    Snacks { picked: Vec<Snack> },
    Guests { picked: Vec<discord.User> },
}

@derive(discord.Choices, Copy)
enum Snack { Crisps, Nuts, Cake }

@derive(discord.Events)
enum Action { Command(Slash), Pick(Pick) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    match action {
        .Command(.Party { place }) => ctx.reply(discord.MessageOptions {
            content: "What do we need in $place?"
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
        })?,
        .Pick(.Snacks { picked }) => ctx.reply("${picked.len()} kinds of snacks.")?,
        .Pick(.Guests { picked }) => ctx.reply("Coming: ${std.text.join([u.display_name() for u in picked], ", ")}")?,
    }
}
```

A menu needs a row of its own. Instead of `.User`, it can offer `.Role`, `.Channel` or `.Mentionable`.

## Good to know

- If you rename a variant, buttons in old messages stop working. Keep the old name with `@discord.Components(name: "give")`.
- To wait for a click inside a function, see [`wait_for`](reference/discord.html#client-wait-for). It only works while the bot keeps running.
- `discord.Button.link("https://..", "Open")` opens a page. Your bot isn't told about it.

Next: [Forms](forms.html)
