# Results

27 December 2026, on a MacBook with an Apple M4 Pro and plugged in, in Docker's Linux (arm64). Versions: discord.js 14.29.0 on Node 24, Discordeno 21.0.0, Twilight 0.18, Serenity 0.12.5, D++ 10.1.7, Discord.Net 3.20.2 on .NET 10, Concord 2.4.0.

- **`discord.blood`** is 0.5.1 on Ubuntu, with Blood 0.0.25 and `MALLOC_TRIM_THRESHOLD_=131072`.
- **All eight ran in one session**, in turns, with 30 seconds of traffic at each speed. There are two runs each with 1,000 servers, three with 10,000, and only one with 90,000. So look at 10,000 for speed, and at 90,000 for memory.
- **A run counts if the bot has handled every event of the seven kinds that the bots count,** which are 92% of the traffic. There are three exceptions, and the README explains them: discord.js skips a few updates of members, D++ with its usual settings skips most of them, and Concord doesn't know the audit log.
- **Between discord.blood and Twilight, the CPU per event is a tie** when nothing is kept: 3.8 to 3.9 µs and 3.9 to 4.2 µs with 10,000 servers. At the usual speed of 176 to 353 events per second, Twilight takes slightly less.
- **When servers are kept, Twilight needs less CPU per event**, 4.4 µs instead of 7.7 µs, because discord.blood compresses what it keeps. For that, discord.blood needs about a sixth of the memory. Discordeno needs less CPU there, too: 4.9 µs.
- **discord.blood isn't the smallest everywhere.** With nothing kept, Twilight needs 31 MB for 90,000 servers, and discord.blood 38 MB. Concord's 9 MB with 1,000 kept servers are without channels and roles.
- **Discord.Net gave memory back later.** With 90,000 servers it had 6,243 and 6,966 MB after connecting, and about 3,600 and 2,600 MB once events arrived.
- **D++ crashed in one of its twelve runs**, with a segmentation fault at 1,000 servers. We haven't looked into why.
- With 90,000 servers, Twilight got only 78,000 events per second, and 805,000 with 10,000. We haven't looked into why.
- With 90,000 servers, Discord.Net, discord.js and, when it keeps servers, Twilight came close to the 7.75 GB that Docker had, which may have slowed them down.
- JavaScript used one core, Concord handles events on one thread, and the others could use four. The CPU per event leaves that out.
- Twilight takes about 42 ms to answer. That looks like a pause of the connection rather than work, and may come from our fake Discord. So the website leaves the answers out.

This is a laptop. Repeat the runs on an idle server before you quote them.

### 90,000 servers. As the library starts out

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 38 MB | 332 MB | 3.6% | 4.5% | 3.8 µs | 1,038,849 | 1.3 ms | 1.9 ms | 1 of 1 |
| discord.js | 5,635 MB | 7,221 MB | 13.6% | 16.9% | 53.8 µs | 34,871 | 1.7 ms | 8.0 ms | 1 of 1 |
| discordeno | 122 MB | 404 MB | 5.9% | 7.6% | 4.6 µs | 223,233 | 1.9 ms | 6.0 ms | 1 of 1 |
| twilight | 31 MB | 35 MB | 2.4% | 3.5% | 5.1 µs | 77,969 | 42.1 ms | 102.5 ms | 1 of 1 |
| serenity | 3,643 MB | 5,245 MB | 5.6% | 8.4% | 25.2 µs | 119,169 | 0.8 ms | 1.4 ms | 1 of 1 |
| dpp | 1,936 MB | 2,074 MB | 16.5% | 19.9% | 51.0 µs | 17,876 | 4.5 ms | 7.7 ms | 1 of 1 |
| discord.net | 6,243 MB | 7,156 MB | 26.0% | 31.4% | 36.2 µs | 59,574 | 2.5 ms | 9.0 ms | 1 of 1 |

### 90,000 servers. Keeping servers, channels and roles

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 1,142 MB | 1,261 MB | 4.1% | 6.0% | 7.4 µs | 532,374 | 1.4 ms | 2.1 ms | 1 of 1 |
| discord.js | 5,541 MB | 6,237 MB | 11.7% | 16.1% | 46.5 µs | 38,067 | 1.7 ms | 10.1 ms | 1 of 1 |
| discordeno | 2,133 MB | 2,747 MB | 5.9% | 7.3% | 7.1 µs | 178,467 | 1.8 ms | 5.7 ms | 1 of 1 |
| twilight | 6,536 MB | 6,538 MB | 2.7% | 4.2% | 5.9 µs | 77,031 | 42.1 ms | 100.8 ms | 1 of 1 |
| serenity | 3,644 MB | 4,986 MB | 5.5% | 8.2% | 24.3 µs | 123,225 | 0.8 ms | 1.7 ms | 1 of 1 |
| dpp | 1,780 MB | 1,864 MB | 13.3% | 18.2% | 57.7 µs | 23,102 | 4.5 ms | 7.6 ms | 1 of 1 |
| discord.net | 6,966 MB | 7,092 MB | 36.8% | 31.1% | 38.9 µs | 55,122 | 2.5 ms | 7.3 ms | 1 of 1 |

### 10,000 servers. As the library starts out

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 8 MB | 58 MB | 3.1% | 4.5% | 3.9 µs | 1,008,414 | 1.4 ms | 2.0 ms | 3 of 3 |
| discord.js | 699 MB | 3,279 MB | 9.8% | 14.9% | 24.5 µs | 50,569 | 1.5 ms | 6.1 ms | 3 of 3 |
| discordeno | 70 MB | 314 MB | 5.5% | 6.9% | 4.4 µs | 228,932 | 1.7 ms | 5.9 ms | 3 of 3 |
| twilight | 5 MB | 49 MB | 2.7% | 4.1% | 4.0 µs | 804,640 | 41.9 ms | 104.3 ms | 3 of 3 |
| serenity | 418 MB | 1,804 MB | 5.2% | 8.2% | 20.8 µs | 130,908 | 0.8 ms | 1.6 ms | 3 of 3 |
| dpp | 219 MB | 327 MB | 10.6% | 17.8% | 51.5 µs | 27,934 | 4.4 ms | 6.3 ms | 3 of 3 |
| discord.net | 554 MB | 1,046 MB | 22.1% | 28.1% | 36.4 µs | 57,755 | 2.4 ms | 6.5 ms | 3 of 3 |

### 10,000 servers. Keeping servers, channels and roles

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 144 MB | 170 MB | 3.5% | 5.6% | 7.7 µs | 462,779 | 1.3 ms | 1.9 ms | 3 of 3 |
| discord.js | 684 MB | 2,079 MB | 9.5% | 13.8% | 17.3 µs | 64,463 | 1.5 ms | 5.7 ms | 3 of 3 |
| discordeno | 281 MB | 590 MB | 5.6% | 7.1% | 4.9 µs | 221,340 | 1.8 ms | 4.5 ms | 3 of 3 |
| twilight | 765 MB | 803 MB | 2.7% | 4.3% | 4.4 µs | 682,265 | 41.9 ms | 103.2 ms | 3 of 3 |
| serenity | 415 MB | 1,535 MB | 5.0% | 8.2% | 20.1 µs | 139,677 | 0.8 ms | 1.5 ms | 3 of 3 |
| dpp | 207 MB | 217 MB | 10.7% | 15.6% | 45.4 µs | 31,238 | 3.9 ms | 17.4 ms | 3 of 3 |
| discord.net | 536 MB | 1,050 MB | 21.9% | 27.7% | 38.5 µs | 55,063 | 2.5 ms | 7.0 ms | 3 of 3 |

### 1,000 servers. As the library starts out

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 5 MB | 22 MB | 2.7% | 3.4% | 3.0 µs | 334,084 | 1.3 ms | 2.3 ms | 2 of 2 |
| discord.js | 145 MB | 2,419 MB | 11.0% | 14.6% | 26.4 µs | 49,067 | 1.4 ms | 3.2 ms | 2 of 2 |
| discordeno | 39 MB | 103 MB | 5.5% | 6.4% | 4.2 µs | 238,999 | 1.7 ms | 2.6 ms | 2 of 2 |
| twilight | 6 MB | 9 MB | 2.4% | 3.4% | 4.7 µs | 239,458 | 41.8 ms | 80.7 ms | 2 of 2 |
| serenity | 52 MB | 212 MB | 4.6% | 7.6% | 30.1 µs | 49,000 | 0.8 ms | 1.3 ms | 2 of 2 |
| dpp | 26 MB | 130 MB | 8.2% | 13.3% | 49.5 µs | 30,388 | 4.2 ms | 6.8 ms | 1 of 2 |
| discord.net | 125 MB | 517 MB | 18.8% | 21.8% | 27.2 µs | 41,185 | 2.3 ms | 5.6 ms | 2 of 2 |
| concord | 10 MB | 11 MB | 4.2% | 6.5% | 26.2 µs | 38,161 | 0.9 ms | 1.6 ms | 2 of 2 |

### 1,000 servers. Keeping servers, channels and roles

| | Memory, quiet | Memory, highest | CPU at average traffic | CPU at the peak | CPU per event, flat out | Events per second, flat out | Answer, median | Answer, p99 | Runs |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| discord.blood | 16 MB | 27 MB | 3.0% | 4.3% | 5.2 µs | 192,655 | 1.3 ms | 2.3 ms | 2 of 2 |
| discord.js | 115 MB | 665 MB | 9.9% | 12.5% | 16.4 µs | 69,055 | 1.4 ms | 2.8 ms | 2 of 2 |
| discordeno | 64 MB | 275 MB | 5.6% | 6.7% | 4.5 µs | 230,477 | 1.7 ms | 4.2 ms | 2 of 2 |
| twilight | 92 MB | 98 MB | 2.5% | 3.5% | 4.2 µs | 260,509 | 41.9 ms | 81.8 ms | 2 of 2 |
| serenity | 49 MB | 158 MB | 4.9% | 7.9% | 30.1 µs | 48,779 | 0.8 ms | 1.7 ms | 2 of 2 |
| dpp | 24 MB | 33 MB | 8.2% | 12.1% | 43.4 µs | 33,670 | 4.1 ms | 5.6 ms | 2 of 2 |
| discord.net | 89 MB | 482 MB | 19.1% | 22.2% | 27.1 µs | 41,465 | 2.3 ms | 5.9 ms | 2 of 2 |
| concord | 9 MB | 10 MB | 4.5% | 6.8% | 26.7 µs | 37,513 | 0.9 ms | 1.8 ms | 2 of 2 |
