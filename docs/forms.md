---
title: 5. Forms
description: "Ask people for text and more with a Discord form (modal) in Blood."
nav_order: 6
---

# Forms

At the end of this page, `/feedback` opens a form, and the bot reads what people write. Discord calls a form a *modal*.

```rust
@derive(discord.Commands)
enum Slash {
    /// Tells us what you think
    Feedback {
        /// What it is about
        topic: str,
    },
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

@derive(discord.Events)
enum Action { Command(Slash), Form(Form) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    match action {
        .Command(.Feedback { topic }) => ctx.show_modal(Form.Feedback { topic: topic.clone(), text: "", name: .None })?,
        .Form(.Feedback { topic, text, name }) => ctx.reply("${name ?? "Someone"} about $topic: $text")?,
    }
}
```

- The comment on `Feedback` is the title of the form, and those on the fields are the labels. Both have up to 45 characters.
- `ctx.show_modal` opens the form with the values you give it already filled in. It must be the first answer.
- `@discord.Modals(state)` keeps a value with the form, without asking for it.
- `topic.clone()` makes a copy. `on_action` only borrows the topic, and the form needs one of its own.

## What a form can ask for

| Field | Input |
|---|---|
| `str`, `Option<str>` | Text. `paragraph` allows several lines. Limits: `min_length`, `max_length` |
| `bool` | A checkbox |
| an enum with `discord.Choices` | A list to pick from |
| `Vec` or `Option` of `discord.User`, `discord.Role`, `discord.Channel` | Discord's own lists |
| `Vec` or `Option` of `discord.Attachment` | Files to upload |

A form has up to five of them. A `Vec` takes `min` and `max`. `required` means that something must be picked.

[Everything `@discord.Modals` can say](reference/discord.html#modalsattrs)

Next: [Checks and errors](errors.html)
