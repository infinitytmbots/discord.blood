---
title: A moderation bot
seo_title: Example of a Discord moderation bot in Blood
description: "A complete Discord moderation bot in Blood with subcommands, a button, a form and a service of its own."
parent: When you need more
nav_order: 4
redirect_from: /examples.html
---

# A moderation bot

This bot asks before it bans, keeps warnings, and adds a context menu command to report messages. It uses [`discord.kit`](kit.html) for the common parts. The code is in [examples/moderation](https://github.com/infinitytmbots/discord.blood/tree/main/examples/moderation), with [tests](https://github.com/infinitytmbots/discord.blood/blob/main/examples/moderation/main_tests.blood).

| Look at | To see |
|---|---|
| `/ban` and `Click` | A button that remembers whom it is about, and which messages to delete |
| `/warn add`, `/warn list` | Subcommands, and a service that keeps the warnings |
| `Report` | A command in the menu of a message, which opens a form |
| `ban` | What happens after the click: it counts once, and only if the moderator and the bot have a higher role than the person |
| `show_warnings`, `show_help` | Lists with pages |
| `on_event` | What the bot says when something isn't done |

To run it, make a channel for the reports, and copy its id: turn on **Developer Mode** in Discord's settings under **Advanced**, then right-click the channel. In the folder of the library, with `DISCORD_TOKEN` set:

```sh
REPORTS_CHANNEL_ID=123 blood run moderation.main
```

The warnings are gone after a restart. [A database](database.html) shows how to keep them.

Next: [Voice](voice.html)
