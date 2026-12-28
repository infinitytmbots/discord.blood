---
title: 6. Forms
seo_title: Discord forms (modals) in Blood
description: "Discord forms (modals) in Blood: text inputs, select menus, checkboxes and file uploads."
nav_order: 7
redirect_from: /forms.html
---

# Forms

At the end of this page, `/feedback` opens a form, which Discord calls a *modal*, and the bot handles the submission.

```rust
/// Tells us what you think
@derive(discord.SlashCommand, Copy)
struct Feedback {}

fn Feedback.run(_: Feedback, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    let form = discord.Modal.new("feedback", "Your feedback")
        .with_text_input("What do you think?", discord.TextInput {
            custom_id: "text"
            paragraph: true
            max_length: .Some(1000)
        })
        .with_text_input("Your name", discord.TextInput {
            custom_id: "name"
            placeholder: "You can leave this out"
            required: false
        })
    ctx.show_modal(form)?
}

fn on_form(ctx: discord.Context, form: discord.ModalData) needs { discord.Io } fails { discord.Error } {
    if form.custom_id != "feedback" { return }
    let text = form.get_text("text") ?? ""
    let name = form.get_text("name") ?? ""
    ctx.reply("${if name.is_empty() { "Someone" } else { name }}: $text")?
}

@derive(discord.Events)
enum Bot { Feedback(Feedback), Form(discord.ModalData) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Feedback(c) => c.run(ctx)?,
        .Form(form) => on_form(ctx, form)?,
    }
}
```

- `discord.Modal.new` takes an id, which comes back with the submission, and the title. The title and the labels have up to 45 characters.
- `ctx.show_modal` opens the form. It must be the first response, so it can't follow `ctx.defer_reply`.
- `value` in a `discord.TextInput` fills in something at the start.
- Discord sends nothing if the user closes the form.

A form can also be the answer to a click on a button, but not to another form.

## What a form can ask for

A form has one to five inputs. Text has `with_text_input`, and everything else `with_component`:

| Input | Component | What was sent |
|---|---|---|
| Text | `discord.TextInput` | `form.get_text("name")` |
| A checkbox | `.Checkbox { custom_id: "agree" }` | `form.get_text("agree")`, which is `true` or `false` |
| A list to pick from | `.StringSelect(discord.StringSelect { .. })` | `form.get_values("size")` |
| Users, roles or channels | `.EntitySelect(discord.EntitySelect { .. })` | `form.get_values("who")` has the ids, and `form.resolved` the rest |
| Files to upload | `.FileUpload(discord.FileUpload { .. })` | `form.get_files("proof")` |

## Forms from an enum

With `discord.kit`, a form can be a variant of an enum, like [the buttons that remember something](components.html#buttons-that-remember-something). The fields are the inputs, and come back filled in. Here, `/feedback` has an option `topic`, which the form remembers:

```rust
/// Tells us what you think
@derive(discord.SlashCommand)
struct Feedback {
    /// What it is about
    @discord.SlashCommand(max_length: 30)
    topic: str,
}

fn Feedback.run(c: Feedback, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.show_modal(Form.Feedback { topic: c.topic.clone(), text: "", name: .None })?
}

@derive(discord.kit.Modals)
enum Form {
    /// Your feedback
    Feedback {
        @discord.kit.Modals(state)
        topic: str,
        /// What do you think?
        @discord.kit.Modals(paragraph, max_length: 1000)
        text: str,
        /// Your name
        @discord.kit.Modals(placeholder: "You can leave this out")
        name: Option<str>,
    },
}

fn Form.run(f: Form, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    match f {
        .Feedback { topic, text, name } => ctx.reply("${name ?? "Someone"} about $topic: $text")?,
    }
}

@derive(discord.Events)
enum Bot { Feedback(Feedback), Form(Form) }
```

- The comment over the variant is the title, and those over the fields are the labels.
- The form opens with the values you pass.
- `state` keeps a value in the form's id without showing an input for it. It has the same limits as what a button remembers.

| Field | Input |
|---|---|
| `str`, `Option<str>` | Text. `paragraph` allows several lines. Limits: `min_length`, `max_length` |
| `bool` | A checkbox |
| an enum with `discord.Choices` | A list to pick from |
| `Vec` or `Option` of `discord.User`, `discord.Member`, `discord.Role`, `discord.Channel`, or `discord.Mentionable` for users and roles together | Discord's own lists |
| `Vec` or `Option` of `discord.Attachment` | Files to upload |

For a `Vec`, `min` and `max` limit the number of selections. `required` makes one mandatory.

[Everything `@discord.kit.Modals` can say](../docs/discord-kit.html#modalsattrs)

Next: [Permissions and errors](errors.html)
