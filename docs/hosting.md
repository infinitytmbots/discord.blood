---
title: 10. Put it online
description: "Build a Discord bot written in Blood and keep it running on a Linux server."
nav_order: 11
---

# Put it online

So far the bot stops when you close the terminal. At the end of this page, it runs on a server and starts again by itself.

You need a computer that is always on, such as a small rented Linux server. The bot opens no ports.

## 1. Build it

Build on the kind of system that it will run on:

```sh
blood build mybot.main -o mybot
```

This makes one file, `mybot`. The server doesn't need Blood. If the server's processor is older than yours, build with `BLOOD_CPU=generic`.

## 2. Copy it to the server

```sh
ssh you@server 'sudo useradd --system --create-home mybot'
scp mybot you@server:/tmp/mybot
ssh you@server 'sudo install -o root /tmp/mybot /usr/local/bin/mybot'
```

## 3. Keep the token in a file

On the server, as `/etc/mybot.env`:

```text
DISCORD_TOKEN=paste-the-token-here
```

Only the administrator should be able to read it:

```sh
sudo chmod 600 /etc/mybot.env
```

## 4. Start it with the server

On the server, as `/etc/systemd/system/mybot.service`:

```ini
[Unit]
After=network-online.target
Wants=network-online.target

[Service]
User=mybot
WorkingDirectory=/home/mybot
EnvironmentFile=/etc/mybot.env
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

The last command shows what the bot prints. To bring a new version, build it, copy it, and run `sudo systemctl restart mybot`.

The minute in `RestartSec` matters: Discord allows a bot about 1,000 logins a day.

We have checked building on macOS. The steps for the server are the usual ones for Linux, and we haven't run them ourselves.

You have reached the end of the guide. [When you need more](more.html) has what comes after it.
