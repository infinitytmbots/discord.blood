# Working on discord.blood

To build a bot *with* the library, read [skills/discord-blood/SKILL.md](skills/discord-blood/SKILL.md). This page is for changes *to* the library.

| Folder | |
|---|---|
| `discord/` | The client, commands, `Context` and `Fake` |
| `discord/model/` | Discord's types. No I/O |
| `discord/rest/`, `discord/gateway/`, `discord/store/` | The HTTP API, one shard, and what the bot remembers. They don't know the client, or each other except for the store |
| `redis/` | The package `discord.redis`, for bots in several processes |
| `brokers/` | The package `discord.brokers`: events, messages and questions between processes. `redis/broker.blood` carries them |
| `rpc/` | The package `discord.rpc`, which talks to the Discord app on the same computer. For desktop programs |
| `voice/` | The package `discord.voice`, which plays and receives audio. `dave.c` and `steady.c` are its C code |
| `kit/` | The package `discord.kit`: ready-made parts for bots, such as buttons with state, permission checks, cooldowns, pages and a `/help` |
| `scripts/` | What users run themselves, such as the script that gets libdave |
| `tools/api/` | Writes everything in folders called `generated`, and the reference: see [its README](tools/api/README.md) |
| `tools/demo/` | Draws the pictures, on a Mac |

Never edit a file in `generated`, `docs/docs` or `docs/llms.txt`. Change `tools/api/rules.toml` or the comments in the code, and run the tool again.

Before you are done:

```sh
(cd tools/api && blood run -- generate && blood run -- reference)
(cd tools/api && blood check && blood lint *.blood && blood test)
blood check
blood lint discord/*.blood discord/*/*.blood discord/*/*/*.blood redis/*.blood brokers/*.blood rpc/*.blood voice/*.blood kit/*.blood examples/*/*.blood
blood test --guard --timeout 300
python3 .github/scripts/refusals.py
bash .github/scripts/install.sh   # Builds a bot with each package as a user gets it, which can fail when all else works
```

- A bug gets a test that fails first. A new request needs one, or `coverage_tests.blood` in `tools/api` fails.
- Tests that log in more than once give each login its own `discord.store.Memory`. Otherwise they wait five seconds for the next turn, as on Discord.
- Tests of the broker need a server: `DISCORD_TEST_REDIS=redis://127.0.0.1:6399 blood test redis`.
- Tests of `discord.rpc` never connect to the real Discord app, which would change the status of whoever runs them. Use `discord.rpc.Fake`.
- Tests of voice need no libdave. `DISCORD_TEST_LIBDAVE=1 blood test voice` also runs those that do, after `sh scripts/install-libdave.sh`. They need the command `openssl`.
- Every public item has a comment, in plain words, that says what it is for. Code in a guide or in the skill must also be in a test or example.
- `ctx` answers the person, and `ctx.api()` does everything else on Discord. There is one way to do a thing.
- **The library owns how Discord works, and the bot owns what it does.** Before something goes into `discord/`, ask: does Discord define this, or does the bot decide it? What the bot decides stays out, even if every bot needs it: what the id of a button means, who may click it, what people are told, cooldowns, moderation steps, how long something is remembered. Core hands over what Discord sent as it is, checks only what Discord itself would refuse, and sends no text of its own. If most bots would write the same code, it can be a part of `discord.kit`, which is optional. If in doubt, leave it out and ask.
- What became of an event is an `Outcome`. What happens without a word, such as a retry or a dropped command, goes to `discord.Observer` as a `Notice`. Tests compare values, never English.
- Core never depends on the kit. Kit parts use only the public API, fail with a `discord.kit.Error`, and never answer in words of their own.
- What a change can take away is a `Patch`: `.Keep`, `.Set(x)` or `.Clear`. Other parts of a change are an `Option`. The generator decides which from Discord's description.
- Requests follow one pattern. Verbs are `get`, `create`, `edit`, `delete`, `add` and `remove`, and `set` for what replaces everything. Arguments go from where to what, then the change, then `reason`. What is made takes a `New..` type and what is changed an `..Edit` type, which are generated. Choices with defaults go into one struct at the end, so that people can name them: `limit: 50`.
- A line has up to 120 characters. A function that doesn't fit has `needs` on the next line, or else one argument per line.
- Each release is tried on the real Discord before it comes out, by a person with a test bot and the exact code of the release. Then it gets a row under "What has been tested" in `docs/guides/security-and-limits.md`, with the versions and what was tried. Never write one for something that wasn't tried.
- Merging a new version into `main` releases it as soon as the tests have passed there, with its part of `CHANGELOG.md`: see `.github/workflows/release.yml`. So all of the above comes before the merge.
- What people notice goes into `CHANGELOG.md`, and what breaks their code into `docs/guides/migrating.md`.
- Discord's payloads can have any `null` and any new value. Neither may cost a bot the event: see `discord/model/lenient.blood`.
