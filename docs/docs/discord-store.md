---
title: discord.store
description: "Reference for discord.store in Blood: what a bot remembers, in memory."
nav_order: 5
nav_exclude: true
redirect_from: /reference/discord-store.html
---

<!-- Written by tools/api. Change the comments in the code instead. -->

{% raw %}

# discord.store

Guide: [Scaling](../guides/scaling.html)

What a bot remembers, in memory.

**Contents:** [`Store`](#store), [`Error`](#error), [`Config`](#config), [`Memory`](#memory), [`Bounded`](#bounded)
{: .contents }

<h2 id="store">Store</h2>

```rust
pub shareable service Store {
    fn get(key: str) -> Option<str> fails { Error }
    /// Like `get` for each, in the same order. They may be asked for at once, and don't have to be of the same moment.
    fn get_many(keys: Vec<str>) -> Vec<Option<str>> fails { Error }
    fn set(key: str, value: str, ttl_ms: u64) fails { Error }
    /// Writes independent cache entries with one lifetime. They may be pipelined.
    fn set_many(entries: Vec<(str, str)>, ttl_ms: u64) fails { Error }
    /// Returns false, and changes nothing, if the key is there.
    fn set_if_absent(key: str, value: str, ttl_ms: u64) -> bool fails { Error }
    /// Adds one to the count, or to `used` if that is more, and returns the result. A key has one value, so a
    /// number that was set counts on. Only the call that makes the key sets when it disappears. Fails if
    /// the key holds something that isn't a number.
    fn increment(key: str, ttl_ms: u64, used: u64) -> u64 fails { Error }
    fn delete(key: str) fails { Error }
    /// Like `delete` for each. They may be pipelined.
    fn delete_many(keys: Vec<str>) fails { Error }
}
```

A small key-value store.

The client keeps servers and channels in it, and what processes of one bot must share: how many
requests were sent this second, who may connect next, and where a session left off.
[`Memory`](#memory) is enough for one process. The `discord.redis` package has one for several.

To write your own, implement these operations as a layer. Each key update must be atomic. Entries
disappear after `ttl_ms` milliseconds, and may disappear earlier if room is needed, but those
made with `set_if_absent` and `increment` must stay until then.

<h2 id="error">Error</h2>

```rust
pub struct Error { pub reason: str }
```

The store couldn't be reached, or refused.

<h2 id="config">Config</h2>

```rust
pub struct Config {
    pub max_entries: u64 = 100_000,
    /// Keys and values together, compressed as they are kept, and without overhead.
    pub max_bytes: u64 = 67_108_864,
}
```

How much [`Bounded`](#bounded) holds before it drops what was used least recently. Locks and counts come on top, because they
must stay until their time is up.

<h2 id="memory">Memory</h2>

```rust
pub layer Memory: Store needs { std.sys.Clock }
```

Keeps everything in this process's memory, up to the limits in [`Config`](#config).

<h2 id="bounded">Bounded</h2>

```rust
pub layer Bounded(config: Config): Store needs { std.sys.Clock }
```

Like [`Memory`](#memory), with your own limits.

{% endraw %}
