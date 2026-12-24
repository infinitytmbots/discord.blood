# Working on discord.blood

To build a bot *with* the library, read [skills/discord-blood/SKILL.md](skills/discord-blood/SKILL.md). This page is for changes *to* the library.

| Folder | |
|---|---|
| `discord/` | The client, commands, `Context` and `Fake` |
| `discord/model/` | Discord's types. No I/O |
| `discord/rest/`, `discord/gateway/`, `discord/store/` | The HTTP API, one shard, and what the bot remembers. They don't know the client, or each other except for the store |
| `redis/` | The package `discord.redis`, for bots in several processes |
| `tools/api/` | Writes everything in folders called `generated`, and the reference: see [its README](tools/api/README.md) |
| `tools/demo/` | Draws the pictures, on a Mac |

Never edit a file in `generated`, `docs/reference`, `docs/llms.txt` or `docs/llms-full.txt`. Change `tools/api/rules.toml` or the comments in the code, and run the tool again.

Before you are done:

```sh
(cd tools/api && blood run -- generate && blood run -- reference)
(cd tools/api && blood check && blood lint *.blood && blood test)
blood check
blood lint discord/*.blood discord/*/*.blood discord/*/*/*.blood redis/*.blood examples/*/*.blood
blood test --guard
python3 .github/scripts/refusals.py
```

- A bug gets a test that fails first. A new request needs one, or `coverage_tests.blood` in `tools/api` fails.
- Tests that log in more than once give each login its own `discord.store.Memory`. Otherwise they wait five seconds for the next turn, as on Discord.
- Every public item has a comment, in plain words, that says what it is for. Code in a guide or in the skill must also be in a test or example.
- What people notice goes into `CHANGELOG.md`, and what breaks their code into `docs/migrating.md`.
- Discord's payloads can have any `null` and any new value. Neither may cost a bot the event: see `discord/model/lenient.blood`.
