# Roadmap

Last changed on 1 January 2027, before 0.7.1.

| Version | What came |
|---|---|
| 0.5.0 | `discord.voice`, and the website |
| 0.5.1 | `discord.kit`, far less memory and processor time, and benchmarks |
| 0.6.0 | `discord.brokers` and `discord.rpc`. Button ids and permission checks moved from core to the kit |

The rule stays: the SDK owns Discord's mechanics, and the bot owns what users see. Everything new is a package of its own, so a bot that doesn't need it doesn't pay for it. The core never depends on any of them.

## 1. `discord.voice` (0.5.0)

Built: joining, moving and leaving, Opus audio from files and from the bot, reconnecting, and end-to-end encryption through Discord's [libdave](https://github.com/discord/libdave). `docs/guides/voice.md` shows it.

**What was decided on the way**

- **libdave is a file of its own, loaded when the bot starts.** Its releases have only shared libraries. A static build works, but takes a C++ toolchain and about five minutes for each system, and we would have to host the results. Loading it also avoids Blood's rules for library paths, which don't work for a package that was fetched from Git.
- **`join_voice` in core gives out the voice server's token and endpoint,** so a bot can use Lavalink instead. Shoukaku and other clients for it need nothing more from a library.
- **Queues, volume, playlists and leaving an empty channel stay with the bot.** Every open music bot that we read does them in its own way.

- **What is received stays Opus.** The library hands over each packet with who said it and what is missing. Decoding, mixing, files and speech recognition stay with the bot.

**Built since:** receiving audio, with `discord.voice.listen`. It was tried on the real Discord on 30 December 2026.

**Later:** volume, encoding and decoding (all need libopus), seeking, video, Windows.

## 2. A fair share of handlers

One busy server can take all 32 handlers today. Limit each server to a part of them, such as 8, while others wait. One option, with a default. This belongs in core, because the bot doesn't control the queue.

## 3. `discord.kit` (0.5.1)

Built: ready-made parts that core leaves out on purpose. Opinionated, optional, and written only with the public API, so that anyone can copy one and change it. `docs/guides/kit.md` shows them.

**Later, if somebody needs them:** doing something after a while, which needs a place that survives a restart, and durations such as `2h` as an option.

## 4. `discord.rpc` (0.6.0)

Talks to the Discord app on the same computer, over its local socket: Rich Presence, and what the app allows after the user agrees. This is for desktop programs, not for bots. It shares only types with core. `docs/guides/rpc.md` shows it.

**What was decided on the way**

- **On Windows, Discord listens on a named pipe.** Blood can't open one, so the package names seventeen functions of Windows itself, with overlapped reads and writes so that waiting for events neither polls nor holds up commands. Nobody has tried it with the real app yet.
- **It has no C.** Blood's own service for Unix sockets opens the connection on macOS and Linux. The program hands over both, with `provide { std.sys.Host, discord.rpc.Live }`.
- **The client remembers the activity, the subscriptions and the login,** and sets them again after Discord was restarted. That is where users of other libraries have most trouble.

## 5. `discord.brokers` (0.6.0)

Passes events, messages of the bot's own, and questions with an answer between processes. `docs/guides/brokers.md` shows it.

**What was decided on the way**

- **Each broker is in a package of its own,** so a bot loads only the one that it uses. Redis is in `discord.redis`. RabbitMQ comes later, built on [amqp.blood](https://github.com/infinitytmbots/amqp.blood).
- **A broker is a layer that `main` provides,** like the store. So the bot's code is the same for each, and tests use `discord.brokers.Memory`.
- **`Publisher` and `Subscriber` in `discord.redis` stay.** They are what `discord.redis.Broker` is made of, and both use the same stream.
- **Messages arrive at least once, and questions once at most.** A question is of no use to anybody after its time is up.

## 6. Website (0.5.0)

Built: the start page at `/`, the guides at `/guides/`, and the reference at `/docs/`, with menus for the package and the version, from 0.4.0 on. Old addresses redirect. `tools/api/README.md` says how a version's reference is kept.

## Smaller things

- First responses should also respect the stop after too many refused requests.
- The fake should answer `GET /users/@me`, so that `try` can run `/ticket` from the guide.

## Order

To be decided: the smaller things, the fair share of handlers, and more for voice.
