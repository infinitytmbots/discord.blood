---
title: Moving from older versions
description: "What changed in discord.blood 0.3.0 and 0.2.0, and what to write instead."
parent: When you need more
nav_order: 8
---

# Moving from older versions

## From 0.2.0 to 0.3.0

The types are generated from Discord's description now. Names and fields are the same, but many numbers and texts have a type of their own. The compiler finds all of these places:

| 0.2.0 | 0.3.0 |
|---|---|
| `intents: [.GuildMessages]` | leave it out, or `intents: .Only([.GuildMessages])` |
| `Event(discord.Event)`, then `.Event(.MessageCreate(m))` | `MessageCreate(discord.Message)`, then `.MessageCreate(m)`. The old way still works, and [gets more events](events.html#all-events-or-your-own-choice). |
| `m.kind == 19` | `m.kind is .Reply` |
| `m.flags & (1 << 6) != 0` | `m.flags.contains(.Ephemeral)` |
| `guild.verification_level >= 2` | `guild.verification_level.code() >= 2` |
| `team_member.role == "admin"` | `team_member.role is .Admin` |
| `Overwrite { kind: 1, .. }` | `Overwrite { kind: .Member, .. }` |
| `AllowedMentions { parse: ["users"] }` | `AllowedMentions { parse: [.Users] }` |
| `contexts: .Some([0, 1])` | `contexts: .Some([.Guild, .BotDm])` |
| `discord.ReferencedMessage` | `discord.Message` |
| `m.interaction_metadata` with a `user` | the `user` is an `Option`, as in `ScheduledEventUser`, because Discord can leave it out |
| `discord.rest.GatewayBot`, `Pin`, `Pins`, `SessionStartLimit`, `InviteTargetJob`, `ThreadSearchResult` | the same in `discord` |

Things that behave differently:

- Without `intents`, a bot gets the events that its enum names, and the intents for its cache. Before, it got none. `cache: []` and `intents: .Only([])` are as before.
- A bot with `Shards.Auto` [adds shards while it runs](scaling.html#growing).
- If you have your own store, it needs `delete_many`. If you `provide` single layers instead of `discord.Live` or `discord.Host`, add `discord.CacheFilter.KeepAll`.
- Blood must be 0.0.22.

## From 0.1.0 to 0.2.0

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
