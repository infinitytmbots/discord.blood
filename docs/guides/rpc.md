---
title: Rich Presence
seo_title: Discord Rich Presence in Blood
description: "Show on Discord what the user of your program is doing, with Rich Presence in Blood and discord.rpc: details, pictures, buttons and invitations to a game."
parent: When you need more
nav_order: 10
---

# Rich Presence

`discord.rpc` is for games and other programs on the user's own computer. It talks to the Discord app there, and shows on the user's profile what they are doing. It has nothing to do with bots: a bot sets its status with `client.set_presence`.

It works on macOS, Windows and Linux, also with Discord from Flatpak or Snap. **Windows support is new,** and hasn't been tried with the real app yet. Blood itself is experimental there.

## Set up

Make an application in the [Developer Portal](https://discord.com/developers/applications). Its name is what Discord shows after "Playing". You need its **Application ID**, and no token.

Add these to `deps` in your `package.blood`, and run `blood pkg lock`. You also need the grants from [Set up](setup.html#2-make-a-project).

```rust
Dep {
    name: "discord"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.7.1", path: "discord" }
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
Dep {
    name: "discord.rpc"
    source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.7.1", path: "rpc" }
    allow_ffi: true
    caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
}
Dep { name: "tls", source: .Blood, caps: [.Fs] }
```

`allow_ffi` lets it call the functions of Windows for named pipes, which is how Discord listens there. Blood asks for it on every system. The package has no C code.

## Show what the user is doing

Make a client in `main`, inside `provide { std.sys.Host, discord.rpc.Live, std.tasks.PoolTasks } { .. }`. `PoolTasks` is for the `fork` further down:

```rust
let app = discord.rpc.Client.new(discord.ApplicationId.new(id))
defer app.close()
```

Then set the activity whenever something changes:

```rust
fn show_level(app: discord.rpc.Client, level: u64) needs { discord.rpc.Io } fails { discord.rpc.Error } {
    app.set_activity(discord.rpc.Activity {
        details: "Level $level"
        state: "Looking for the key"
        start: .Some(std.sys.Clock.wall())
        large_image: .{ image: "castle", text: "The castle" }
        party: .Some(.{ id: "party-7", size: 2, max: 4 })
    })?
}
```

- `castle` is a picture under **Rich Presence, Art Assets** in the Developer Portal. The address of a picture works too.
- `clear_activity()` removes the activity. It also goes away when the program ends.
- `kind` can be `.Listening`, `.Watching` or `.Competing` instead of `.Playing`.
- `buttons` are links under the activity. **You don't see them on your own profile,** only others do.
- Discord shows at most five changes in 20 seconds.

[All fields](../docs/discord-rpc.html#activity)

## If Discord isn't running

Then `set_activity` fails with `.NotRunning`. Your program can ignore that: the client remembers the activity, and sets it when Discord is there. A `subscribe` that fails isn't remembered, so call it again later.

That happens with the next call. If your program doesn't call it for a long time, let `app.run()` watch the connection next to it, as the [example](https://github.com/infinitytmbots/discord.blood/tree/main/examples/presence) does:

```rust
scope {
    // Brings the activity back when Discord was closed meanwhile.
    let link = fork { app.run() catch { e => std.sys.Stdio.eprintln("$e") } }
    run_timer(app, std.sys.Env.arg(0) ?? "Learning Blood", 4)
    app.stop()
    link.join_ok()
}
```

## Let friends join a game

With a `join_secret`, the user can invite others from Discord, and others can ask to join:

```rust
fn invite(app: discord.rpc.Client) needs { discord.rpc.Io } fails { discord.rpc.Error } {
    app.subscribe(.ActivityJoin)?
    app.subscribe(.ActivityJoinRequest)?
    app.set_activity(discord.rpc.Activity {
        details: "In the lobby"
        party: .Some(.{ id: "party-7", size: 1, max: 4 })
        join_secret: "join-party-7"
    })?
}

fn listen(app: discord.rpc.Client) needs { discord.rpc.Io, std.sys.Stdio } fails { discord.rpc.Error } {
    while app.next_event()? is .Some(event) {
        match event {
            .ActivityJoin { secret } => std.sys.Stdio.eprintln("Joining $secret"),
            .ActivityJoinRequest(user) => app.accept_join_request(user.id)?,
            _ => (),
        }
    }
}
```

The friend's game gets the secret, and connects them. `next_event` also watches the connection, so `run` isn't needed. A game can call `app.next_event(0)` in each frame instead, which doesn't wait for news. Only while another task connects to Discord does it wait for that, usually for a moment, and for some seconds if Discord hangs. `set_activity` and the other calls wait for Discord's answer.

## What needs Discord's approval

The other commands read the user's servers and channels, move them between voice channels, and change their voice settings. **Discord only lets approved applications use them,** and up to 50 testers of the others, whom you add in the Developer Portal. The user also has to agree:

```rust
fn log_in(app: discord.rpc.Client, get_token: str -> discord.Token)
    needs { discord.rpc.Io } fails { discord.rpc.Error } {
    let code = app.authorize(["identify", "rpc"])?
    let session = app.authenticate(get_token(code))?
    if session.scopes.contains("rpc") { app.edit_voice_settings(.{ mute: .Some(true) })? }
}
```

`get_token` swaps the code for a token, with [`exchange_code`](../docs/discord-rest.html#client-exchange_code). That needs the application's secret. **Never put the secret into a program that others download.** Do this step on your own server.

[All commands](../docs/discord-rpc.html#client-authorize) · [All events](../docs/discord-rpc.html#topic)

## Test it

`discord.rpc.Fake` is a Discord app inside the test:

```rust
test "the profile shows the level" {
    provide { std.sys.Host, discord.rpc.Live } {
        let fake = discord.rpc.Fake.new()
        defer fake.close()
        let app = fake.client()
        defer app.close()
        show_level(app, 3)?
        assert fake.activity() is .Some(a) && a.details == "Level 3"
    }
}
```

`fake.emit(..)` lets something happen in the app, `fake.quit()` closes it, and `fake.reply(..)` sets the answer to a command.

Next: [Security and limits](security-and-limits.html)
