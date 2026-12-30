---
title: discord.brokers
description: "Reference for discord.brokers in Blood: events, messages and questions between the processes of a bot."
nav_order: 6
nav_exclude: true
redirect_from: /reference/discord-brokers.html
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord.brokers

Guide: [Messages between processes](../guides/brokers.html)

Lets the processes of a bot talk to each other.

- [`forward`](#fn-forward) passes the events of the gateway on, and [`work`](#fn-work) handles them in other processes.
- [`publish`](#fn-publish) and [`subscribe`](#fn-subscribe) do the same with messages of your own.
- [`ask`](#fn-ask) and [`ask_all`](#fn-ask_all) put a question to other processes, and [`answer`](#fn-answer) answers it.

A broker carries it all: `discord.redis.Broker` for Redis, or [`Memory`](#memory) for tests. Provide one in `main`, next to
the rest:

```rust
provide {
    discord.Host, tls.awslc.Sys, tls.awslc.Live, discord.redis.Live(url), discord.redis.Broker(.{ url: url.clone() }),
} { .. }
```

**Contents:** [`Options`](#options), [`Message`](#message), [`Delivery`](#delivery), [`Question`](#question), [`Replies`](#replies), [`Broker`](#broker), [`EVENTS`](#events), [`forward`](#fn-forward), [`work`](#fn-work), [`Memory`](#memory), [`publish`](#fn-publish), [`HandleOptions`](#handleoptions), [`subscribe`](#fn-subscribe), [`AskOptions`](#askoptions), [`ask`](#fn-ask), [`Answers`](#answers), [`ask_all`](#fn-ask_all), [`answer`](#fn-answer)
{: .contents }

<h2 id="options">Options</h2>

```rust
pub struct Options {
    /// Where the server is, such as `redis://localhost:6379`.
    pub url: str,
    /// What the names on the server start with. Give each bot its own if several share a server.
    pub prefix: str = "discord",
    /// Each group gets every event and message, and one process of the group handles it. Another program that also
    /// wants to see them, such as one that counts events, takes another group. A new
    /// group also gets what the server still has.
    pub group: str = "workers",
    /// How often a message is handed out before it is dropped, so that one that crashes every worker doesn't come back
    /// forever. The observer hears of it, as `discord.Notice.GaveUp`. When a process crashes, this counts for
    /// everything that it was working on. From 1 to 20.
    pub max_tries: u64 = 3,
    /// How long a message rests after your function failed. In Redis, also how long until another process gets the
    /// messages of one that crashed, so it must be longer than your slowest function takes.
    pub retry_after_ms: u64 = 30_000,
    /// About how many messages a topic keeps. If the workers fall further behind, they miss the oldest.
    pub max_length: u64 = 10_000,
}
```

Settings of a broker. All processes of a bot need the same, apart from `group`.

<h3 id="options-check">Options.check</h3>

```rust
pub fn Options.check(o: Options) fails { discord.Error }
```

Fails if a broker can't work with these names. The brokers do this themselves.

<h2 id="message">Message</h2>

```rust
pub struct Message {
    pub name: str = "",
    /// The event or message itself.
    pub json: str,
}
```

Something to send. Only a message that is an event has a `name`, such as `MESSAGE_CREATE`.

<h2 id="delivery">Delivery</h2>

```rust
pub struct Delivery {
    /// Where it was sent to.
    pub topic: str,
    /// How the broker calls it.
    pub id: str,
    /// Discord's name for the event, or empty.
    pub name: str = "",
    /// The event or message itself.
    pub json: str,
    /// How often it was handed out, this time included. More than 1 means that a process had it before, and may have
    /// done some or all of it.
    pub tries: u64 = 1,
    /// How long ago it was sent, if that is known. Only interactions need it, because Discord waits 3 seconds.
    pub age_ms: Option<u64> = .None,
}
```

A message that has arrived.

<h2 id="question">Question</h2>

```rust
pub struct Question {
    /// Where it was asked.
    pub topic: str,
    /// What the answer is for.
    pub id: str,
    /// The question itself.
    pub json: str,
}
```

A question from another process.

<h2 id="replies">Replies</h2>

```rust
pub struct Replies {
    /// In no particular order.
    pub answers: Vec<str> = [],
    /// How many processes were asked and didn't answer in time, or failed.
    pub missing: u64 = 0,
}
```

What came back for a question, as JSON.

<h2 id="broker">Broker</h2>

```rust
pub shareable service Broker {
    /// Adds messages to a topic, in their order. Returns when the broker has all of them. If it fails, it may have
    /// some.
    fn publish(topic: str, messages: Vec<Message>) fails { discord.Error }
    /// Waits up to `wait_ms` for a message. This process works on up to `at_once` at the same time, and no more may be
    /// handed out to it.
    fn next(topic: str, at_once: u64, wait_ms: u64) -> Option<Delivery> fails { discord.Error }
    /// Says that a message is done.
    fn ack(d: Delivery) fails { discord.Error }
    /// Says that it isn't done. It comes again after Options.retry_after_ms, unless this was the last try.
    fn retry(d: Delivery) fails { discord.Error }
    /// Asks one process, or all of them, and collects what they answer. Returns at once if nobody is there to answer.
    fn ask(topic: str, json: str, everyone: bool, timeout_ms: u64) -> Replies fails { discord.Error }
    /// Waits up to `wait_ms` for a question. Whoever gets it is the only one, and never gets it again.
    fn next_question(topic: str, at_once: u64, wait_ms: u64) -> Option<Question> fails { discord.Error }
    /// Answers a question. `.None` says that there is no answer, so that nobody waits for it.
    fn reply(q: Question, json: Option<str>) fails { discord.Error }
    /// This process takes no more messages and questions from the topic. What it hasn't started goes to others.
    fn leave(topic: str)
    /// Looks after the connection for `wait_ms` while everybody may be busy.
    fn keep_alive(wait_ms: u64)
}
```

What a broker has to do. Bots use the functions of this package instead, and only tests and brokers of your own need
this.

Failures are `discord.Error.Network`, after which the caller tries again, or `discord.Error.Config` for what trying
again can't fix, such as an address that isn't one.

<h2 id="events">EVENTS</h2>

```rust
pub const EVENTS: str = "events"
```

The topic for events from the gateway.

<h2 id="fn-forward">forward</h2>

```rust
pub fn forward(client: discord.Client) needs { discord.Io, Broker } fails { discord.Error }
```

Runs the gateway connection and passes every event on, in order, until `discord.Client.stop`. [`work`](#fn-work) handles them
in other processes.

```rust
let client = discord.Client.new(token, discord.Options { raw: true })?
defer client.close()
discord.brokers.forward(client)?
```

With `raw: true` the client doesn't read events but passes on their name and JSON.

If the broker can't be reached, this tries for up to a minute, while the connection stays open and events queue up.
Then it drops those that it was sending, and the observer hears of each, as `discord.Notice.NotPublished`. After
`stop`, what is left gets one try.

<h2 id="fn-work">work</h2>

```rust
pub fn work<A: discord.Events, E: std.Show>(client: discord.Client, on: (discord.Context, A) -> Result<(), E>) needs { discord.Io, Broker } fails { discord.Error }
```

Handles the events that [`forward`](#fn-forward) passes on, with your function, as `discord.cli.run` does, until
`discord.Client.stop`. The client only sends requests, and never connects.

```rust
discord.brokers.work(client) { ctx, event => try on_event(ctx, event) }?
```

Up to `discord.Options.concurrency` events are handled at once. An event is done when your function has returned,
also if it failed, because doing it again could post something twice.

If the process crashes before that, another one gets the event and handles it again, so what your function does must
be safe to repeat. A command, click or form is the exception: it is handled by the first process that takes it,
because Discord takes one first answer only. For that, the processes need a store that they share. The observer
hears of every event that comes again, as `discord.Notice.Repeated`.

<h2 id="memory">Memory</h2>

```rust
pub layer Memory: Broker needs { std.sys.Clock, discord.Observer }
```

Keeps everything in the memory of this process, for tests, and to try things out in one process. What waits is lost
when the program ends.

```rust
provide { discord.Live, tls.Disabled, discord.brokers.Memory } {
    discord.brokers.publish("reminders", Reminder { user, text: "Tea" })?
    assert discord.brokers.Broker.next("reminders", 1, 0)? is .Some(d) && d.json.contains("Tea")
}
```

It has one group. A message that wasn't done comes again at once, three times in all.

<h2 id="fn-publish">publish</h2>

```rust
pub fn publish<T: std.Json>(topic: str, message: T) needs { Broker } fails { discord.Error }
```

Sends a message to a topic, where one process of each group handles it with [`subscribe`](#fn-subscribe). `message` is any type
with `@derive(std.Json)`.

```rust
discord.brokers.publish("reminders", Reminder { user: ctx.user().id, text })?
```

It returns when the broker has the message. It waits there if no process is running, but not longer than the broker
keeps it: see `Options.max_length`. If this fails, the message may have arrived all the same.

<h2 id="handleoptions">HandleOptions</h2>

```rust
pub struct HandleOptions {
    /// How many messages or questions this process handles at the same time.
    pub at_once: u64 = 1,
}
```

How [`subscribe`](#fn-subscribe) and [`answer`](#fn-answer) work.

<h2 id="fn-subscribe">subscribe</h2>

```rust
pub fn subscribe<T: std.Json, E: std.Show>(client: discord.Client, topic: str, options: HandleOptions = HandleOptions {}, on: T -> Result<(), E>) needs { discord.Io, Broker } fails { discord.Error }
```

Handles the messages of a topic with your function, until `discord.Client.stop`.

```rust
discord.brokers.subscribe(client, "reminders") { r: Reminder => try remind(client, r) }?
```

They are handled one after the other, or several at the same time with `at_once: 8` after the topic. One after the
other in a single process, they keep their order, except for those that come again.

If your function fails, if the message can't be read, or if the process crashes, the message comes again, up to
`Options.max_tries` times in all. It can also come twice without that, so make sure that nothing bad happens then.

<h2 id="askoptions">AskOptions</h2>

```rust
pub struct AskOptions {
    /// How long to wait for the answers.
    pub timeout_ms: u64 = 5000,
}
```

How [`ask`](#fn-ask) and [`ask_all`](#fn-ask_all) wait.

<h2 id="fn-ask">ask</h2>

```rust
pub fn ask<Q: std.Json, A: std.Json>(topic: str, question: Q, options: AskOptions = AskOptions {}) -> Option<A> needs { Broker } fails { discord.Error }
```

Puts a question to one of the processes that [`answer`](#fn-answer) on this topic. `.None` if there is no answer in time: nobody
is there, which is known at once, or the function that answers failed, or it took too long.

```rust
let servers: Option<u64> = discord.brokers.ask("servers", "")?
```

The question and the answer are any types with `@derive(std.Json)`, or text and numbers. Fails if the broker can't
be reached, or if the answer has another type.

<h2 id="answers">Answers</h2>

```rust
pub struct Answers<A> {
    /// In no particular order.
    pub answers: Vec<A>,
    /// How many processes were asked and didn't answer in time, or failed. A sum of the answers is too small then.
    pub missing: u64,
}
```

What the processes answered.

<h2 id="fn-ask_all">ask_all</h2>

```rust
pub fn ask_all<Q: std.Json, A: std.Json>(topic: str, question: Q, options: AskOptions = AskOptions {}) -> Answers<A> needs { Broker } fails { discord.Error }
```

Puts a question to every process that [`answer`](#fn-answer)s on this topic, and waits until all have answered or the time is
up.

```rust
let parts: discord.brokers.Answers<u64> = discord.brokers.ask_all("servers", "")?
```

This is also the way to tell every process something, such as to forget what it has cached.

<h2 id="fn-answer">answer</h2>

```rust
pub fn answer<Q: std.Json, A: std.Json>(client: discord.Client, topic: str, options: HandleOptions = HandleOptions {}, on: Q -> Result<A, discord.Error>) needs { discord.Io, Broker } fails { discord.Error }
```

Answers the questions on a topic with your function, until `discord.Client.stop`. Run it next to the rest of the
process:

```rust
scope {
    let answers = fork { discord.brokers.answer(client, "servers") { _: str => .Ok(client.guild_ids().len()) }? }
    discord.brokers.forward(client)?
}
```

Questions are answered one after the other, or several at the same time with `at_once: 8` after the topic. A
question is handled once at most: if the process crashes meanwhile, whoever asked gets no answer. If your function
fails, they get none either, and the observer of this process hears why, as `discord.Notice.Dispatched`.

{% endraw %}
