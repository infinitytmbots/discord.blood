---
title: 8. A database
description: "Let a Discord bot in Blood remember things in a SQLite file."
nav_order: 9
---

# A database

At the end of this page, `/thanks` gives someone a point, and the bot still knows it after a restart. The points are in a SQLite file, so you need no server.

**`package.blood`**: add this line to `deps`, under the one for `discord`. Then run `blood pkg lock`.

```rust
Dep { name: "bsqlite", source: .Blood, caps: [.Clock, .Fs, .Stdio] }
```

**`points.blood`** is a new file next to `main.blood`:

```rust
namespace points

/// What the bot remembers.
shareable service Points {
    /// Adds a point, and returns how many there are now.
    fn add(user: discord.UserId) -> i64 fails { discord.Error }
    fn count(user: discord.UserId) -> i64 fails { discord.Error }
}

/// Keeps the points in a SQLite file.
layer Points.Stored(path: str): Points needs { std.sys.Fs } fails { discord.Error } {
    let db: std.sync.Mutex<bsqlite.Database> = open(path)?
    defer close(move db)
    fn add(user: discord.UserId) -> i64 fails { discord.Error } {
        let id = [bsqlite.OwnedVal.Text(std.bytes.of_str("$user"))]
        first(db.with { mut d => try d.returning_params("INSERT INTO points(user, count) VALUES(?, 1) ON CONFLICT(user) DO UPDATE SET count = count + 1 RETURNING count", id) })?
    }
    fn count(user: discord.UserId) -> i64 fails { discord.Error } {
        let id = [bsqlite.OwnedVal.Text(std.bytes.of_str("$user"))]
        first(db.with { mut d => try d.query_params("SELECT count FROM points WHERE user = ?", id) })?
    }
}

/// Keeps them until the program ends, for tests.
layer Points.Memory: Points {
    let points: std.sync.Mutex<Map<u64, i64>> = std.sync.Mutex.new(Map.new())
    fn add(user: discord.UserId) -> i64 {
        points.with { mut all =>
            let count = (all.lookup(user.get()) ?? 0) + 1
            all.insert(user.get(), count)
            count
        }
    }
    fn count(user: discord.UserId) -> i64 { points.with { mut all => all.lookup(user.get()) ?? 0 } }
}

fn open(path: str) -> std.sync.Mutex<bsqlite.Database> needs { std.sys.Fs } fails { discord.Error } {
    let db = bsqlite.Database.open_rw(path) catch { e => fail .Config("can't open $path: $e") }
    errdefer bsqlite.Database.close(move db)
    let _ = db.exec("CREATE TABLE IF NOT EXISTS points(user TEXT PRIMARY KEY, count INTEGER NOT NULL)") catch { e => fail .Config("can't use $path: $e") }
    std.sync.Mutex.new(db)
}

fn close(move db: std.sync.Mutex<bsqlite.Database>) needs { std.sys.Fs } { bsqlite.Database.close(std.sync.Mutex.into_inner(move db)) }

/// The number in the first row, or 0 if there is none.
fn first(found: Result<bsqlite.RowSet, bsqlite.Error>) -> i64 fails { discord.Error } {
    match found {
        .Ok(rows) => if rows.cell(0, 0) is .Some(.Int(n)) { n } else { 0 },
        .Err(e) => fail .Config("the database failed: $e"),
    }
}
```

Write `namespace mybot` in the first line, as in your other files.

A `service` says what can be done, and a `layer` does it. So the bot can use the file, and a test can use the one in memory. `shareable` is needed because several commands can run at once. The `Mutex` lets one after the other at the file.

**`main.blood`** has two changes. `on_command` says that it `needs` the points, and `main` provides them:

```rust
@derive(discord.Commands)
enum Slash {
    /// Gives someone a point
    @discord.Commands(guild_only)
    Thanks {
        /// Who helped you
        who: discord.User,
    },
    /// Shows how many points someone has
    Points {
        /// Whose points
        who: discord.User,
    },
}

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io, Points } fails { discord.Error } {
    match command {
        .Thanks { who } => {
            if who.id == ctx.user()?.id { fail .Refused("You can't thank yourself.") }
            ctx.reply("Thank you, ${who.mention()}! Points: ${Points.add(who.id)?}")?
        },
        .Points { who } => ctx.reply("Points of ${who.display_name()}: ${Points.count(who.id)?}")?,
    }
}

pub fn main() -> u8 fails { discord.Error } {
    provide { discord.Live, Points.Stored("points.db") } {
        discord.run { ctx, command => try on_command(ctx, command) }
    }
}
```

Try it twice, and the points go up:

```sh
blood run -- try /thanks who:7
```

The `?` in the SQL stands for a value. Never put what people typed into the SQL text itself.

Another database works the same way: write a layer that uses it. Blood has packages for [PostgreSQL and Redis](https://github.com/anomalyco/blood/tree/HEAD/pkg).

Next: [Tests](testing.html)
