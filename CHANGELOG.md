# Changelog

The packages share a version. Upgrade the client and workers together when the store format changes.

## 0.7.1

For Blood 0.0.30. Bots need no change in their code, only the new Blood: see [the migration guide](docs/guides/migrating.md).

### Added

- **Look at what your bot sends.** `blood run -- try --json /command` writes the command and what the bot sent as JSON, and `fake.transcript()` does the same in a test. [BludCord](https://github.com/binoverfl0w/bludcord), a separate and optional program, can draw it as a picture, so that you or an AI agent can check it without Discord. Its releases can't do that yet, only a branch. See [the guide](docs/guides/testing.md#see-what-it-looks-like).
- **`discord.rpc` works on Windows,** through the named pipe on which Discord listens there. It hasn't been tried with the real app yet ([#17](https://github.com/infinitytmbots/discord.blood/issues/17)).
- A model check of the tasks that read shards and handle events. See [what has been tested](docs/guides/security-and-limits.md#what-has-been-tested).

### Changed

- **Blood 0.0.30 is needed.** On Macs and on Linux with arm64, it needs a newer Clang: version 18, or 17 from Apple.
- **Programs with `discord.rpc` need two small changes:** `allow_ffi: true` in `package.blood`, and `discord.rpc.Live` next to `std.sys.Host`. See [the migration guide](docs/guides/migrating.md). Bots aren't affected.
- Reading from the memory store is a bit faster, because the dictionary to unpack entries is made only once ([#19](https://github.com/infinitytmbots/discord.blood/issues/19)).
- A bot without anything to do wakes up less often: four times a second for each shard, and not at all in `Client.serve`, `discord.voice.run` or between shards ([#16](https://github.com/infinitytmbots/discord.blood/issues/16)).

### Fixed

- A type with its own `impl discord.Events` never got an event that a variant below it takes, such as `MessageCreate(discord.Message)`. The variants are now tried from the top, as documented, if `wants` names the event.
- On a slow connection, events waited until all commands were sent, such as requests for members. A shard could also miss the answers to its heartbeats meanwhile, and reconnect.
- `max_wait_ms` also counted the pauses before a request is tried again, and the time that requests took. Now only waits for rate limits count, as documented. `timeout_total_ms` still limits everything.
- A status sent as JSON with `Shard.send` only kept to Discord's limit if it was written without spaces.
- A second `discord.voice.run` in one process took a second longer to end, and the tasks of calls that were over kept their memory until the bot stopped.
- `discord.gateway.FakeGateway` handed over events after the time to wait was up, which a real connection doesn't.
- After too many invalid requests, the client stops for ten minutes, but first answers to commands, clicks and forms still went out. They stop too now, and fail with `Error.RateLimited` ([#18](https://github.com/infinitytmbots/discord.blood/issues/18)).
- When a bot got more shards, one of the new ones could stay unread, and then the client couldn't stop either. This took very unlucky timing, and the new model check found it.
- For work on the library itself: the daily update of `tools/api` names requests written by hand if the type of an option changes, or whether it is required.

## 0.7.0

For Blood 0.0.28. **Every bot needs a small change,** because since Blood 0.0.27 the app chooses who does TLS: see [the migration guide](docs/guides/migrating.md).

### Added

- **`discord.voice.listen`** receives audio from a voice channel. `read` returns Opus packets with the speaker's id, the number of packets lost before each one and its arrival time. Decoding, mixing and recording are up to the bot. Join with `self_deaf: false` first. See [the guide](docs/guides/voice.md#listen).
- **`client.channels(guild)`** returns all channels of a server, from the cache or else from Discord. **`client.voice_states(guild)`** returns everyone in voice, from the cache only, and `.None` if the cache doesn't know. See [the guide](docs/guides/scaling.md#the-cache).
- **Buttons say who may click them.** Each variant of a `discord.kit.Components` enum needs `permission: .BanMembers`, for example, or `everyone`. The bot gets a `discord.kit.Clicked<Click>`, and only its `check(ctx)?` gives out the click. See [the guide](docs/guides/components.md#buttons-that-remember-something).
- `discord.gateway.Fault.NeverGreet` and `.IgnoreLogin`, for tests.
- The skill for agents says what the compiler's messages mean, and what the names from other libraries are called here.
- `discord.voice.fake_speech` simulates speech in tests.
- `discord.Notice.VoiceBehind`: the bot reads received audio too slowly, so the oldest packets are dropped.
- Model checks of the rate limiter, a gateway session and the cache. See [what has been tested](docs/guides/security-and-limits.md#what-has-been-tested).
- [examples/echo](examples/echo), a bot that repeats what someone says.
- All guides in [one file for AI tools](https://discord.bloodpkgs.org/llms-full.txt).

### Changed

- **`discord.Live` and `discord.Host` need a TLS layer next to them:** `tls.awslc.Sys, tls.awslc.Live` in `main`, and `tls.Disabled` in tests. `discord.Io` includes `tls.Tls`.
- The guides and examples use [AWS-LC](docs/guides/security-and-limits.md#tls), Amazon's TLS library, instead of Blood's own TLS. It needs about 1 MB more memory for each shard and voice call, so the choice is yours. We suggest it until Blood's own TLS has been audited.
- `discord.voice.join` with another `self_deaf` or `self_mute` now updates them if the bot is already in the channel. Before, it did nothing.
- `discord.Fake` and `blood run -- try` keep to Discord's three seconds: a first answer after that fails with `.TooLate`. Before, a bot that forgot `ctx.defer_reply()?` passed its tests. `fake.context()` needs `std.sys.Clock`, which `discord.Io` has.
- `package.blood` in the guides names the version of Blood, so that another one doesn't refuse the library.
- `discord.store.Store` has `get_many`, so that a list of channels takes two questions to Redis, however long it is. A store of your own needs it, too. See [the migration guide](docs/guides/migrating.md).
- A custom `discord.voice.Dave` needs two more functions, `hear` and `decrypt`. See [the migration guide](docs/guides/migrating.md).
- The fake gateway no longer names a new voice server if the bot joins the channel that it is already in, like Discord.
- The cache keeps voice states for 30 days instead of one. It no longer keeps archived threads, because Discord only lists active ones.
- With `discord.redis`, upgrade the client and workers together. With `resume_after_restart`, the lists of channels and voice users are complete only after the next new login.

### Fixed

- A shard could stay offline until a restart: if Discord never answered its login, if the address for resuming accepted connections and stayed silent, or if a session could never be resumed. It now tries again after a minute without an event, goes back to the usual address, and gives up a session after five connections that were of no use.
- Threads of a deleted channel stayed in the cache, and so did threads that were missing from Discord's list of active ones.
- Cached channels missed changes to their last pin, and cached threads missed changes to their member count.
- After a lost answer, the client could send one request more than the rate limit allows.
- A request that ran out of time while it waited for its turn could hold up its route until a restart.
- `client.channel` cached archived threads, which nothing keeps up to date, and kept a thread whose channel was deleted.
- After a move with other options, a call that lost its session rejoined with the options of the first `join`.

## 0.6.1

For Blood 0.0.26, which refuses to compile 0.6.0. Nothing else changed, and code for 0.6.0 works as before.

## 0.6.0

For Blood 0.0.25. A bot can be split over several processes with Redis, and programs can show Rich Presence. What a button means and who may click it is now up to the bot, so bots with buttons, forms or subcommand permissions have to change some code: see [the migration guide](docs/guides/migrating.md).

### Added

- **`discord.brokers`**, a new package that passes events, messages of your own and questions between the processes of a bot, through Redis. `forward` and `work` split a bot into a gateway process and workers, `publish` and `subscribe` hand work to another process or bring messages from another program, and `ask` and `ask_all` get answers, such as how many servers each process has. See [the guide](docs/guides/brokers.md).
- `discord.redis.Broker`, the broker for Redis. `discord.brokers.Memory` is one for tests.
- **`discord.rpc`**, a new package for games and desktop programs on macOS and Linux. It shows on the user's Discord profile what they are doing (Rich Presence), lets friends join a game, and has the commands that Discord allows to approved applications. See [the guide](docs/guides/rpc.md).
- `discord.kit.check_role`: before the bot gives someone a role, it checks that the role is below those of the person and the bot. Without it, moderators can use a bot to give out roles above their own.
- `discord.kit.cooldown` takes `uses: 3` for several uses in the time, and `per: .Everyone`.
- `discord.Notice.BrokerFailed`: a process can't read from its broker, and tries again.
- [examples/presence](examples/presence), a timer that shows on Discord what you are working on.
- The [benchmarks](docs/guides/benchmarks.md) also have D++, Discord.Net and Concord.
- `Click(discord.ComponentData)` and `Form(discord.ModalData)` in an enum with `discord.Events` take clicks and forms as Discord sends them. Until now this needed `Event(discord.Event)`.

### Changed

- **The enums for buttons and forms are in `discord.kit`**: `discord.Components` is now `discord.kit.Components`, and `discord.Modals` is `discord.kit.Modals`. What the id of a button means is up to the bot, so the library leaves it alone. The ids are the same, so buttons in old messages still work. See [the migration guide](docs/guides/migrating.md).
- **Permissions of subcommands, buttons and forms are for the bot to check**, with the new `discord.kit.check_permission(ctx, .BanMembers)?`. Discord doesn't check them, and the library no longer does it on its own. The compiler refuses `permission`, `guild_only` and `dm_only` there, so no check gets lost. Over a whole command they work as before. `discord.Blocked`, `discord.Rules` and `Outcome.Blocked` are gone.
- `discord.kit.Error` has two new variants, `MissingPermission` and `RoleNotGivable`.
- `client.deleted_message` is gone. `ctx.before()` has the message when it is deleted, and how long to remember it is up to the bot.
- `discord.custom_id(x)` is gone. Write `x.custom_id()`.
- `fake.run` refuses a command that Discord wouldn't show in a server, or in direct messages.
- The value of a choice can have a `:`.
- Workers with `discord.redis` fetch as many events at once as they have hands free, and acknowledge several at once. The further away Redis is, the more this helps.
- The text of `discord.Error.Network` is `the connection failed`, not `can't reach Discord`, because it can also be another server.

### Fixed

- `discord.redis.Subscriber.ack` tells the real reason to everyone whose acknowledgement went out together and failed.

## 0.5.1

For Blood 0.0.25. This release is about speed and memory. Code for 0.5.0 works as before.

### Added

- **`discord.kit`**, a new package of ready-made parts for bots: cooldowns, questions with a button, role checks, pages, a `/help`, and answers when something fails. See [the guide](docs/guides/kit.md).
- [Benchmarks](docs/guides/benchmarks.md) against discord.js, Discordeno, Twilight and Serenity, with simulated traffic. Anyone can repeat them: see [benchmarks](benchmarks).
- `needed` in `discord.gateway.Config`: the events that a shard has to read.

### Changed

- **An event takes about a seventh of the processor time**: 3.9 µs instead of 26 µs in our benchmark. One process handles 990,000 events per second instead of 129,000.
- `client.run` calls your function on the thread that has read the event. If the function takes longer than a few milliseconds, another thread goes on reading. As before, up to `concurrency` events are handled at once, and with 1 they keep their order.
- With `client.run`, events that neither the bot nor its cache needs aren't read any more. Who reads events with `next_event` or `for_each_event` still gets all of them.
- **The cache in memory is compressed.** 90,000 servers with their channels and roles take 1.1 GB instead of 5.1 GB. `max_bytes` in `discord.store.Config` counts the compressed size, so more fits. Redis is as before.
- On Debian and Ubuntu, `MALLOC_TRIM_THRESHOLD_=131072` makes a bot with many shards much smaller. See [Put it online](docs/guides/hosting.md).
- The fake gateway for tests writes events in the same order as Discord does.

### Fixed

- Locks and counts in the memory store stay until their time is up, however many there are. Before, the oldest were dropped after 100,000.
- For work on the library itself: `tools/api` finds the repository on Windows ([#6](https://github.com/infinitytmbots/discord.blood/issues/6)).

## 0.5.0

For Blood 0.0.23. Bots can play audio in voice channels now. Code for 0.4.0 works as before, except for a `match` that lists every `discord.Notice` or `discord.gateway.Fault`, and defaults outside the limits of their option: see [the migration guide](docs/guides/migrating.md).

### Added

- **`discord.voice`**, a new package that joins voice channels and plays Opus audio, on macOS and Linux. It plays files or packets that the bot writes one by one, pauses, tells how and when the sound has ended, and moves between channels. It encrypts calls end to end, as Discord requires, and repairs broken connections. It can't receive audio and has no video. See [the guide](docs/guides/voice.md).
- `scripts/install-libdave.sh`, which gets Discord's library for that encryption. A bot with voice needs this file next to it. Other bots don't.
- `client.join_voice` and `client.leave_voice`. `join_voice` returns the token, endpoint and session id of the voice server, so it also works for Lavalink or a voice connection of your own.
- `discord.Notice.VoiceLost`, for a call that has lost its connection.
- `FakeGateway` lets the bot into voice channels, and `Fault.RefuseVoice` keeps it out.
- [examples/jukebox](examples/jukebox), a bot that plays songs from a folder.

### Changed

- The compiler refuses a default that doesn't fit `min`, `max`, `min_length` or `max_length`. Before, the bot could get a value that its own option doesn't allow.
- The compiler refuses two commands with one name. Before, the bot stopped when it started.

### Website

- The website has a new layout: a start page, the [guide](https://discord.bloodpkgs.org/guides/) and the [docs](https://discord.bloodpkgs.org/docs/), with menus for the package and the version, from 0.4.0 on. Old addresses still work.

## 0.4.0

For Blood 0.0.23. This release breaks most 0.3.0 code. Commands are structs with a handler each, all requests are in `ctx.api()`, and the library no longer sends any text of its own: the bot decides what users see. [The migration guide](docs/guides/migrating.md) maps the old API to the new one, and the compiler finds almost all of the places.

### Breaking changes

**Commands and events**

- `@derive(discord.SlashCommand)` on a struct replaces `discord.Commands` and `flatten`. Its fields are the options. An enum of such structs is a command with subcommands.
- One enum with `@derive(discord.Events)` lists the commands, components, forms and events of a bot.
- `GuildMemberAdd` and `GuildMemberUpdate` hold a `Member`. `GuildMember` is gone.
- The `permission` of a top-level command is only its `default_member_permissions`, which server admins can override. The library still enforces it on subcommands, buttons and forms.
- A type with `FromOption` fails with `discord.Invalid`, not `discord.Error`.

**Requests**

- `ctx.api()` and `client.api()` replace `Client.rest`, and the client's own `send`, `reply`, `edit`, `delete`, `react`, `set_commands` and `set_guild_commands`.
- Creating takes a `New..` type and editing an `..Edit` type. Nullable fields of an edit are a `Patch`: `.Set(x)`, `.Clear`, or left out.
- All requests follow one naming scheme and argument order. The migration guide lists the renames.
- `Overwrite { who: .Member(user.id), .. }` replaces a raw id and kind. `guild.everyone()` is the `@everyone` role.
- `edit_member` with `communication_disabled_until` replaces `timeout_member`. `edit_command` takes a `CommandEdit`.
- `get_bans` and other paged requests take typed ids. `get_current_user_guilds` takes a `GuildQuery`, and `get_guild_join_requests` a `JoinRequestQuery`.
- `create_thread` creates a public thread by default. Before, it was private.

**Startup and defaults**

- `discord.cli.run` and `discord.cli.serve` replace `discord.run` and `discord.serve`.
- **Commands are registered only with `register: .Global` or `.Guild(id)`.** Before, every start registered them globally.
- **The cache is off by default.** For the old behaviour, set `cache: [.Guilds, .Channels]`. In a server with 100 channels and 20 roles, that keeps 102 entries, about 95 KB, and saves 101 requests for 101 lookups.

**Results and errors**

- `Client.handle`, `Fake.handle` and `Fake.run` return an `Outcome`: handled, ignored, unknown, invalid, blocked or failed.
- `Error.Config` is split into `Invalid`, `Interaction`, `Missing`, `NotSent`, `IntentOff` and `TooLate`.
- `set_presence`, `request_guild_members`, `request_soundboard_sounds` and `request_channel_info` fail with a reason instead of returning `false`.
- `Event.Disconnected` has a `code`. `Interaction.context`, `ButtonStyle` and `ComponentType` are generated types.
- `client.message` no longer returns deleted messages. Use `client.deleted_message` or `ctx.before()`.
- In a custom store, a key holds one value, and `increment` fails on text.

### Added

- `Blocked(discord.Blocked)` and `Invalid(discord.Invalid)` as variants of the bot's enum, to respond to failed checks and unreadable input. `Invalid` is `.NotAMember(user)`, `.Outdated(name)`, `.Refused(why)` or `.Malformed(why)`.
- `discord.Observer`, which receives what the library would otherwise do silently: failed and slow handlers, lost connections, store failures, retries, rate limits, dropped gateway commands, registration, resharding and Redis redeliveries. `Observer.Log`, part of `discord.Live`, writes them to standard error.
- `ctx.before()`: the cached state before an update or delete, such as the previous voice channel.
- `GuildCreate.is_new`: whether the bot has just joined, or already was in the server at startup.
- Default values for options, such as `count: u64 = 1`, and `@discord.Choices(number: 60)` for numeric choices.
- `ctx.reply("..", ephemeral: true)`, and the same for `ctx.defer_reply`.
- `ctx.answer()` and `ctx.sent()`: the response so far, and the id of the last message.
- `blood run -- check` reports commands that aren't registered.
- `Config.timeout_total_ms`, a deadline for a whole request including retries.
- `ApiError.earlier_unanswered`, `sent` on `RateLimited` and `TooLate`, and `Delivery.tries` for Redis.
- `request_to_speak_timestamp` for stages, `with_member` for thread members, and the `kind` and `id` of a clicked component.
- More compile-time checks: option limits that don't fit the type, `autocomplete` on fixed choices, invalid command names and unknown events. More than 15 context menu commands, and command groups inside groups, are refused at startup.

### Removed

- `Error.Refused`, `Failure`, `Refusal` and `Words`, with all built-in user-facing text. Failures go to `discord.Observer`.
- The attributes `cooldown`, `owner_only`, `bot_permission` and `bot_permissions`, `Options.owners`, `Client.owners` and `Client.can_ban_member`. These are the bot's policy.
- The client's `defer_reply`, `edit_reply`, `delete_reply`, `follow_up`, `update`, `defer_update`, `show_modal` and `respond`, and `Context.follow_up`. Use the methods of the context.
- `Command.for_user`, `Command.for_message`, `Permission.label`, `FakeGateway.emit_raw`, `Subscriber.dropped`, and `validate` of messages and components.
- Lobbies and the partner SDK, and `get_application` and `update_application`, which duplicated the requests for the current application.

### Security

- An example in the button guide let anyone with **Manage Roles** give themselves any role below the bot's. If you copied it, compare the roles before you assign one.

### Fixed

**Interactions**

- The three seconds for the first response count from when the event arrived, including time in the queue. A late response fails with `TooLate` and isn't sent.
- `ctx.answer()` is right after a response that Discord accepted but whose message can't be decoded, and after `defer_update` followed by `update`.
- `ctx.update` after `ctx.reply` edited the reply instead of the message with the component. It fails now.
- An outdated selection in a menu or form was dropped silently. It is `Invalid` now.
- `ephemeral` on a message that can't be ephemeral, and `silent` or `tts` after `defer_reply`, had no effect. They are errors now.
- Polls and file descriptions were lost after `defer_reply`.
- Editing a message into a layout clears the text and embeds that you leave out. If you pass them explicitly, they are sent, and Discord rejects the edit.
- `ctx.respond` no longer truncates suggestions to 25. Discord rejects longer lists.
- Errors such as `ctx.guild_id()` in a direct message ended a handler silently. They are reported to the observer now.
- A followup that overtook the first response broke all later ones.
- `wait_for` and collectors work with `discord.cli.serve`, and receive only interactions that the endpoint accepted. An invalid public key or path fails before commands are registered.

**Requests**

- `is_outcome_unknown()` is true if any attempt may have been executed, also when a later one is refused.
- A broken TLS connection could repeat a request that isn't idempotent. A bulk ban is no longer retried.
- A delete that succeeded before its connection broke no longer fails.
- An unknown webhook no longer blocks other requests, and followups no longer wait for the global limit.
- `client.request` refuses ambiguous paths, and tokens in a path are redacted.
- Renaming an emoji removed its role restrictions. `edit_incident_actions` can change one part, and `SoundEdit` can clear a value.

**Types**

- An unexpected `null` is tolerated per field, also inside buttons and menus.
- `max_participants` of an application can be `-1`.
- `permissions_in` handles threads.

**Registration**

- Changed translations count as a change. Commands over Discord's size limit are refused.
- With `remove_other_commands`, old commands are deleted before new ones are created. Numeric choices can be translated.

**Gateway and cache**

- A heartbeat that is due goes before queued commands. Presence updates have their own limit, and only the latest is sent.
- A connection without a greeting is dropped after 20 seconds. A READY without a resume URL or session is handled.
- The presence survives a new session. Queued commands survive reconnects and resharding. A saved session isn't resumed with different intents.
- Entities that disappeared while the bot was offline are evicted from the cache.

**Redis**

- New events aren't blocked by a crashed worker's backlog, and an event that crashes every worker doesn't take others with it.
- A worker backs off when it can't claim, and the response deadline counts from when the event was published.
- An interaction isn't lost if the reply to its claim is. A command is handled at most once, and other events at least once.
- The store reconnects after a failover and pauses for five seconds after a timeout. `stop` returns promptly. `increment` keeps an existing expiry.

### Testing

- `fake.run` fails for a command that Discord would hide from the user: call `fake.allow` first. It validates the options like a real start.
- `fake.reply()` belongs to the last command only, also after a failure, and its `ephemeral` is right after `defer_reply`.
- Every create and edit request has a default response. Reads need a stub.
- The fake enforces Discord's documented limits and refuses a second first response.
- `fake.typing` accepts values with spaces, `fake.message` and `fake.context` respect `leave_server`, and `Fault.SlowWrites(ms)` simulates a slow gateway.

### Documentation

- The guides are rewritten, with a new page about channels, roles and messages. The type reference is grouped by resource.
- [`symbols.txt`](https://discord.bloodpkgs.org/symbols.txt) lists every public item on one line. `llms-full.txt` is gone.

## 0.3.0

For Blood 0.0.22. The types come from Discord's own description now, and follow it by themselves. This breaks some code written for 0.2.0. For example, `m.kind == 19` is now `m.kind is .Reply`. The compiler finds these places, and [the migration guide](docs/guides/migrating.md) shows what to write instead.

### Types and requests

- Discord's OpenAPI file and gateway documentation now supply most types, enums, flags and events. They have about 90 more fields. Team member permissions keep Discord's original strings, including `*`.
- What Discord writes as a number or a word has names, such as `MessageType`, `VerificationLevel` and `TeamRole`. A value that this version doesn't know is `Other`.
- Flags are sets: `m.flags.contains(.Ephemeral)`, `MessageFlags.of([..])`, `with` and `without`.
- `client.rest()` adds methods for Social SDK lobbies and provisional accounts, OpenID Connect, GitHub and Slack webhooks, the server guide, and users interested in individual occurrences of scheduled events. See [API coverage](docs/guides/security-and-limits.md#connections-and-api-coverage) for exceptions.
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

For Blood 0.0.21. Slash commands, buttons and forms are enums now, and `discord.run` starts a bot. Everything but `discord.redis` is one package. This breaks code written for 0.1.0: see [Moving from 0.1.0](docs/guides/migrating.md).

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
