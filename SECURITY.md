# Security

## Report a vulnerability

[Report it privately on GitHub](https://github.com/infinitytmbots/discord.blood/security/advisories/new). Please don't open an issue or a pull request for it, because everyone can read those.

Tell us:

- the version of discord.blood and of Blood
- what someone could do with it
- the smallest code or payload that shows it

Leave out real tokens and messages of other people.

## Which versions get fixes

The newest release. Fixes come as a new version, and [the changelog](CHANGELOG.md) says what was wrong.

## What counts

For example:

- a token, or something else that is secret, ends up in a log, an error, a cache or a request to someone else
- a user, a server or a payload can stop the bot, or make it lose events
- a check in the library lets someone through, such as a permission on a command or the signature of a request over HTTP
- a message pings more people than the bot asked for
- the encryption of voice calls can be read or skipped

Something in Blood itself, such as its TLS, goes to [the Blood team](https://github.com/anomalyco/blood). Something in Discord goes to [Discord](https://discord.com/security). If you aren't sure, report it here.

## What you should know

Nobody has audited Blood's TLS and cryptography yet. [Security and limits](https://discord.bloodpkgs.org/guides/security-and-limits.html) says what the library checks for you, what it leaves to your bot, and what has been tested.

## If your bot's token got out

Reset it right away on the Bot page of the [Developer Portal](https://discord.com/developers/applications). The old one stops working at once.
