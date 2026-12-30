---
title: discord.redis
description: "Reference for discord.redis in Blood: what the processes of a bot share, and the broker for Redis."
nav_order: 7
nav_exclude: true
version: 0.6.1
search_exclude: true
sitemap: false
canonical_url: https://discord.bloodpkgs.org/docs/discord-redis.html
---

<!-- Kept by tools/api from 0.6.1. -->

{% include old_version.html %}

{% raw %}

# discord.redis


What a bot that runs in several processes needs in Redis.

- [`Live`](#live) is the store that its processes share.
- [`Publisher`](#publisher) and [`Subscriber`](#subscriber) hand events from the process with the gateway connection to
  others that handle them.
- [`Broker`](#broker) does so too, through `discord.brokers`, which also carries the bot's own messages and
  questions. Take this one for something new.

**Contents:** [`Broker`](#broker), [`STREAM`](#stream), [`Publisher`](#publisher), [`SubscriberOptions`](#subscriberoptions), [`Delivery`](#delivery), [`Subscriber`](#subscriber), [`Live`](#live), [`Io`](#io)
{: .contents }

<h2 id="broker">Broker</h2>

```rust
pub layer Broker(options: discord.brokers.Options): discord.brokers.Broker needs { std.sys.Net, std.sys.Dns, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots, discord.Observer, }
```

Carries the messages of `discord.brokers` through the Redis server at `url`, which can be the one of [`Live`](#live).

```rust
provide { discord.Host, discord.redis.Live(url), discord.redis.Broker(.{ url: url.clone() }) } { .. }
```

Each topic is a stream, called `discord:reminders` for the topic `reminders`. Questions go through lists, and need
Redis 6 or newer. It connects when it is first used, and again after a broken connection. Each topic that a process
reads takes two connections.

Redis answers before a message is on disk. If the server itself crashes, it can lose the last ones, depending on its
`appendfsync` setting.

<h2 id="stream">STREAM</h2>

```rust
pub const STREAM: str = "discord:events"
```

The stream that is used if you don't name another.

<h2 id="publisher">Publisher</h2>

```rust
pub struct Publisher {}  // private fields
```

Puts events into a stream, for [`Subscriber`](#subscriber)s in other processes.

```rust
let client = discord.Client.new(token, discord.Options { raw: true })?
defer client.close()
let events = discord.redis.Publisher.new(url)
defer events.close()
events.forward(client)?
```

With `raw: true` the client doesn't read events but passes on their name and JSON. Tasks can share a
publisher.

<h3 id="publisher-new">Publisher.new</h3>

```rust
pub fn Publisher.new(url: str, stream: str = STREAM, max_length: u64 = 10_000) -> Publisher
```

Prepares a publisher for the server at `url`. The stream keeps about the last `max_length`
events: if workers fall further behind, they miss some. It connects when it is first used.

<h3 id="publisher-publish">Publisher.publish</h3>

```rust
pub fn Publisher.publish(p: Publisher, name: str, json: str) needs { Io } fails { discord.store.Error }
```

Adds an event. `name` is Discord's, such as `MESSAGE_CREATE`.

If the connection breaks at the wrong moment, the event can be there twice.

<h3 id="publisher-forward">Publisher.forward</h3>

```rust
pub fn Publisher.forward(p: Publisher, client: discord.Client) needs { discord.Io, Io } fails { discord.Error }
```

Runs the gateway connection and passes every event on, in order, until `discord.Client.stop`.

If Redis can't be reached, this waits for it, up to a minute for each event. Meanwhile the connection
stays open and events queue up. After `stop`, each event that is left gets one try. The observer hears
of an event that is given up, as `discord.Notice.NotPublished`.

<h3 id="publisher-close">Publisher.close</h3>

```rust
pub fn Publisher.close(move p: Publisher) needs { std.sys.Net, std.sys.Poll }
```

Closes the connection.

<h2 id="subscriberoptions">SubscriberOptions</h2>

```rust
pub struct SubscriberOptions {
    /// The one that the Publisher fills.
    pub stream: str = STREAM,
    /// Each group gets every event, and each event goes to one worker of the group.
    pub group: str = "workers",
    /// After how long without Subscriber.ack another worker gets the event, because this one may
    /// have crashed. Longer than handling an event ever takes.
    pub retry_after_ms: u64 = 30_000,
    /// How often an event is handed out before it is dropped, so that one that crashes every worker
    /// doesn't come back forever. The observer hears of it, as `discord.Notice.GaveUp`.
    pub max_tries: u64 = 3,
    /// Stop fetching until this worker acknowledges or releases some of its deliveries.
    pub max_open: u64 = 1024,
}
```

How a [`Subscriber`](#subscriber) reads.

<h2 id="delivery">Delivery</h2>

```rust
pub struct Delivery {
    /// Its place in the stream.
    pub id: str,
    /// Such as `MESSAGE_CREATE`.
    pub name: str,
    /// The event as Discord sent it.
    pub json: str,
    /// How often a worker got it, this time included. More than 1 means that a worker had it before, and
    /// may have done some or all of it.
    pub tries: u64 = 1,
}
```

An event from the stream. `discord.Event.from_json` reads it.

<h2 id="subscriber">Subscriber</h2>

```rust
pub struct Subscriber {
    // private fields
}
```

Takes events out of the stream that a [`Publisher`](#publisher) fills.

```rust
let events = discord.redis.Subscriber.new(url, "worker-1")
defer events.close()
events.work(client) { ctx, command => try on_command(ctx, command) }?
```

[`Subscriber.next`](#subscriber-next) and [`Subscriber.ack`](#subscriber-ack) do the same step by step. An event can come twice, after a
crash or a broken connection: `Delivery.tries` says so. Tasks can share a subscriber.

<h3 id="subscriber-new">Subscriber.new</h3>

```rust
pub fn Subscriber.new(url: str, name: str, options: SubscriberOptions = SubscriberOptions {}) -> Subscriber
```

Prepares a subscriber for the server at `url`. `name` must be different in every process of the
group, and best stays the same after a restart. It connects when it is first used.

<h3 id="subscriber-close">Subscriber.close</h3>

```rust
pub fn Subscriber.close(move s: Subscriber) needs { std.sys.Net, std.sys.Poll }
```

Closes the connections. Events that weren't acknowledged go to other workers later.

<h3 id="subscriber-work">Subscriber.work</h3>

```rust
pub fn Subscriber.work<A: discord.Events, E: std.Show>(s: Subscriber, client: discord.Client, on: (discord.Context, A) -> Result<(), E>) needs { discord.Io, Io } fails { discord.Error }
```

Handles events with your function, as `discord.cli.run` does, until `discord.Client.stop`. The client only
sends requests, and never connects.

Up to `discord.Options.concurrency` events are handled at once. An event is acknowledged when your
function has returned, also if it failed, because doing it again could post something twice.

If the worker crashes before that, another one gets the event after
`SubscriberOptions.retry_after_ms` and handles it again, so what your function does must be safe to
repeat. A command, click or form is the exception: it is handled by the first worker that takes it,
because Discord takes one first answer only, so it stays unanswered if that worker crashed first.
The observer hears of every event that comes again, as `discord.Notice.Repeated`.

<h3 id="subscriber-next">Subscriber.next</h3>

```rust
pub fn Subscriber.next(s: Subscriber, wait_ms: u64) -> Option<Delivery> needs { Io, discord.Observer } fails { discord.store.Error }
```

Waits up to `wait_ms` for an event. Call [`Subscriber.ack`](#subscriber-ack) when it is done.

<h3 id="subscriber-ack">Subscriber.ack</h3>

```rust
pub fn Subscriber.ack(s: Subscriber, d: Delivery) needs { Io } fails { discord.store.Error }
```

Says that an event is done, so that no other worker gets it.

<h3 id="subscriber-retry">Subscriber.retry</h3>

```rust
pub fn Subscriber.retry(s: Subscriber, d: Delivery)
```

Leave the event pending for another attempt, including by this same worker.

<h2 id="live">Live</h2>

```rust
pub layer Live(url: str): discord.store.Store needs { std.sys.Net, std.sys.Dns, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots }
```

Keeps everything in the Redis server at `url`, such as `redis://localhost:6379`, or
`rediss://user:password@host` for TLS.

Provide it instead of the store in memory, in every process of the bot:

```rust
provide { discord.Host, discord.redis.Live(url) } { .. }
```

It connects when it is first used, and again after a broken connection. The server must be one
that only your bot can reach: whoever can write to it can hold them up.

<h2 id="io">Io</h2>

```rust
pub bundle Io = { std.sys.Net, std.sys.Dns, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots }
```

What this package needs. `discord.Host` has all of it.

{% endraw %}
