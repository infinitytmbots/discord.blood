---
title: Benchmarks
seo_title: Discord library benchmarks, with discord.js, Twilight, Serenity, D++ and more
description: "Memory, CPU and events per second of discord.blood, discord.js, Discordeno, Twilight, Serenity, D++, Discord.Net and Concord, with the same bot and the same simulated traffic."
nav_order: 16
---

# Benchmarks

The same small bot, written with eight libraries, gets the simulated traffic of a busy bot in 90,000 servers. Concord can only open one connection to Discord, which is enough for up to 2,500 servers, so it is only in the results with 1,000.

{% include benchmarks.html %}

## Which library to use

Such a bot gets about 350 events per second at its busiest, and any of these libraries keeps up with that. So choose the language and the library you like to work with, and look at the memory if your bot is in many servers.

The others are older than discord.blood, and most run in far more bots. Blood itself is young, and [nobody has audited its TLS and cryptography](security-and-limits.html).

## How we measure

- **The traffic is a model**, not a recording. The mix of events follows real traffic, and the contents are made up. The rates are our assumption: 176 events per second on average, and twice that at the peak.
- **Discord is a fake**, a program that speaks its protocol, with encryption. The libraries run unchanged.
- **Every bot has to handle the same events.** They are of seven kinds, which make up 92% of the traffic. The bots have no use for the rest, so a library may skip it. At the end, each bot says how many it has handled of each kind, and if any are missing, the run doesn't count. There are three exceptions:
  - discord.js doesn't report an update of a member in which nothing has changed, and those are at most 0.6% of the member updates.
  - D++, as it starts out, only reports an update of a member that it remembers. It reported 4 to 13% of them, so it had 11 to 12% fewer of these events to handle, which makes it look a little better than it is. When it only keeps servers, it reports them all.
  - Concord doesn't know new entries of the audit log.
- **Four processor cores each**, for the bot and for the fake. JavaScript only uses one of them, and Concord handles events on one thread. Large bots start several processes.
- **The machine** is a MacBook with an Apple M4 Pro and Docker's Linux. A server will give other numbers, but the order should be similar.
- **discord.blood runs on Ubuntu with one setting**, `MALLOC_TRIM_THRESHOLD_`, as in [our guide to hosting](hosting.html). The others run as they are.

The bots, the traffic and the fake are [on GitHub](https://github.com/infinitytmbots/discord.blood/tree/main/benchmarks), so you can repeat all of this.

## All results

"Quiet" is after connecting, when nothing happens. "Flat out" is as fast as the library can go. When discord.blood keeps servers, it compresses them. An event then takes more CPU than with Twilight or Discordeno.

Some things to know about the others: Concord keeps servers without their channels and roles. Discord.Net keeps the same in both cases, and with 90,000 servers it went from about 7,000 to 2,600 MB once events arrived. D++ crashed in one of its twelve runs, with 1,000 servers, and we haven't looked into why.

There are three runs with 10,000 servers, two with 1,000 and one with 90,000, and the tables show the median. Measured on {{ site.data.benchmarks.measured | date: "%-d %B %Y" }}.
{% for table in site.data.benchmarks.tables %}
### {{ table.title }}

<div class="table-wrapper"><table>
<thead><tr><th></th>{% for column in table.columns %}<th>{{ column }}</th>{% endfor %}</tr></thead>
<tbody>
{% for row in table.rows %}<tr><td>{% if row.ours %}<strong>{{ row.name }}</strong>{% else %}{{ row.name }}{% endif %}</td>{% for cell in row.cells %}<td>{{ cell }}</td>{% endfor %}</tr>
{% endfor %}</tbody>
</table></div>
{% endfor %}
