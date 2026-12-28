# Contributing

Bug reports, fixes and better docs are welcome. For a vulnerability, see [SECURITY.md](SECURITY.md) instead.

## Report a bug

[Open an issue](https://github.com/infinitytmbots/discord.blood/issues) with:

- the version of discord.blood and of Blood, and your system
- the smallest bot that shows it. If it also happens with `blood run -- try "/command"` or in a test with `discord.Fake`, use that, because then anyone can run it
- what you expected, and what happened instead, with the log

Take out your token first.

## Suggest something

Open an issue before you write a lot of code. What decides is where it belongs:

- **The library** has what Discord defines: its events, requests, types and limits. It leaves to the bot what the bot decides, such as what the id of a button means or who may click it.
- **`discord.kit`** has ready-made parts that many bots would write the same way, such as buttons with state, permission checks, cooldowns and pages.
- **Your bot** has everything that users see and that bots do differently, such as texts and moderation steps.

## Change the code

You need the version of Blood in [workspace.blood](workspace.blood). [Set up](https://discord.bloodpkgs.org/guides/setup.html) says how to install it.

```sh
git clone https://github.com/infinitytmbots/discord.blood
cd discord.blood
blood check
blood test
```

The tests need no token and no network. Those for Redis and libdave are skipped unless you turn them on.

[AGENTS.md](AGENTS.md) is for people too. It says what is in which folder, the rules for the code, and what to run before you are done. The ones that matter most:

- A bug gets a test that fails without the fix.
- Don't edit files in `generated`, `docs/docs` or `docs/llms.txt`. A tool writes them: see [tools/api](tools/api/README.md).
- What people notice goes into [CHANGELOG.md](CHANGELOG.md), and what breaks their code into [the migration guide](docs/guides/migrating.md).

## Open a pull request

Keep it to one change, and say what it does and why. If you tried it on Discord, say what you tried. CI runs the same checks as `AGENTS.md`.

Your work gets the same [MIT license](LICENSE) as the rest.

## Releases

Each release is tried on the real Discord before it comes out, with the code that will be released. [What has been tested](https://discord.bloodpkgs.org/guides/security-and-limits.html#what-has-been-tested) says with which version, and what was tried.

Merging a new version into `main` releases it: once the tests have passed there, a workflow makes the tag, and a release on GitHub with what [CHANGELOG.md](CHANGELOG.md) says about the version. So finish everything before you merge. Without a new version, nothing is released.
