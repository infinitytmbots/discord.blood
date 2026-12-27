# Working on discord.blood

To build a bot *with* the library, read [skills/discord-blood/SKILL.md](skills/discord-blood/SKILL.md). This page is for changes *to* the library.

| Folder | |
|---|---|
| `discord/` | The client, commands, `Context` and `Fake` |
| `discord/model/` | Discord's types. No I/O |
| `discord/rest/`, `discord/gateway/`, `discord/store/` | The HTTP API, one shard, and what the bot remembers. They don't know the client, or each other except for the store |
| `redis/` | The package `discord.redis`, for bots in several processes |
| `voice/` | The package `discord.voice`, which plays audio. `dave.c` and `steady.c` are its C code |
| `kit/` | The package `discord.kit`: ready-made parts for bots, such as cooldowns, pages and a `/help` |
| `scripts/` | What users run themselves, such as the script that gets libdave |
| `tools/api/` | Writes everything in folders called `generated`, and the reference: see [its README](tools/api/README.md) |
| `tools/demo/` | Draws the pictures, on a Mac |

Never edit a file in `generated`, `docs/docs` or `docs/llms.txt`. Change `tools/api/rules.toml` or the comments in the code, and run the tool again.

Before you are done:

```sh
(cd tools/api && blood run -- generate && blood run -- reference)
(cd tools/api && blood check && blood lint *.blood && blood test)
blood check
blood lint discord/*.blood discord/*/*.blood discord/*/*/*.blood redis/*.blood voice/*.blood kit/*.blood examples/*/*.blood
blood test --guard --timeout 300
python3 .github/scripts/refusals.py
```

- A bug gets a test that fails first. A new request needs one, or `coverage_tests.blood` in `tools/api` fails.
- Tests that log in more than once give each login its own `discord.store.Memory`. Otherwise they wait five seconds for the next turn, as on Discord.
- Tests of voice need no libdave. `DISCORD_TEST_LIBDAVE=1 blood test voice` also runs those that do, after `sh scripts/install-libdave.sh`.
- Every public item has a comment, in plain words, that says what it is for. Code in a guide or in the skill must also be in a test or example.
- `ctx` answers the person, and `ctx.api()` does everything else on Discord. There is one way to do a thing.
- The library owns how Discord works, and the bot owns what people see. Core sends no text of its own, and has no cooldowns, refusals or moderation steps. What became of an event is an `Outcome`. What happens without a word, such as a retry or a dropped command, goes to `discord.Observer` as a `Notice`. Tests compare values, never English.
- Kit parts use only the public API, fail with a `discord.kit.Error`, and never answer in words of their own.
- What a change can take away is a `Patch`: `.Keep`, `.Set(x)` or `.Clear`. Other parts of a change are an `Option`. The generator decides which from Discord's description.
- Requests follow one pattern. Verbs are `get`, `create`, `edit`, `delete`, `add` and `remove`, and `set` for what replaces everything. Arguments go from where to what, then the change, then `reason`. What is made takes a `New..` type and what is changed an `..Edit` type, which are generated. Choices with defaults go into one struct at the end, so that people can name them: `limit: 50`.
- A line has up to 120 characters. A function that doesn't fit has `needs` on the next line, or else one argument per line.
- What people notice goes into `CHANGELOG.md`, and what breaks their code into `docs/guides/migrating.md`.
- discord.js is the measure of what belongs here. What a bot's author can write themselves, such as cooldowns, ready-made texts and shortcuts, stays out.
- Discord's payloads can have any `null` and any new value. Neither may cost a bot the event: see `discord/model/lenient.blood`.
