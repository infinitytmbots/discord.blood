---
title: 7. Messages and other events
description: "React to messages, new members and other Discord events in Blood, next to your slash commands."
nav_order: 8
---

# Messages and other events

At the end of this page, your bot answers `!hello Ada` and `/hello name:Ada` with the same function, and notices new members.

```rust
@derive(discord.Commands)
enum Slash {
    /// Says hello
    Hello {
        /// To whom
        name: str,
    },
}

@derive(discord.Events)
enum Action { Command(Slash), Event(discord.Event) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    match action {
        .Command(.Hello { name }) => hello(ctx, name)?,
        .Event(.MessageCreate(m)) if m.content.starts_with("!hello ") => hello(ctx, m.content[7..])?,
        .Event(.GuildMemberAdd(new)) => std.sys.Stdio.eprintln("${new.member.display_name()} joined"),
        .Event(_) => (),
    }
}

/// The same for the command and the message.
fn hello(ctx: discord.Context, name: str) needs { discord.Io } fails { discord.Error } { ctx.reply("Hello, $name!")? }
```

`Event(discord.Event)` takes everything that isn't a command or click. Put it last.

Discord only sends what you ask for. The groups of events are called *intents*, and go into the options in `main`:

```rust
discord.run(discord.Options { intents: [.GuildMessages, .MessageContent, .GuildMembers] }) { ctx, action => try on_action(ctx, action) }
```

| To get | Add | |
|---|---|---|
| Messages in servers | `.GuildMessages` | |
| What messages say | `.MessageContent` | Turn it on, see below |
| Direct messages | `.DirectMessages` | |
| Members who join, leave or change | `.GuildMembers` | Turn it on, see below |
| Servers, channels and roles | `.Guilds` | |
| Reactions | `.GuildMessageReactions` | |
| Who is online | `.GuildPresences` | Turn it on, see below |

For three of them, Discord wants a switch turned on: in the [Developer Portal](https://discord.com/developers/applications), on the **Bot** page, under **Privileged Gateway Intents**. Without it, the bot stops with a message that says so.

`ctx.reply` replies to a message, too. For other events, use `ctx.client`, such as `ctx.client.send(channel, "Welcome!")?`.

## Good to know

- Your function is called for the bot's own messages, too. If it answers all messages, leave out those with `m.author.bot`.
- Several events are handled at the same time, up to 32. They start in their order, but a quick one can finish before a slow one. `concurrency: 1` in the options handles one after the other.

[All events](reference/discord-types.html#event) · [all intents](reference/discord-types.html#intent)

Next: [A database](database.html)
