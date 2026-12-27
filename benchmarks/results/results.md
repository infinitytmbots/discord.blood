# Results

27 December 2026, on a MacBook with an Apple M4 Pro and plugged in, in Docker's Linux (arm64). Versions: discord.js 14.29.0 on Node 24, Discordeno 21.0.0, Twilight 0.18, Serenity 0.12.5.

- **`discord.blood`** ran on Ubuntu, with Blood 0.0.23 and `MALLOC_TRIM_THRESHOLD_=131072`.
- **A run counts if the bot has handled every event of the seven kinds that all bots count,** which are 92% of the traffic. discord.js doesn't report an update of a member in which nothing has changed, so it had up to 0.5% fewer of those in its four runs without the cache setting. They count all the same.
- **discord.blood and Twilight ran in turns** in one session. The other three ran a few hours before. For them, the memory with 90,000 servers kept is from another run the day before, and nothing else was measured then.
- **With 10,000 servers there are three runs each, and with 90,000 only one.** So look at the first for speed, and at the second for memory.
- **Between discord.blood and Twilight, the CPU per event is a tie.** Our runs were between 3.7 and 4.3 µs, and Twilight's between 3.9 and 4.0 µs. At the usual speed of 176 to 353 events per second, Twilight takes slightly less.
- **When servers are kept, discord.blood takes twice the CPU of Twilight per event**, because it compresses what it keeps. For that, it needs a sixth of the memory.
- With 90,000 servers, Twilight got only 137,000 events per second. We haven't looked into why. With 10,000, it got 897,000.
- discord.js came close to the 7.75 GB that Docker had with 90,000 servers, which slowed it down.
- JavaScript used one core, and the others up to four. The CPU per event leaves that out.
- Twilight takes about 42 ms to answer. That looks like a pause of the connection rather than work, and may come from our fake Discord. So the website leaves the answers out.

This is a laptop. Repeat the runs on an idle server before you quote them.

### 90,000 servers. As the library starts out

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 42 MB | 433 MB | 3.4% | 4.3% | 4.0 µs | 999,203 | 1.3 ms | 1.8 ms | 1 of 1 |
| discord.blood-0.5.0 | 454 MB | 635 MB | 7.8% | 11.1% | 28.6 µs | 112,425 | 1.4 ms | 3.4 ms | 1 of 1 |
| discord.js | 5,664 MB | 7,593 MB | 13.5% | 17.3% | 51.6 µs | 29,910 | 1.6 ms | 3.2 ms | 1 of 1 |
| discordeno | 147 MB | 539 MB | 5.3% | 6.4% | 4.6 µs | 223,172 | 1.7 ms | 7.2 ms | 1 of 1 |
| twilight | 25 MB | 145 MB | 2.2% | 3.3% | 4.9 µs | 136,977 | 41.9 ms | 103.9 ms | 1 of 1 |
| serenity | 3,643 MB | 5,878 MB | 5.6% | 8.2% | 25.5 µs | 117,779 | 0.7 ms | 2.3 ms | 1 of 1 |

### 90,000 servers. Keeping servers, channels and roles

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 1,131 MB | 1,240 MB | 4.1% | 5.4% | 8.3 µs | 480,087 | 1.3 ms | 2.4 ms | 1 of 1 |
| discord.blood-0.5.0 | 5,113 MB | 5,424 MB | 9.3% | 13.0% | 31.9 µs | 114,488 | 1.5 ms | 2.3 ms | 1 of 1 |
| discord.js | 5,468 MB | – | – | – | – | – | – | – | 1 of 1 |
| discordeno | 2,040 MB | – | – | – | – | – | – | – | 1 of 1 |
| twilight | 6,506 MB | 6,652 MB | 2.5% | 3.6% | 5.8 µs | 135,007 | 41.9 ms | 104.1 ms | 1 of 1 |
| serenity | 3,632 MB | – | – | – | – | – | – | – | 1 of 1 |

### 10,000 servers. As the library starts out

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 8 MB | 50 MB | 2.9% | 4.4% | 3.9 µs | 989,906 | 1.2 ms | 1.9 ms | 3 of 3 |
| discord.blood-0.5.0 | 91 MB | 124 MB | 6.4% | 10.8% | 26.2 µs | 128,880 | 1.5 ms | 2.4 ms | 3 of 3 |
| discord.js | 700 MB | 4,075 MB | 10.9% | 13.9% | 29.4 µs | 45,917 | 1.6 ms | 2.8 ms | 3 of 3 |
| discordeno | 85 MB | 298 MB | 6.3% | 7.3% | 4.5 µs | 224,316 | 1.9 ms | 2.8 ms | 3 of 3 |
| twilight | 6 MB | 51 MB | 2.5% | 3.8% | 3.9 µs | 896,751 | 41.6 ms | 97.0 ms | 3 of 3 |
| serenity | 417 MB | 2,735 MB | 5.2% | 8.5% | 22.7 µs | 119,178 | 0.8 ms | 1.5 ms | 3 of 3 |

### 10,000 servers. Keeping servers, channels and roles

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 145 MB | 163 MB | 3.5% | 5.3% | 8.6 µs | 426,912 | 1.2 ms | 2.1 ms | 3 of 3 |
| discord.blood-0.5.0 | 618 MB | 745 MB | 6.8% | 11.8% | 28.8 µs | 132,416 | 1.5 ms | 2.7 ms | 3 of 3 |
| discord.js | 681 MB | 2,843 MB | 10.5% | 13.2% | 19.4 µs | 59,793 | 1.5 ms | 2.4 ms | 3 of 3 |
| discordeno | 284 MB | 600 MB | 6.2% | 7.6% | 5.1 µs | 213,774 | 1.8 ms | 3.2 ms | 3 of 3 |
| twilight | 771 MB | 808 MB | 2.6% | 4.0% | 4.1 µs | 858,965 | 41.7 ms | 98.0 ms | 3 of 3 |
| serenity | 414 MB | 2,445 MB | 5.1% | 8.4% | 22.8 µs | 119,495 | 0.8 ms | 1.6 ms | 3 of 3 |
