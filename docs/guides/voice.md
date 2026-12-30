---
title: Voice
seo_title: Play and receive audio in Discord voice with Blood
description: "Join a voice channel, play Opus audio and hear who speaks, from a Discord bot in Blood, with end-to-end encryption."
parent: When you need more
nav_order: 5
---

# Voice

At the end of this page, your bot plays songs in your voice channel. The whole bot is in [examples/jukebox](https://github.com/infinitytmbots/discord.blood/tree/main/examples/jukebox).

The package `discord.voice` joins voice channels, plays Opus audio and [receives what people say](#listen), on macOS and Linux. It has no video.

## Set up

Add the package to `deps` in your [`package.blood`](setup.html#2-make-a-project), and run `blood pkg lock`:

```rust
Dep {
    name: "discord.voice"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.6.1", path: "voice" }
    allow_ffi: true
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
```

`allow_ffi` lets it use C. It needs that for [libdave](https://github.com/discord/libdave), the library that Discord's own apps use for the end-to-end encryption of calls. [Security and limits](security-and-limits.html#voice) says who has audited it. A script puts it into the folder `lib` of your project:

```sh
curl -fsSLO https://raw.githubusercontent.com/infinitytmbots/discord.blood/v0.6.1/scripts/install-libdave.sh
sh install-libdave.sh
```

Put `discord.voice.run()` around the bot in `main`:

```rust
fn bot() -> u8 needs { discord.Io, discord.voice.Calls, Queue, std.sys.Fs, std.sys.Env } {
    let options = discord.Options { register: .Global, cache: [.VoiceStates] }
    discord.cli.run(options) { ctx, event => try on_event(ctx, event) }
}

pub fn main() -> u8 {
    provide { discord.Live, tls.awslc.Sys, tls.awslc.Live, discord.voice.Live, Queue.Memory } { discord.voice.run() { bot() } }
}
```

- `cache: [.VoiceStates]` also asks Discord for the events that joining needs.
- `Queue` is a service of this bot, which remembers what comes next.
- In the Developer Portal, give the bot the permissions **Connect** and **Speak**.

## Make a file that Discord can play

Discord takes Opus. [ffmpeg](https://ffmpeg.org/) makes an Opus file from almost anything:

```sh
ffmpeg -i song.mp3 -c:a libopus song.opus
```

## Join and play

```rust
fn Play.run(c: Play, ctx: discord.Context)
    needs { discord.Io, discord.voice.Calls, Queue, std.sys.Fs } fails { discord.Error } {
    if !songs().contains(c.song) { return ctx.reply("I don't have that song.", ephemeral: true)? }
    let guild = ctx.guild_id()?
    let channel = channel_of(ctx, guild)? ?? return ctx.reply("Join a voice channel first.", ephemeral: true)?
    ctx.defer_reply()?
    discord.voice.join(ctx.client, guild, channel)?
    if !Queue.add(guild, c.song) { return ctx.reply("${c.song} comes later.")? }
    ctx.reply("Playing ${c.song}.")?
    play_all(guild)?
}

/// The voice channel that the person is in.
fn channel_of(ctx: discord.Context, guild: discord.GuildId) -> Option<discord.ChannelId>
    needs { discord.Io } fails { discord.Error } {
    let state = ctx.client.voice_state(guild, ctx.user()?.id) catch { e => if e.is_not_found() { return .None } else { fail e } }
    state.channel_id
}
```

- `join` returns when the bot can be heard, which takes about a second. So call `ctx.defer_reply()` first. If the bot is in another channel of the server, it moves.
- If the channel is full, or the bot may not connect, `join` fails after 15 seconds. Discord doesn't say which it was.
- A bot has one call in each server, so the other functions take only the server's id.

## One after the other

`play` returns at once, and replaces what was playing. `wait` returns when it has ended:

```rust
/// Plays one song after the other, and then leaves.
fn play_all(guild: discord.GuildId)
    needs { discord.voice.Calls, Queue, std.sys.Fs, std.sys.Clock } fails { discord.Error } {
    defer {
        Queue.clear(guild)
        let _ = discord.voice.leave(guild)
    }
    while Queue.next(guild) is .Some(song) {
        discord.voice.play(guild, discord.voice.Audio.open("songs/$song.opus")?)?
        if !(discord.voice.wait(guild) is .Finished | .Stopped) { return }
    }
}
```

A handler that waits like this takes one of the bot's 32 places while the music plays. For music in more servers at once, raise [`concurrency`](scaling.html#many-events-at-once). Each call takes two threads more, or three while the bot listens, and Blood gives a process about 256.

## Listen

This command repeats what someone says. The whole bot is in [examples/echo](https://github.com/infinitytmbots/discord.blood/tree/main/examples/echo).

```rust
fn Echo.run(_: Echo, ctx: discord.Context) needs { discord.Io, discord.voice.Calls } fails { discord.Error } {
    let guild = ctx.guild_id()?
    let user = ctx.user()?.id
    let channel = channel_of(ctx, guild)? ?? return ctx.reply("Join a voice channel first.", ephemeral: true)?
    ctx.defer_reply()?
    discord.voice.join(ctx.client, guild, channel, self_deaf: false)?
    defer { let _ = discord.voice.leave(guild) }
    ctx.reply("Say something, and I'll repeat it.")?
    let said = listen_to(guild, user)?
    if said.is_empty() { return }
    discord.voice.play(guild, discord.voice.Audio.from_packets(said)?)?
    let _ = discord.voice.wait(guild)
}

/// Records one person until they pause for a second. Empty if they say nothing for ten seconds.
fn listen_to(guild: discord.GuildId, user: discord.UserId) -> Vec<Vec<u8>>
    needs { discord.voice.Calls, std.sys.Clock } fails { discord.Error } {
    let ears = discord.voice.listen(guild)?
    defer ears.close()
    let said: Vec<Vec<u8>> = []
    let last_ms: u64 = 0
    loop {
        let patience: u64 = if said.is_empty() { 10_000 } else { 1000 }
        match ears.read(timeout_ms: patience) {
            .Packet(p) if p.user == user => {
                said.push(p.opus.clone())
                last_ms = p.at_ms
            },
            // Others may keep talking.
            .Packet(p) => if p.at_ms > last_ms + patience { return said },
            .Nothing | .Over => return said,
        }
    }
}
```

`read` returns the next packet of any user. A packet is usually 20 ms of Opus, and has:

| | |
|---|---|
| `user` | The id of who spoke |
| `opus` | The audio. Decoding, mixing and speech recognition are up to the bot |
| `lost` | The number of packets of this user that are missing right before this one, so that a decoder can conceal the gap |
| `at_ms` | Arrival time in milliseconds since `listen`. Use it to find pauses and to align speakers |
| `is_silence()` | True for the packets that Discord's apps send when someone stops speaking |

- `join` deafens the bot unless you say `self_deaf: false`, and `listen` fails then. People see next to the bot's name whether it can hear them.
- Packets of one user are in order, without duplicates.
- Up to 1,000 unread packets are kept, which is 20 seconds of one speaker. Then the oldest are dropped: `lost` counts them, and the bot logs it.
- Listening continues when the bot moves to another channel or reconnects. `read` returns `.Over` when the bot has left, when it joins deafened, or when another handler calls `listen` for the same server.
- Ask people before you record them. In many places the law requires that. See also Discord's [Developer Policy](https://support-dev.discord.com/hc/en-us/articles/8563934450327-Discord-Developer-Policy).

## Everything else

| | |
|---|---|
| `discord.voice.pause(guild)`, `resume(guild)` | Holds the sound, and goes on. False if there was nothing to do |
| `discord.voice.stop(guild)` | Ends the sound. The bot stays |
| `discord.voice.leave(guild)` | Leaves the channel |
| `discord.voice.status(guild)` | The channel, who else is there, what plays, and how far it is |
| `discord.voice.stream(guild)` | Plays packets that you write one by one, such as a radio station. [`OggReader`](../docs/discord-voice.html#oggreader) takes them out of the output of ffmpeg |

- While nobody else is in the channel, the sound goes on unheard, as with a radio.
- If the connection breaks, the bot repairs it, and the sound goes on where it was. If that can't work, `wait` returns `.Lost`, and the reason is in the log.
- `wait` returns `.Removed` if someone took the bot out of the channel, and `.Left` if the bot left by itself.
- The bot stays when everybody else has left. `leave_if_alone` in the example changes that, with `discord.voice.status(guild)`, which also has who else is in the channel.
- On a stage, the bot is in the audience at first. `ctx.api().edit_current_voice_state(guild, .{ suppress: .Some(false) })` makes it a speaker.

## Tests

In tests, `discord.voice.Calls.Fake` takes the place of `discord.voice.Live`. Joining works at once, and `wait` doesn't wait:

```rust
assert fake.run("/skip") { ctx, event => try on_event(ctx, event) }? is .Handled
assert fake.reply().content == "Skipped."
```

`fake_speech` simulates speech. These are three packets, and the last one is silence:

```rust
discord.voice.fake_speech(GUILD, ME, [[0xf8, 1], [0xf8, 2], [0xf8, 0xff, 0xfe]])?
assert fake.run("/echo") { ctx, c: Echo => try c.run(ctx) }? is .Handled
```

`blood run -- try` can't join a voice channel.

## Put it online

The bot is two files now: the program and libdave. On the server, get libdave with the same script, and put it where the bot finds it:

```sh
sudo sh install-libdave.sh --to /usr/local/lib
```

The bot looks for it in the folder `lib` next to the program, in `/usr/local/lib`, and in the folder `lib` where it was started. If you pass the bot on to others, libdave's licenses, which the script puts next to it, go with it.

libdave needs glibc 2.38 or newer on Linux, which Ubuntu 24.04 and Debian 13 have. It doesn't run on Alpine.

If the computer is very busy, allow the bot to go first, so that the sound has no gaps. With systemd, that is the line `LimitRTPRIO=1` under `[Service]`. On macOS it does so by itself.

Next: [Scaling](scaling.html)
