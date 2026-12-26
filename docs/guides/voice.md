---
title: Voice
seo_title: Play audio in Discord voice with Blood
description: "Join a voice channel and play Opus audio from a Discord bot in Blood, with a queue, pauses, and end-to-end encryption."
parent: When you need more
nav_order: 4
---

# Voice

At the end of this page, your bot plays songs in your voice channel. The whole bot is in [examples/jukebox](https://github.com/infinitytmbots/discord.blood/tree/main/examples/jukebox).

The package `discord.voice` joins voice channels and plays Opus audio, on macOS and Linux. It can't record or listen, and has no video.

## Set up

Add the package to `deps` in your [`package.blood`](setup.html#2-make-a-project), and run `blood pkg lock`:

```rust
Dep {
    name: "discord.voice"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.5.0", path: "voice" }
    allow_ffi: true
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
```

`allow_ffi` lets it use C. It needs that for [libdave](https://github.com/discord/libdave), Discord's library for the end-to-end encryption of calls. A script puts it into the folder `lib` of your project:

```sh
curl -fsSLO https://raw.githubusercontent.com/infinitytmbots/discord.blood/v0.5.0/scripts/install-libdave.sh
sh install-libdave.sh
```

Put `discord.voice.run()` around the bot in `main`:

```rust
fn bot() -> u8 needs { discord.Io, discord.voice.Calls, Queue, std.sys.Fs, std.sys.Env } {
    let options = discord.Options { register: .Global, cache: [.VoiceStates] }
    discord.cli.run(options) { ctx, event => try on_event(ctx, event) }
}

pub fn main() -> u8 {
    provide { discord.Live, discord.voice.Live, Queue.Memory } { discord.voice.run() { bot() } }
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

A handler that waits like this takes one of the bot's 32 places while the music plays. For music in more servers at once, raise [`concurrency`](scaling.html#many-events-at-once). Each call takes two threads more, and Blood gives a process about 256.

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
