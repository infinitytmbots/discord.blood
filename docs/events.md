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
enum Action { Command(Slash), MessageCreate(discord.Message), GuildMemberAdd(discord.GuildMember) }

fn on_action(ctx: discord.Context, action: Action) needs { discord.Io } fails { discord.Error } {
    match action {
        .Command(.Hello { name }) => hello(ctx, name)?,
        .MessageCreate(m) if m.content.starts_with("!hello ") => hello(ctx, m.content[7..])?,
        .MessageCreate(_) => (),
        .GuildMemberAdd(new) => std.sys.Stdio.eprintln("${new.member.display_name()} joined"),
    }
}

/// The same for the command and the message.
fn hello(ctx: discord.Context, name: str) needs { discord.Io } fails { discord.Error } { ctx.reply("Hello, $name!")? }
```

A variant with the name of one of [Discord's events](reference/discord-types.html#event) takes that event. What it holds is written there, too: `MessageCreate(Message)`, `GuildMemberAdd(GuildMember)`. The compiler tells you if it isn't right.

Discord only sends what a bot asks for. The groups of events are called *intents*. The library looks at your enum and asks for the right ones, so there is nothing to do, except for three of them. For these, Discord wants a switch turned on: in the [Developer Portal](https://discord.com/developers/applications), on the **Bot** page, under **Privileged Gateway Intents**.

| Turn on | To get |
|---|---|
| Message Content Intent | What messages say. Without it, most have no text, and the bot says so when it starts. |
| Server Members Intent | Members who join, leave or change |
| Presence Intent | Who is online |

If your enum needs one that is off, the bot stops with a message that names it.

### All events, or your own choice

`Event(discord.Event)` as the last variant takes everything that the others don't. The library can't see then which events you use. It asks for all non-privileged intents, which can mean a lot of traffic for a bot in many servers. It also requests message content if enabled, and any privileged intents needed by named events or the cache.

To choose the intents yourself, put them into the options:

```rust
discord.run(discord.Options { intents: .Only([.GuildMessages, .MessageContent, .GuildMembers]) }) { ctx, action => try on_action(ctx, action) }
```

`ctx.reply` replies to a message, too. For other events, use `ctx.client`, such as `ctx.client.send(channel, "Welcome!")?`.

## Good to know

- Your function is called for the bot's own messages, too. If it answers all messages, leave out those with `m.author.bot`.
- Several events are handled at the same time, up to 32. They start in their order, but a quick one can finish before a slow one. `concurrency: 1` in the options handles one after the other.

[All events](reference/discord-types.html#event) · [all intents](reference/discord-types.html#intent)

Next: [A database](database.html)
