# Changelog

The packages share a version. Upgrade the client and workers together when the store format changes.

## 0.3.0

For Blood 0.0.22. The types come from Discord's own description now, and follow it by themselves. This breaks some code written for 0.2.0. For example, `m.kind == 19` is now `m.kind is .Reply`. The compiler finds these places, and [the migration guide](docs/migrating.md) shows what to write instead.

### Types and requests

- Discord's OpenAPI file and gateway documentation now supply most types, enums, flags and events. They have about 90 more fields. Team member permissions keep Discord's original strings, including `*`.
- What Discord writes as a number or a word has names, such as `MessageType`, `VerificationLevel` and `TeamRole`. A value that this version doesn't know is `Other`.
- Flags are sets: `m.flags.contains(.Ephemeral)`, `MessageFlags.of([..])`, `with` and `without`.
- `client.rest()` adds methods for Social SDK lobbies and provisional accounts, OpenID Connect, GitHub and Slack webhooks, the server guide, and users interested in individual occurrences of scheduled events. See [API coverage](docs/security-and-limits.md#connections-and-api-coverage) for exceptions.
- `discord.widget_image_url` is the picture of a server's widget.
- A `null` that Discord's description doesn't mention counts as a missing field, instead of costing the bot the whole event or answer.
- A refusal with status 429 stops all requests only if it has `X-RateLimit-Global: true`, as in nirn-proxy. Any other only holds back its route.
- `discord.data_uri` doesn't take a WAV file for a WebP picture any more.
- Every day, a job compares the library with Discord's API, and opens a pull request with a new version if something has changed.

### Intents

- The client asks for the intents that the bot needs. `Options.intents` is `.Auto`, or `.Only([..])` to choose them.
- In an enum with `@derive(discord.Events)`, a variant with the name of an event takes that event: `MessageCreate(discord.Message)`.
- If a privileged intent is needed and turned off, the error says for what, and which switch it is. A bot that would get messages without their text says so when it starts.

### Shards

- With `Shards.Auto`, a growing bot can add shards while it runs. If a new shard fails before all are ready, the old ones keep running. `Options.reshard` says when. `client.shard_count()` is new.
- A bot that Discord refuses for having too few shards reconnects with more instead of stopping. If it has no logins left for that, it stops with `Error.SessionLimit`, which says when it can connect again.

### Cache

- `Options.cache_rules` leaves out fields of a kind, or sets how long entries stay.
- A `discord.CacheFilter` decides about each item.
- Stores have `delete_many`.

### Testing

- `FakeApi` refuses a body that isn't JSON, as Discord does.
- `blood run -- try` also shows layouts, pictures and files. `fake.reply()` has the names of the `files`.

### Agents

- [A skill](skills/discord-blood/SKILL.md) tells coding agents how to write a bot, try it and test it without a token.

## 0.2.0

For Blood 0.0.21. Slash commands, buttons and forms are enums now, and `discord.run` starts a bot. Everything but `discord.redis` is one package. This breaks code written for 0.1.0: see [Moving from 0.1.0](docs/migrating.md).

### Commands

- `@derive(discord.Commands)` makes an enum the bot's commands, with options, limits, choices, subcommands, groups, and commands in the menus of users and messages. The compiler refuses what Discord would refuse, and a `match` that forgets a command.
- `@derive(discord.Components)` does the same for buttons and menus, and keeps their state in the `custom_id`. `@derive(discord.Modals)` is for forms, and `@derive(discord.Choices)` for fixed choices.
- `@derive(discord.Events)` puts these into one enum, together with `discord.Autocomplete` and `discord.Event`.
- Permissions of the person and the bot, `guild_only`, `dm_only`, `owner_only` and `cooldown` are checked before your function runs. `fail .Refused("..")` tells the person why not. Other errors are logged, and the person only reads that something went wrong.
- Commands are registered when the bot starts, but only if they changed. Commands that the bot doesn't have are left alone. `Options.register` picks a test server or turns this off, and `client.register` does it by hand.
- `flatten` puts commands from the enums of several files into one list. A name that is there twice doesn't compile.
- `discord.CommandData` in the enum takes commands that aren't in it.
- `Options.translations` translates commands and what the bot says by itself.

### Running

- `discord.run` reads `DISCORD_TOKEN`, connects, registers and handles events. Its result is the program's exit status.
- `blood run -- try /command` uses a command without a token, and `blood run -- check` tests the login without changing anything.
- Common errors say what to do, such as for a wrong token, an intent that isn't turned on, or an answer that came too late.
- `client.run` handles up to 32 events at once instead of one after the other: see `Options.concurrency`. The old way is `client.for_each_event`.
- `discord.Context` answers commands, clicks, forms and messages, and remembers whether there was an answer.
- `discord.serve` takes interactions over HTTP, `Subscriber.work` handles events from Redis, and `Publisher.forward` puts them there. The handler is the same everywhere.
- `Publisher.forward` waits up to a minute for Redis instead of dropping events.
- A command, click or form that arrives twice through Redis or HTTP is handled once.

### Testing

- `fake.run("/ban who:500") { .. }` types a command, and `fake.reply()` is what the bot said. `fake.context()`, `fake.submit`, `fake.typing`, `fake.form()`, `fake.suggestions()` and `fake.allow` are new.

### Guides

- The guides start from an empty folder and go step by step. There are pages for a database, hosting, troubleshooting, and for those who know discord.js, discord.py or poise.

### Changed

- `discord.model`, `discord.rest`, `discord.gateway` and `discord.store` are part of the package `discord`, which needs four grants instead of seven. Types are called `discord.User` instead of `discord.model.User`. The package needs `.Env` for `DISCORD_TOKEN` and `.Stdio` for its log.
- `ClientOptions` is `Options`. `Button.new` takes an enum or a text as its id.
- `create_response` can leave out the message in its result, and `get_global_commands` and `get_guild_commands` can ask for translations.
- `discord.Io` includes `std.sys.Stdio`, so that handlers can print.
- `FakeGateway` can refuse a login with `Fault.RefuseLogin`.

## 0.1.0

First release for Blood 0.0.20. The [ping bot](https://github.com/infinitytmbots/discord.blood/tree/v0.1.0/examples/ping) registers a single server command separately from startup. It no longer replaces global commands when it connects.

### Client and gateway

- `discord` runs shards, dispatches events and caches servers, channels, members, messages, voice states and presences. `discord.Fake` records requests in offline tests.
- `discord.gateway` handles login, heartbeats, compression, close codes and session resume for a single shard. Scheduled heartbeats continue while reads are paused.
- `discord.store` keeps state in memory. `discord.redis` shares it across processes and can deliver events to workers.

### Messages and requests

- `discord.model` includes commands, interactions, permissions, intents, typed and raw events, and HTTP signature verification. Received messages retain file names, sizes, component and audio previews, media details and content scanning flags. The fake echoes sent components.
- `discord.rest` covers HTTP requests, webhooks, uploads and OAuth2. It limits requests per route and per bot, bounds retries and shares invalid-request counts. Requests that triggered a ten-minute pause expire from the count before traffic resumes.
- REST clients can upload invite target lists as CSV. Public OAuth2 clients can exchange codes with PKCE and refresh tokens without sending a client secret.

### Upgrading an earlier checkout

- `fetch_members` delivers its chunks directly to the caller. Use `request_guild_members` to receive chunk events in the main loop.
- The [ban example](https://github.com/infinitytmbots/discord.blood/blob/v0.1.0/docs/examples.md#commands-with-options) accepts either a user or a user ID and checks current permissions in both cases.
- `MessageUpdate` and `MessageCreate` both carry a `Message`. Localization maps on commands, options and choices are optional.
- Client gateway command helpers return a boolean. Check it or explicitly discard the result. Set `ignore_events` only for dispatches your code and caches do not need.
- Custom store layers now implement `increment_from` and `set_many`. Existing cache records will miss until refreshed. Use the same revision across workers.

---

[Versioning](https://semver.org/) · Minor releases may break compatibility before 1.0.
