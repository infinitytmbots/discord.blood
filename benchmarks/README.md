# Benchmarks

The simulated traffic of a busy bot in 90,000 servers, played to the same small bot in eight libraries: discord.blood, discord.js, Discordeno, Twilight, Serenity, D++, Discord.Net and Concord.

```sh
python3 run.py --build   # needs Docker, and takes a few hours
python3 run.py --servers 1000   # a small bot, and the only size for Concord
python3 report.py          # the medians
python3 report.py --site   # refresh the website charts and README table from the full set of runs
```

## The traffic

`traffic.json` is a model, not a measurement:

- **The mix of events** follows real traffic: about half are new messages, and a fifth are edits.
- **The rates are our assumption** for a bot that is used in most of its 90,000 servers: 176 events per second on average, and twice that at the peak.
- **The contents are made up.** Servers, people and messages follow the shapes in Discord's documentation. An event has 1.4 KB on average. A server has 29 channels, 20 roles and 9 emojis on average.

## How it works

`fake` is a Discord with a gateway and the few requests a small bot makes. In Docker's own network it has the names `discord.com` and `gateway.discord.gg` and a certificate for them, so the libraries run unchanged and with encryption. Each run:

1. The bot logs in and gets all of its servers. Then nothing happens for 30 seconds: **memory, quiet**.
2. It gets the average traffic, and then the peak, with five `/ping` per second on top: **CPU** and **time to answer**.
3. It gets events as fast as it reads them: **events per second** and **CPU per event, flat out**.
4. It answers `/ping` with how many events it has handled of the seven kinds that every bot counts, which are 92% of the traffic. If one is missing, the run doesn't count.

The bot and the fake have four processor cores each, and don't share them. The numbers come from Linux's own counters for the bot's container.

## What to know before you compare

- **Use an idle computer that is plugged in.** On a nearly empty battery, the same laptop was three times slower.
- **Libraries keep different things in memory.** discord.js, Serenity, D++ and Discord.Net remember servers, members and more unless told otherwise. discord.blood, Discordeno and Twilight remember nothing unless asked. So there are two tables, and in the second one every library keeps servers with their channels and roles. Serenity and discord.js can't leave out a few other parts, and Discord.Net has no such choice, so it runs the same way in both. Concord can only keep the servers themselves, without channels and roles.
- **Concord opens one connection only**, and Discord asks for several from 2,500 servers. So it is only measured with 1,000 servers.
- **JavaScript runs on one core here,** and Concord handles all events on one thread. Large bots start several processes. So compare the CPU per event, not only the events per second.
- **Even at its peak, such a bot gets about 350 events per second, not 100,000.** Any of these libraries keeps up. Memory is what decides the size of the server.
- **Start-up isn't compared**, because Discord sets the pace: it lets a bot of this size open one connection every five seconds.
- **discord.blood runs with `MALLOC_TRIM_THRESHOLD_=131072`**, as our hosting guide says. This setting of glibc gives memory back that is no longer needed. The others run as they are.
- **discord.blood runs with `tls.Unaudited`**, Blood's own TLS. The guides use AWS-LC, which needs about 1 MB more for each shard: see [Security and limits](../docs/guides/security-and-limits.md#tls).
- Compression is off. Discord.Net asks for it, and the fake doesn't compress.
- discord.js doesn't report a change of a member it knows if nothing has changed. The made-up traffic has a few, so it handles up to 0.6% fewer of those, and these runs count all the same.
- With its usual settings, D++ only reports an update of a member that it already remembers. It reported 4 to 13% of them, and so handled 11 to 12% fewer of the events that count. The runs count all the same.
- Concord doesn't know new entries of the audit log, so its bot counts six kinds.
- Serenity uses OpenSSL here instead of rustls, whose built-in list of certificates can't be extended.
