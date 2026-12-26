---
title: 8. Messages and other events
seo_title: Discord events in Blood
description: "React to messages, new members and other Discord events in Blood, next to your slash commands."
nav_order: 9
redirect_from: /events.html
---

# Messages and other events

At the end of this page, your bot answers `!hello Ada` like `/hello name:Ada`, and greets new members.

```rust
/// Says hello
@derive(discord.SlashCommand)
struct Hello {
    /// To whom
    name: str,
}

fn Hello.run(c: Hello, ctx: discord.Context) needs { discord.Io } fails { discord.Error } { say_hello(ctx, c.name)? }

@derive(discord.Events)
enum Bot { Hello(Hello), MessageCreate(discord.Message), GuildMemberAdd(discord.Member) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io } fails { discord.Error } {
    match event {
        .Hello(c) => c.run(ctx)?,
        .MessageCreate(message) => on_message(ctx, message)?,
        .GuildMemberAdd(_) => welcome(ctx)?,
    }
}

fn on_message(ctx: discord.Context, message: discord.Message) needs { discord.Io } fails { discord.Error } {
    if message.author.bot { return }
    if message.content.starts_with("!hello ") { say_hello(ctx, message.content[7..])? }
    if message.content == "!quiz" { ask(ctx)? }
}

/// The same for the command and the message.
fn say_hello(ctx: discord.Context, name: str) needs { discord.Io } fails { discord.Error } {
    ctx.reply("Hello, $name!")?
}

/// Greets new members in the channel with this id.
fn welcome(ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    let channel = discord.ChannelId.new(123)
    let _ = ctx.api().create_message(channel, "Welcome, ${ctx.user()?.mention()}!")?
}
```

- A variant named after one of [Discord's events](../docs/discord-types.html#event) subscribes to it. The list has the payload of each, such as `MessageCreate(Message)`.
- The bot receives its own messages, too. Without the `author.bot` check, it could reply to itself in a loop.
- `ctx.reply` replies to a message. Other events have nothing to reply to, so `welcome` uses `ctx.api()`.
- To get a channel's id, turn on **Developer Mode** in Discord's settings under **Advanced**. Then right-click the channel and choose **Copy Channel ID**.
- `ask` comes [below](#wait-for-an-answer).

## Intents

Discord sends only the events that a bot asks for, in groups called *intents*. The library asks for what your `Bot` needs. For three of them, you also have to turn on a switch in the [Developer Portal](https://discord.com/developers/applications), on the **Bot** page under **Privileged Gateway Intents**:

| Turn on | To get |
|---|---|
| Message Content Intent | What messages say |
| Server Members Intent | Members who join, leave or change |
| Presence Intent | Who is online |

The bot on this page needs the first two. Without the first, most messages arrive without their text, and the bot says so when it starts. Without one of the others, it stops and names the switch.

### All events, or your own choice

`Event(discord.Event)` as the last variant takes everything that the others don't. The library then asks for all intents that need no switch, which is a lot of traffic for a bot in many servers. To choose them yourself, put them into the options:

```rust
discord.cli.run(discord.Options { intents: .Only([.GuildMessages, .MessageContent, .GuildMembers]) }) { ctx, event => try on_event(ctx, event) }
```

## Wait for an answer

`wait_for` waits inside a function for one event. Here, it is the next message from the same user:

```rust
/// Asks a question, and waits half a minute for the same person's answer.
fn ask(ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    let person = ctx.user()?.id
    let channel = ctx.channel_id()?
    ctx.reply("What is the capital of France?")?
    let answer = ctx.client.wait_for(30_000) { event =>
        event is .MessageCreate(m) && m.author.id == person && m.channel_id == channel
    }
    match answer {
        .Some(.MessageCreate(m)) if m.content == "Paris" => ctx.reply("Right!")?,
        .Some(_) => ctx.reply("No, it's Paris.")?,
        .None => ctx.reply("Time is up. It's Paris.")?,
    }
}
```

The number is the time in milliseconds, and the braces say which event is the right one.

`wait_for` occupies one of the 32 concurrent handlers. If all of them wait, no other event is handled. For anything that many users do at once, use [buttons](components.html) or [forms](forms.html), which keep their state in the message.

## The state before a change

Events carry only the new state. `ctx.before()` returns the previous one from the cache, which has to be enabled for that type, here with `cache: [.Messages]`:

```rust
.MessageUpdate(now) => if ctx.before() is .Some(.Message(old)) {
    std.sys.Stdio.eprintln("${old.content} is now ${now.content}")
},
```

It is `.None` for a message from before the bot started, or one older than an hour. This also works for members, roles, voice channels and more: see [The cache](scaling.html#the-cache).

## New servers

Discord sends `GuildCreate` when the bot is added to a server, but also for each of its servers when it starts. `is_new` tells them apart:

```rust
.GuildCreate(server) => if server.is_new {
    std.sys.Stdio.eprintln("The bot was added to ${server.guild.name}")
},
```

## The order of events

Events are handled concurrently, so a later one can finish first. `concurrency: 1` processes them strictly in order, but then a slow handler blocks all others.

[All events](../docs/discord-types.html#event) · [all intents](../docs/discord-types.html#intent)

Next: [A database](database.html)
