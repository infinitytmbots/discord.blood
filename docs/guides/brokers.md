---
title: Messages between processes
seo_title: Messages between processes of a Discord bot in Blood
description: "Pass events, messages and questions between the processes of a Discord bot in Blood, through Redis, with discord.brokers."
parent: When you need more
nav_order: 7
---

# Messages between processes

With `discord.brokers`, the processes of a bot talk to each other, and other programs talk to the bot. Redis carries the messages.

| You want | Use |
|---|---|
| events from the gateway in other processes | `forward(client)` and `work(client) { .. }`: see [Scaling](scaling.html#events-for-workers) |
| to give work to another process, or to tell the bot something from another program | [`publish` and `subscribe`](#messages-of-your-own) |
| to ask another process something | [`ask`, `ask_all` and `answer`](#questions) |

A bot in one process with nothing next to it needs none of this.

## Set up

Add `discord.brokers` and `discord.redis` to your `package.blood`, with their grant, as in [Scaling](scaling.html#events-for-workers).

In `main`, provide the broker next to the rest: add `discord.redis.Broker(.{ url })` after `discord.Live`.

`url` is an address such as `redis://localhost:6379`. With `rediss://`, the connection is encrypted. [`Options`](../docs/discord-brokers.html#options) has the other settings, such as how often a message is tried.

If a process crashes, another one gets its messages after `retry_after_ms`, which is 30 seconds. So this must be longer than your slowest function takes.

If several processes answer people on Discord, also give them a store that they share, with `discord.Host` and `discord.redis.Live(url)` in place of `discord.Live`. Without it, each keeps to Discord's limits only for itself, and a command could be handled twice.

## Messages of your own

Here, a web shop tells the bot about orders. A message is any type with `@derive(std.Json)`:

```rust
@derive(std.Json)
struct Order { number: u64, item: str }

/// In the web shop, which is another program.
fn sell(item: str) needs { discord.brokers.Broker } fails { discord.Error } {
    discord.brokers.publish("orders", Order { number: 1, item: item.clone() })?
}

/// In the bot.
fn announce(client: discord.Client, channel: discord.ChannelId, o: Order) needs { discord.Io } fails { discord.Error } {
    let _ = client.api().create_message(channel, "Order ${o.number}: ${o.item}")?
}

/// Runs the bot, and handles the orders next to it.
fn bot(client: discord.Client, channel: discord.ChannelId)
    needs { discord.Io, discord.brokers.Broker } fails { discord.Error } {
    let _ = all {
        client.run { ctx, c: Servers => try c.run(ctx) }?,
        discord.brokers.subscribe(client, "orders") { o: Order => try announce(client, channel, o) }?,
    }
}
```

- `"orders"` is the topic. One process gets each message, however many of them subscribe.
- If the bot isn't running, the messages wait.
- If your function fails, the message comes again after 30 seconds, three times in all. After that it is dropped, and the [observer](scaling.html#a-log-of-your-own) hears of it.
- `subscribe` handles one message after the other. Write `at_once: 8` after the topic to handle several at the same time. They then lose their order.
- `client.stop()` ends `subscribe`, `work`, `forward` and `answer`, after what they are doing.

If another program should also see the messages, such as one that writes them to a file, give it a `group` of its own in the options. Each group gets every message.

## Questions

A bot in several processes has no single place that knows all of its servers. So ask every process:

```rust
/// Passes events on, and tells how many servers this process has.
fn gateway(client: discord.Client) needs { discord.Io, discord.brokers.Broker } fails { discord.Error } {
    let _ = all {
        discord.brokers.forward(client)?,
        discord.brokers.answer(client, "servers") { _: str => .Ok(client.guild_ids().len()) }?,
    }
}

/// Shows how many servers the bot is in
@derive(discord.SlashCommand, Copy)
struct Servers {}

fn Servers.run(_: Servers, ctx: discord.Context) needs { discord.Io, discord.brokers.Broker } fails { discord.Error } {
    // The others may take longer than the three seconds that Discord waits.
    ctx.defer_reply()?
    let parts: discord.brokers.Answers<u64> = discord.brokers.ask_all("servers", "")?
    let count: u64 = 0
    for part in parts.answers { count += part }
    let rest = if parts.missing > 0 { ", and those of ${parts.missing} processes that didn't answer" } else { "" }
    ctx.reply("I'm in $count servers$rest.")?
}
```

- `ask_all` asks every process that answers on the topic, and `ask` only one of them. `ask` returns `.None` if there is no answer.
- Both wait up to 5 seconds, or as long as `timeout_ms:` says. If nobody is there, they return at once. A process that is busy or hangs counts as `missing`.
- The question and the answer are types with `@derive(std.Json)`, text or numbers. This question has nothing to say, so it is an empty text.
- `ask_all` is also the way to tell every process something, such as to load its settings again.

## What you can rely on

**A message arrives at least once.** `publish` returns when the broker has it, and it stays there until your function is done. It can come twice, for example if a process crashes right after your function has returned. So make sure that nothing bad happens then: save things under the number of the order, not under a new one.

**A question is handled once at most.** If the process that has it crashes, there is no answer.

**Messages can get lost** in these cases:

- More than 10,000 wait in a topic. The oldest go first. `max_length` changes the number.
- Redis loses its data. It can lose the last second if the machine crashes, even [with a file](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/).
- `publish` fails, and you ignore that. `forward` tries for a minute, and then tells the observer what it dropped.

**If the broker is away,** all of this waits and connects again by itself. The log says so once a minute.

Whoever can write to the broker can give your bot commands. Let only your own programs use it.

## Test it

[`discord.brokers.Memory`](../docs/discord-brokers.html#memory) is a broker inside the test:

```rust
test "/servers adds up what the processes say" {
    provide { discord.Live, tls.Disabled, discord.brokers.Memory } {
```

`discord.brokers.Broker.next("orders", 1, 0)?` gives you the next message of a topic, to see what your bot has published.

Next: [Commands over HTTP](http-interactions.html)
