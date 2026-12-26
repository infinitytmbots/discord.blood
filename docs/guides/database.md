---
title: 9. A database
seo_title: Save data in a Discord bot with SQLite
description: "Let a Discord bot in Blood remember things in a SQLite file."
nav_order: 10
redirect_from: /database.html
---

# A database

At the end of this page, `/thanks` gives a user a point, persisted in a SQLite file.

## Add the package

Add this line to `deps` in **`package.blood`**, under the one for `discord`. Then run `blood pkg lock`.

```rust
Dep { name: "bsqlite", source: .Blood, caps: [.Clock, .Fs, .Stdio] }
```

## Store the points

**`points.blood`** is a new file next to `main.blood`. Use the namespace of your package, `mybot` in this guide, in place of `points`.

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

fn close(move db: std.sync.Mutex<bsqlite.Database>) needs { std.sys.Fs } {
    bsqlite.Database.close(std.sync.Mutex.into_inner(move db))
}

/// The number in the first row, or 0 if there is none.
fn first(found: Result<bsqlite.RowSet, bsqlite.Error>) -> i64 fails { discord.Error } {
    match found {
        .Ok(rows) => if rows.cell(0, 0) is .Some(.Int(n)) { n } else { 0 },
        .Err(e) => fail .Config("the database failed: $e"),
    }
}
```

- A **service** is an interface, here with `add` and `count`. A **layer** implements it: `Points.Stored` for the bot, and `Points.Memory` for tests.
- Handlers run concurrently. `shareable` allows a service to be used from several of them, and the `Mutex` serializes access to the file.
- `defer` closes the file when the program ends, and `errdefer` only if `open` fails halfway.
- The `?` in the SQL is a bound parameter. **Never interpolate user input into SQL**, or you open the bot to SQL injection.

## Use it

In **`main.blood`**, functions that use the points say so in `needs`, and `main` provides them:

```rust
/// Gives someone a point
@derive(discord.SlashCommand)
@discord.SlashCommand(guild_only)
struct Thanks {
    /// Who helped you
    who: discord.User,
}

fn Thanks.run(c: Thanks, ctx: discord.Context) needs { discord.Io, Points } fails { discord.Error } {
    if c.who.id == ctx.user()?.id { return ctx.reply("You can't thank yourself.")? }
    ctx.reply("Thank you, ${c.who.mention()}! Points: ${Points.add(c.who.id)?}")?
}

/// Shows how many points someone has
@derive(discord.SlashCommand)
@discord.SlashCommand(name: "points")
struct ShowPoints {
    /// Whose points
    who: discord.User,
}

fn ShowPoints.run(c: ShowPoints, ctx: discord.Context) needs { discord.Io, Points } fails { discord.Error } {
    ctx.reply("Points of ${c.who.display_name()}: ${Points.count(c.who.id)?}")?
}

@derive(discord.Events)
enum Bot { Thanks(Thanks), ShowPoints(ShowPoints) }

fn on_event(ctx: discord.Context, event: Bot) needs { discord.Io, Points } fails { discord.Error } {
    match event {
        .Thanks(c) => c.run(ctx)?,
        .ShowPoints(c) => c.run(ctx)?,
    }
}

pub fn main() -> u8 needs { std.sys.Stdio } {
    provide { discord.Live, Points.Stored("points.db") } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, event => try on_event(ctx, event) }
    } catch { e => discord.cli.exit_code(.Err(e)) }
}
```

If the file can't be opened, `catch` prints the reason and stops the bot. `main` needs `std.sys.Stdio`, the terminal, for that.

Try it twice, and the points go up:

```sh
blood run -- try /thanks who:7
```

`try` only fakes Discord. The points are written to the real file.

Other state goes into a service as well. For a cooldown, store when each user last ran the command. An in-memory layer such as `Points.Memory` is enough.

For another database, write a layer that uses it. Blood has packages for [PostgreSQL and Redis](https://github.com/anomalyco/blood/tree/HEAD/pkg).

Next: [Tests](testing.html)
