---
title: discord.voice
description: "Reference for discord.voice in Blood: joining voice channels and playing Opus audio, with Discord's end-to-end encryption."
nav_order: 7
nav_exclude: true
version: 0.5.1
search_exclude: true
sitemap: false
canonical_url: https://discord.bloodpkgs.org/docs/discord-voice.html
---

<!-- Kept by tools/api from 0.5.1. -->

{% include old_version.html %}

{% raw %}

# discord.voice


Sound in voice channels.

- [`run`](#fn-run) goes around the bot in `main`, and keeps the connections.
- [`join`](#fn-join) and [`leave`](#fn-leave) take the bot into a voice channel and out of it.
- [`play`](#fn-play) plays an [`Audio`](#audio), and [`stream`](#fn-stream) takes packets one after the other.
- [`pause`](#fn-pause), [`resume`](#fn-resume), [`stop`](#fn-stop), [`wait`](#fn-wait) and [`status`](#fn-status) are about what plays.

A bot has one call in each server, so the server's id says which one is meant:

```rust
discord.voice.join(ctx.client, guild, channel)?
discord.voice.play(guild, discord.voice.Audio.open("song.opus")?)?
```

The package plays Opus audio. It doesn't receive or encode any, and has no video.

**Contents:** [`Audio`](#audio), [`DaveSession`](#davesession), [`DaveChange`](#davechange), [`Dave`](#dave), [`Ended`](#ended), [`Playback`](#playback), [`OggReader`](#oggreader), [`Io`](#io), [`Live`](#live), [`Host`](#host), [`Calls`](#calls), [`run`](#fn-run), [`join`](#fn-join), [`leave`](#fn-leave), [`play`](#fn-play), [`pause`](#fn-pause), [`resume`](#fn-resume), [`stop`](#fn-stop), [`wait`](#fn-wait), [`Status`](#status), [`status`](#fn-status), [`Stream`](#stream), [`stream`](#fn-stream)
{: .contents }

<h2 id="audio">Audio</h2>

```rust
pub struct Audio {
    // private fields
}
```

Opus audio, ready to be played with [`play`](#fn-play). It is held in memory: one hour takes about 45 MB. For more than
that, or for sound without an end, use [`stream`](#fn-stream).

This package doesn't decode or encode anything. ffmpeg makes a file that fits from almost everything else:

```sh
ffmpeg -i song.mp3 -c:a libopus song.opus
```

<h3 id="audio-open">Audio.open</h3>

```rust
pub fn Audio.open(path: str) -> Audio needs { std.sys.Fs } fails { discord.Error }
```

Reads an Ogg file with Opus audio, such as `song.opus`.

<h3 id="audio-from_ogg">Audio.from_ogg</h3>

```rust
pub fn Audio.from_ogg(bytes: [u8]) -> Audio fails { discord.Error }
```

Audio from the bytes of an Ogg file, for example one that was downloaded.

<h3 id="audio-from_packets">Audio.from_packets</h3>

```rust
pub fn Audio.from_packets(packets: Vec<Vec<u8>>) -> Audio fails { discord.Error }
```

Audio from Opus packets that you have already. Discord's own apps send 20 ms in each, but any length works.

<h3 id="audio-duration_ms">Audio.duration_ms</h3>

```rust
pub fn Audio.duration_ms(a: Audio) -> u64
```

How long it plays, in milliseconds.

<h2 id="davesession">DaveSession</h2>

```rust
pub struct DaveSession { pub number: u64 }
```

The number of a session of [`Dave`](#dave).

<h2 id="davechange">DaveChange</h2>

```rust
pub enum DaveChange {
    /// The group has changed. Its new key is used once Discord says so.
    Done,
    /// It wasn't about our group.
    Ignored,
    Failed,
}
```

What became of a change to the group of people who can hear each other.

<h2 id="dave">Dave</h2>

```rust
pub shareable service Dave {
    /// The highest version of the protocol, at least 1. Fails if it can't be used here, and says why.
    fn version() -> u64 fails { discord.Error }
    /// A session for the bot, in one call.
    fn open(user: discord.UserId) -> DaveSession fails { discord.Error }
    fn close(session: DaveSession)
    /// Leaves the group, and gets ready for a new one. Returns the key package for Discord.
    fn begin(session: DaveSession, version: u64, channel: discord.ChannelId) -> Vec<u8>
    /// Who Discord is, as the one that proposes who comes and goes.
    fn set_sender(session: DaveSession, data: [u8])
    /// Someone came or left. Only people who are here may be in the group.
    fn set_present(session: DaveSession, user: discord.UserId, is_here: bool)
    /// Takes in who should come and go, and returns the commit for Discord, or nothing.
    fn propose(session: DaveSession, data: [u8]) -> Vec<u8>
    fn commit(session: DaveSession, data: [u8]) -> DaveChange
    fn welcome(session: DaveSession, data: [u8]) -> DaveChange
    /// Uses the key of the group as it is now, for the sound with this number. False if there is none.
    fn use_key(session: DaveSession, ssrc: u32) -> bool
    /// One Opus packet, encrypted for the group. `.None` if that isn't possible.
    fn encrypt(session: DaveSession, ssrc: u32, opus: [u8]) -> Option<Vec<u8>>
    /// Why a change last failed, for the log.
    fn reason(session: DaveSession) -> str
}
```

Discord's end-to-end encryption, [DAVE](https://daveprotocol.com). Everybody in a voice channel is in a group that
agrees on keys, and Discord only passes the messages on.

[`Dave.Libdave`](#dave-libdave) uses Discord's own library. Another implementation can take its place:

```rust
provide { discord.Live, discord.voice.Host, MyDave } { .. }
```

Two tasks use one session at the same time: one calls `encrypt`, and one everything else.

<h3 id="dave-libdave">Dave.Libdave</h3>

```rust
pub layer Dave.Libdave: Dave needs { DaveLibrary }
```

Discord's own library, [libdave](https://github.com/discord/libdave). `scripts/install-libdave.sh` gets it.

It is a file, `libdave.dylib` or `libdave.so`, which is loaded from the first of these places that has it: the
folder `lib` next to the program, `/usr/local/lib`, and the folder `lib` where the bot was started.

<h3 id="dave-pretend">Dave.Pretend</h3>

```rust
pub layer Dave.Pretend: Dave
```

Stands in for the encryption in tests of this package, and of others that talk to a voice server. It protects
nothing: a packet gets the number of its key in front, so that a test can see which one was used.

The group is as simple: a commit or welcome that ends with a byte makes that the key, one that ends with 0 is
for somebody else, and one that ends with 255 is broken.

<h2 id="ended">Ended</h2>

```rust
pub enum Ended {
    /// It was played to the end.
    Finished,
    /// stop was called.
    Stopped,
    /// Something else was played instead.
    Replaced,
    /// The bot has left the voice channel, because it was told to or has stopped.
    Left,
    /// Someone took the bot out of the voice channel, or the channel or the server is gone.
    Removed,
    /// The connection to the voice channel broke, and couldn't be repaired. The discord.Observer hears why.
    Lost,
}
```

How a piece of audio came to its end.

<h2 id="playback">Playback</h2>

```rust
pub enum Playback { Nothing, Playing, Paused }
```

What a call does with sound.

<h2 id="oggreader">OggReader</h2>

```rust
pub struct OggReader {
    // private fields
}
```

Takes the Opus packets out of an Ogg stream, such as the output of ffmpeg, while it arrives:

```rust
let reader = discord.voice.OggReader.new()
for packet in reader.read(bytes)? { let _ = stream.write(packet) }
```

[`Audio.open`](#audio-open) does it for a whole file.

<h3 id="oggreader-new">OggReader.new</h3>

```rust
pub fn OggReader.new() -> OggReader
```

Makes a reader for one stream.

<h3 id="oggreader-read">OggReader.read</h3>

```rust
pub fn OggReader.read(mut r: OggReader, bytes: [u8]) -> Vec<Vec<u8>> fails { discord.Error }
```

Reads the next bytes, and returns the packets that are whole now. Fails if this isn't Ogg with Opus in it.

<h2 id="io">Io</h2>

```rust
pub bundle Io = { Calls, Dave, Steady }
```

What [`run`](#fn-run) needs besides `discord.Io`. The other functions only need [`Calls`](#calls).

<h2 id="live">Live</h2>

```rust
pub bundle Live = { Host, Dave.Libdave, DaveLibrary }
```

Everything for `provide` in `main`, next to `discord.Live`. The encryption is [`Dave.Libdave`](#dave-libdave).

<h2 id="host">Host</h2>

```rust
pub bundle Host = { Calls.Live, Steady }
```

[`Live`](#live) without the encryption, for use with another [`Dave`](#dave).

<h2 id="calls">Calls</h2>

```rust
pub shareable service Calls {
    // private fields
}
```

The calls that the bot is in, which all of its handlers share. Write `needs { discord.voice.Calls }` on functions
that play something.

Tests provide [`Calls.Fake`](#calls-fake).

<h3 id="calls-live">Calls.Live</h3>

```rust
pub layer Calls.Live: Calls needs { http.HostLookup, std.sys.Net, std.sys.Poll, std.sys.Clock, std.sys.Random, std.sys.TlsRoots }
```

The real thing.

<h3 id="calls-fake">Calls.Fake</h3>

```rust
pub layer Calls.Fake: Calls
```

For tests of a bot: joining always works, and what is played is over as soon as somebody waits for it. Nothing is
sent, and [`run`](#fn-run) isn't needed.

```rust
provide { discord.Live, discord.voice.Calls.Fake } {
    let fake = discord.Fake.new()?
    defer fake.close()
    assert fake.run("/play") { ctx, event => try on_event(ctx, event) }? is .Handled
    assert discord.voice.status(guild) is .Some(now) && now.playback is .Playing
}
```

<h2 id="fn-run">run</h2>

```rust
pub fn run<T: std.Portable>(body: () -> T) -> T needs { discord.Io, Io }
```

Keeps the calls of the bot while `body` runs, which is the bot:

```rust
pub fn main() -> u8 {
    provide { discord.Live, discord.voice.Live } {
        discord.voice.run() {
            discord.cli.run(discord.Options { cache: [.VoiceStates] }) { ctx, c: Play => try c.run(ctx) }
        }
    }
}
```

The bot needs the `GuildVoiceStates` intent, which `cache: [.VoiceStates]` adds. Each call takes two threads, next to
those of the shards and of `discord.Options.concurrency`. Blood gives a process about 256 in all.

All calls end when `body` returns.

<h2 id="fn-join">join</h2>

```rust
pub fn join(client: discord.Client, guild: discord.GuildId, channel: discord.ChannelId, options: discord.VoiceOptions = discord.VoiceOptions {}) needs { Calls, std.sys.Clock } fails { discord.Error }
```

Takes the bot into a voice channel, or moves it there from another one in the same server, where what plays goes on.
It returns once sound can be sent, and at once if the bot is there already.

The bot needs the permissions `Connect` and `Speak`. Discord doesn't say why it lets a bot in or not: if the channel
is full, or the bot may not connect, this fails with `Error.Network` after `timeout_ms`.

Joining takes about a second, so call `ctx.defer_reply()` first.

On a stage the bot is in the audience until `ctx.api().edit_current_voice_state` changes that.

<h2 id="fn-leave">leave</h2>

```rust
pub fn leave(guild: discord.GuildId) -> bool needs { Calls }
```

Takes the bot out of the voice channel. False if it wasn't in one.

<h2 id="fn-play">play</h2>

```rust
pub fn play(guild: discord.GuildId, move audio: Audio) needs { Calls } fails { discord.Error }
```

Plays something in the server's voice channel, instead of what plays there now. It returns at once: [`wait`](#fn-wait) for the
end if something should follow.

While nobody listens, it plays on without being heard, as a radio does.

Fails with `Error.Missing` if the bot isn't in a voice channel of that server.

<h2 id="fn-pause">pause</h2>

```rust
pub fn pause(guild: discord.GuildId) -> bool needs { Calls }
```

Holds what plays, until [`resume`](#fn-resume). False if nothing was playing.

<h2 id="fn-resume">resume</h2>

```rust
pub fn resume(guild: discord.GuildId) -> bool needs { Calls }
```

Goes on with what was paused. False if nothing was.

<h2 id="fn-stop">stop</h2>

```rust
pub fn stop(guild: discord.GuildId) -> bool needs { Calls }
```

Ends what plays. The bot stays in the channel. False if nothing was playing.

<h2 id="fn-wait">wait</h2>

```rust
pub fn wait(guild: discord.GuildId) -> Ended needs { Calls, std.sys.Clock }
```

Waits until what plays now has ended, and says how. If nothing plays, it returns at once. If the bot isn't in a
voice channel any more, it says why. A queue needs nothing more:

```rust
while next_song(guild) is .Some(path) {
    discord.voice.play(guild, discord.voice.Audio.open(path)?)?
    if !(discord.voice.wait(guild) is .Finished | .Stopped) { break }
}
```

A handler that waits keeps one of the `discord.Options.concurrency` places. Raise that for a bot that plays in
many servers.

<h2 id="status">Status</h2>

```rust
pub struct Status {
    pub channel: discord.ChannelId,
    pub playback: Playback,
    /// How much has been played of what plays now, or of what played last.
    pub position_ms: u64,
    /// Everybody else in the channel, also other bots. A moment passes until someone who comes or goes shows up here.
    pub others: Vec<discord.UserId>,
}
```

What the bot does in a server's voice channel, and with whom.

<h2 id="fn-status">status</h2>

```rust
pub fn status(guild: discord.GuildId) -> Option<Status> needs { Calls }
```

What the bot does in a server's voice channel. `.None` if it isn't in one.

<h2 id="stream">Stream</h2>

```rust
pub struct Stream {}  // private fields
```

Sound that comes piece by piece: see [`stream`](#fn-stream).

<h3 id="stream-write">Stream.write</h3>

```rust
pub fn Stream.write(s: Stream, packet: [u8]) -> bool needs { Calls, std.sys.Clock } fails { discord.Error }
```

Adds one Opus packet. While a second of sound is waiting, or the bot is paused, this waits too, so the bot can write
as fast as it likes. False if the stream is over, because something else plays or the bot has left.

<h3 id="stream-finish">Stream.finish</h3>

```rust
pub fn Stream.finish(s: Stream) needs { Calls }
```

Lets the stream end once everything in it has been played.

<h2 id="fn-stream">stream</h2>

```rust
pub fn stream(guild: discord.GuildId) -> Stream needs { Calls } fails { discord.Error }
```

Plays packets that the bot brings one after the other, instead of what plays now. This is for sound without an end,
such as a radio station, and for what is made while it plays, such as the output of ffmpeg:

```rust
let out = discord.voice.stream(guild)?
for packet in reader.read(bytes)? { if !out.write(packet)? { break } }
out.finish()
```

{% endraw %}
