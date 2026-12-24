---
title: Moving from 0.1.0
description: "What changed from discord.blood 0.1.0 to 0.2.0."
parent: When you need more
nav_order: 8
---

# Moving from 0.1.0

Everything is in one package now, and most names got shorter. Your old way of handling events still works after these renames:

| 0.1.0 | 0.2.0 |
|---|---|
| `discord.model.User`, and all other types | `discord.User` |
| `discord.ClientOptions` | `discord.Options` |
| `client.run { event => .. }` | `client.for_each_event { event => .. }` |
| packages `discord.model`, `discord.rest`, `discord.gateway`, `discord.store` | only `discord`. The names `discord.rest.Client` and the like are the same. |
| seven grants in `package.blood` | [four grants](setup.html#2-make-a-project). The package also needs `.Env` and `.Stdio`. |
| `Event.InteractionCreate(i)`, then `i.data`, then the command's name | an [enum of commands](commands.html) |
| `client.reply(i, ..)` | `ctx.reply(..)`. The old one is still there, and returns the message. |
| a separate program to register commands | happens when the bot starts, or with `client.register(..)` |
| your own loop around `Subscriber.next` | `events.work(client) { .. }` |
| your own `http.App` for interactions | `discord.serve(..)` |

Things that behave differently:

- The bot registers its commands when it starts. It never deletes others. `register: .No` turns this off.
- `client.run` handles up to 32 events at once. If two messages in a channel must be handled in their order, set `concurrency: 1`.
- `discord.Button.new` takes an enum or a text as the id.
- `Error` has a new variant, `Refused`, for what people should read. A complete `match` needs an arm for it.
- Upgrade the gateway process and its workers together.
