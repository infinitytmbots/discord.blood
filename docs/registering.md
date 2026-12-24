---
title: Registering and translating
description: "How a Discord bot in Blood tells Discord about its commands, in a test server or everywhere, and in several languages."
parent: When you need more
nav_order: 2
---

# Registering and translating

## Registering

Discord has to know the commands before people can use them. The bot tells Discord when it starts, and sends nothing if nothing has changed.

| `register` in the options | |
|---|---|
| `.Global` | Everywhere. This is the default. |
| `.Guild(discord.GuildId.new(123))` | Only in one server, for trying things out |
| `.No` | Nowhere |

If the commands are registered both everywhere and in your test server, you see them twice there.

Commands that Discord has and your enum doesn't are left alone, and the bot prints their names. `remove_other_commands: true` deletes them.

To do it without starting the bot, such as before you bring a new version:

```rust
let done = client.register(discord.commands<Slash>(), .Global)?
```

`done.changed`, `done.removed` and `done.others` are names. `discord.commands<Slash>()` is a plain list, so you can also show it in a `/help`.

## Other languages

Discord shows names and descriptions in the reader's language if you have a translation. The keys are what people type:

```json
{
    "order": "bestellen",
    "order.description": "Bestellt etwas zu trinken",
    "order drink": "getränk",
    "order drink=tea": "Tee"
}
```

```rust
discord.Options {
    translations: [discord.Translation { locale: "de", commands: std.json.decode(german)? }]
}
```

A key that fits no command is an error, so you notice when you rename one. `words` in a `Translation` has what the bot [says by itself](errors.html#your-own-words).

Next: [A moderation bot](examples.html)
