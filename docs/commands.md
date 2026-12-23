---
title: Commands
description: "Slash commands, options, autocomplete, buttons, select menus and modals for Discord bots in Blood."
nav_order: 3
---

# Commands

An **interaction** is someone using a command, a button, a menu or a form. They all arrive as `.InteractionCreate`, whatever the intents.

```rust
fn on_interaction(client: discord.Client, i: discord.model.Interaction) needs { discord.Io } fails { discord.model.Error } {
    match i.data {
        .Command(c) if c.name == "feedback" => client.show_modal(i, feedback_form())?,
        .Command(c) if c.name == "city" => { let _ = client.reply(i, "You chose ${c.get_string("name") ?? "nothing"}")? },
        .Autocomplete(c) => client.respond(i, suggest(c))?,
        .Component(c) if c.custom_id == "color" => client.update(i, "You picked ${std.text.join(c.values, ", ")}")?,
        .ModalSubmit(m) => { let _ = client.reply(i, "Thanks! You wrote: ${m.get_text("text") ?? ""}")? },
        _ => (),
    }
}
```

## Register commands

Register separately from startup. Call `command.validate()?` for common name, description and option errors.

| Task | Call |
|---|---|
| Add or update one test command | `client.rest().create_guild_command(client.application_id()?, guild, command)?` |
| Add or update one global command | `client.rest().create_global_command(client.application_id()?, command)?` |
| Replace **every** command in one guild | `client.set_guild_commands(guild, commands)?` |
| Replace **every** global command | `client.set_commands(commands)?` |

A command’s default permissions can be changed by a server administrator. For a moderation command, defer the reply privately, check current caller and bot authority, and enforce role hierarchy before acting. `client.can_ban_member(i, target)?` does this for member bans using fresh REST reads. A tie or an unknown role fails the check. For a user outside the server, a 404 with Discord code 10007 skips only the target role comparison. Other lookup errors abort the action.

```rust
fn all_commands() -> Vec<discord.model.Command> {
    let city = discord.model.CommandOption.new(.String, "name", "Which city").required()
    city.autocomplete = true
    [
        discord.model.Command.new("feedback", "Tell us what you think"),
        discord.model.Command.new("city", "Choose a city").with_option(city),
    ]
}
```

Read options with `get_string`, `get_integer`, `get_number`, `get_boolean`, `get_user`, `get_member`, `get_channel`, `get_role` and `get_attachment`. They return `.None` if the user left the option out. For subcommands, `c.subcommand` has the name.

## Suggestions while typing

```rust
fn suggest(c: discord.model.CommandData) -> Vec<discord.model.Choice> {
    let typed = c.get_string("name") ?? ""
    [discord.model.Choice { name: city.clone(), value: .String(city.clone()) } for city in ["Berlin", "Bern", "Kochi"] if city.starts_with(typed)]
}
```

## Buttons and menus

```rust
fn color_menu() -> discord.model.MessageOptions {
    discord.model.MessageOptions {
        content: "Your favorite color?",
        components: [
            .ActionRow([.StringSelect(discord.model.StringSelect {
                custom_id: "color",
                options: [discord.model.SelectOption { label: "Red", value: "red" }, discord.model.SelectOption { label: "Blue", value: "blue" }],
                max_values: 2,
            })]),
            .buttons([discord.model.Button.link("https://blood-lang.org", "Blood")]),
        ],
    }
}
```

When someone clicks, `custom_id` tells you what. You can put a little state in it, up to 100 characters. Users can't change it, but anyone who sees the message can click, so check who did.

## Forms

```rust
fn feedback_form() -> discord.model.Modal {
    discord.model.Modal.new("feedback", "Feedback").with_text_input("What do you think?", discord.model.TextInput { custom_id: "text", paragraph: true })
}
```

Forms can also have menus, checkboxes, radio buttons, a color, and files to upload. Add them with `with_component(label, ..)`, and read them with `get_text`, `get_values` and `get_files`.

## Wait for a click

`wait_for` returns the next event that fits, so a question and its answer can be in one function:

```rust
fn confirm(client: discord.Client, i: discord.model.Interaction) -> bool needs { discord.Io } fails { discord.model.Error } {
    let question = client.reply(i, discord.model.MessageOptions {
        content: "Are you sure?",
        components: [.buttons([discord.model.Button.new(.Danger, "yes", "Yes"), discord.model.Button.new(.Secondary, "no", "No")])],
    })?
    let click = client.wait_for(30_000) { event => is_click(event, question.id, i.user.id) }
    let .Some(.InteractionCreate(answer)) = click else { return false }
    client.defer_update(answer)?
    answer.data is .Component(c) && c.custom_id == "yes"
}

fn is_click(event: discord.model.Event, message: discord.model.MessageId, user: discord.model.UserId) -> bool {
    if event is .InteractionCreate(i) && i.message is .Some(m) { m.id == message && i.user.id == user } else { false }
}
```

It returns `.None` when the time is over. To collect several events, such as votes, use `client.collector()`. A slow collector can fall behind the [bounded log](scaling.html#resume-after-a-restart).

Inside `client.run` the bot does nothing else while it waits. Handle [several events at once](scaling.html#handle-several-events-at-once) if others shouldn't wait too.

## Answer in time

Discord accepts one first answer, within three seconds.

| Call | |
|---|---|
| `reply` | a message, only for the user with `ephemeral: true` |
| `defer_reply`, then `edit_reply` | "thinking…", then the answer within 15 minutes |
| `update`, `defer_update` | for buttons and menus: change the message, or show nothing yet |
| `show_modal` | a form |
| `respond` | suggestions, for autocomplete |
| `follow_up` | more messages after the first answer |

Events are handled one at a time by `client.run`. If some take long, handle [several at once](scaling.html#handle-several-events-at-once), or a click can wait too long for its answer.
