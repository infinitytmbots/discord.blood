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
@derive(discord.SlashCommand)
struct Feedback {
    /// What it is about
    @discord.SlashCommand(max_length: 50)
    topic: str,
}

fn Feedback.run(c: Feedback, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.show_modal(Form.Feedback { topic: c.topic.clone(), text: "", name: .None })?
}

@derive(discord.Modals)
enum Form {
    /// Your feedback
    Feedback {
        @discord.Modals(state)
        topic: str,
        /// What do you think?
        @discord.Modals(paragraph, max_length: 1000)
        text: str,
        /// Your name
        @discord.Modals(placeholder: "You can leave this out")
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

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Feedback(c) => c.run(ctx)?,
        .Form(f) => f.run(ctx)?,
    }
}
```

- Forms are an enum, like buttons, and each variant is one form. The comment over it is the title, and those over the fields are the labels. Each has up to 45 characters.
- `ctx.show_modal` opens the form, with the values you pass as defaults. It must be the first response, so it can't follow `ctx.defer_reply`.
- The submission arrives as the same variant with the submitted values. Discord sends nothing if the user closes the form.
- `state` stores a value in the form without showing an input for it. It has the same limits as [what a button remembers](components.html#buttons).

A form can also be the answer to a click on a button, but not to another form.

## What a form can ask for

| Field | Input |
|---|---|
| `str`, `Option<str>` | Text. `paragraph` allows several lines. Limits: `min_length`, `max_length` |
| `bool` | A checkbox |
| an enum with `discord.Choices` | A list to pick from |
| `Vec` or `Option` of `discord.User`, `discord.Role`, `discord.Channel` | Discord's own lists |
| `Vec` or `Option` of `discord.Attachment` | Files to upload |

A form has one to five inputs. For a `Vec`, `min` and `max` limit the number of selections. `required` makes one mandatory.

[Everything `@discord.Modals` can say](../docs/discord.html#modalsattrs)

Next: [Permissions and errors](errors.html)
