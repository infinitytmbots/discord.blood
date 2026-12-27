---
title: 11. Put it online
seo_title: Host a Discord bot written in Blood
description: "Build a Discord bot written in Blood and keep it running on a Linux server."
nav_order: 12
redirect_from: /hosting.html
---

# Put it online

At the end of this page, your bot runs on a server and starts again by itself.

You need a computer that is always on, such as a small rented Linux server. The bot opens no ports. We have checked the first step on macOS. The others are the usual ones for Linux, and we haven't run them ourselves.

## 1. Build it

Build on the kind of system that the bot will run on:

```sh
blood build mybot.main -o mybot
```

This makes one file, `mybot`. The server doesn't need Blood. If its processor is older than yours, set `BLOOD_CPU=generic` for the build.

## 2. Copy it to the server

```sh
ssh you@server 'sudo useradd --system --create-home mybot'
scp mybot you@server:/tmp/mybot
ssh you@server 'sudo install -o root /tmp/mybot /usr/local/bin/mybot'
```

## 3. Keep the token in a file

On the server, write this into `/etc/mybot.env`:

```text
DISCORD_TOKEN=paste-the-token-here
```

Then let only the administrator read it:

```sh
sudo chmod 600 /etc/mybot.env
```

## 4. Start it with the server

On the server, write this into `/etc/systemd/system/mybot.service`:

```ini
[Unit]
After=network-online.target
Wants=network-online.target

[Service]
User=mybot
WorkingDirectory=/home/mybot
EnvironmentFile=/etc/mybot.env
Environment=MALLOC_TRIM_THRESHOLD_=131072
ExecStart=/usr/local/bin/mybot
Restart=on-failure
RestartSec=60

[Install]
WantedBy=multi-user.target
```

```sh
sudo systemctl enable --now mybot
journalctl -u mybot -f
```

The last command shows what the bot prints.

- `WorkingDirectory` is where files such as `points.db` go.
- `MALLOC_TRIM_THRESHOLD_` makes the bot give memory back once it no longer needs it. It works on systems with glibc, such as Debian and Ubuntu. The more shards a bot has, the more it saves: with 66, ours took 42 MB instead of 147 MB. In a Dockerfile, write `ENV MALLOC_TRIM_THRESHOLD_=131072`.
- `Restart=on-failure` starts the bot again if it stops with an error, after the minute in `RestartSec`. Don't make that shorter: Discord allows a bot about 1,000 logins a day.

## A new version

Build it, copy it as in step 2 without the first line, and run `sudo systemctl restart mybot`.

This is the end of the guide. [When you need more](more.html) is about bigger bots.
