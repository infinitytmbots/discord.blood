---
title: Registering and translating
seo_title: Register and translate slash commands
description: "How a Discord bot in Blood tells Discord about its commands, in a test server or everywhere, and in several languages."
parent: When you need more
nav_order: 2
redirect_from: /registering.html
---

# Registering and translating

## Registering

Commands have to be registered with Discord before they can be used. **The bot registers them only if you set `register`** in the options:

| | |
|---|---|
| `register: .Global` | When the bot starts, for all servers and for direct messages |
| `register: .Guild(discord.GuildId.new(123))` | When the bot starts, only in one server |
| `register: .No` | Not at all. This is the default |

Only changes are sent.

**During development**, use `.Guild` with a test server, so that unfinished commands aren't public. Commands that are also registered globally show up twice there.

**If the bot runs in several processes**, let only one of them register, or none, and do it in a step of its own before you start a new version. Otherwise an old and a new version can undo each other's changes:

```rust
let done = client.register(discord.commands<Bot>(), .Global)?
```

`discord.commands<Bot>()` is a list of all commands, which you can also use for [a `/help`](kit.html#pages-and-help).

## Removing commands

A command that you take out of `Bot` stays on Discord, because something else may have made it. To delete such commands, add `remove_other_commands: true` to the options.

## Other languages

Names and descriptions can be localized. Translations are JSON. The keys are the commands as typed, and `.description` and `=` stand for the comment and a choice:

```json
{
    "order": "bestellen",
    "order.description": "Bestellt etwas zu trinken",
    "order drink": "getränk",
    "order drink=tea": "Tee"
}
```

`german` is the text of that file:

```rust
discord.Options {
    translations: [discord.Translation { locale: "de", commands: std.json.decode(german)? }]
}
```

A key that fits no command is an error when the bot starts.

To localize replies, use `ctx.interaction()?.locale`, the user's language, such as `de` or `en-US`.

Next: [Ready-made parts](kit.html)
