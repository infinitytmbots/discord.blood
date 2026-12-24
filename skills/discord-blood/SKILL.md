---
name: discord-blood
description: Build, change, test or debug a Discord bot with discord.blood, the Discord library for the Blood language. Use when a task is about a Discord bot in Blood, or touches `discord.run`, `discord.Commands`, `discord.Components`, `discord.Modals`, `discord.Context` or `discord.Fake`.
---

# discord.blood

A bot is enums and one function. The doc comments, variants and fields of an enum are the commands, buttons and forms that people see, and the compiler refuses what Discord would refuse. **You can run everything without a token**, so check your own work before you say that it's done.

## The loop

```sh
blood check                                # says what is wrong with the code and with the commands
blood run -- try                           # lists the commands
blood run -- try "/give role:7 who:500"    # uses one, and prints the answer with its buttons, embeds and files
blood test                                 # commands, clicks and forms, against a pretend Discord
```

People, roles and channels are numbers in `try` and in tests, and exist. A changed command is only done when `try` shows what it should.

The token belongs to the person. Don't ask for it, print it or write it into a file. `blood run -- check` tests the login, and `blood run` starts the bot. Both read `DISCORD_TOKEN`.

## Look things up

In a project that has the library, this is exact and needs no network:

```sh
blood map --sig 'discord.Context.*'        # what a handler can do
blood map --sig 'discord.*Embed*'          # search by name
blood show --docs discord.MessageOptions   # one thing, with its comments
```

Guides are at https://discord.bloodpkgs.org/llms.txt, one page for each topic. Don't load `llms-full.txt`: it is about 120,000 tokens. Blood itself comes with a skill: `blood guide list`, and `share/skill/SKILL.md` in the toolchain.

## A new bot

`blood new mybot`, then replace `package.blood` and run `blood pkg lock`:

```rust
Package {
    name: "mybot"
    entry: "mybot.main"
    deps: [
        Dep {
            name: "discord"
            source: .Git { url: "https://github.com/infinitytmbots/discord.blood", tag: "v0.3.0", path: "discord" }
            caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]
        }
    ]
    grants: [
        Grant { via: ["discord", "http"], caps: [.Clock, .Fs, .Net, .Process, .Random, .Scheduler] }
        Grant { via: ["discord", "http", "schedule"], caps: [.Clock] }
        Grant { via: ["discord", "http", "tls"], caps: [.Fs] }
        Grant { via: ["discord", "http", "tls.io"], caps: [.Fs, .Net] }
    ]
}
```

This is all of `main.blood`:

```rust
namespace mybot

@derive(discord.Commands)
enum Slash {
    /// Shows since when someone has been on Discord
    Since {
        /// Whose account
        who: discord.User,
    },
}

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Since { who } => ctx.reply("${who.display_name()} joined Discord on ${discord.time_mention(who.id.created_at(), .LongDate)}")?,
    }
}

pub fn main() -> u8 {
    provide { discord.Live } {
        discord.run { ctx, command => try on_command(ctx, command) }
    }
}
```

## Buttons, forms and events

One more enum takes several kinds of events. What a button or form must remember goes into its fields, so it works after a restart too.

```rust
@derive(discord.Components, Copy)
enum Click {
    @discord.Components(permission: .ManageRoles)
    Give { role: discord.RoleId, who: discord.UserId },
    Cancel,
}

@derive(discord.Events)
enum Action { Command(Slash), Click(Click) }
```

```rust
            ctx.reply(discord.MessageOptions {
                content: "Give ${role.name} to ${user.mention()}?"
                components: [.buttons([
                    discord.Button.new(.Success, Click.Give { role: role.id, who: user.id }, "Yes"),
                    discord.Button.new(.Secondary, Click.Cancel, "Cancel"),
                ])]
            })?
```

| For | Write |
|---|---|
| a form | an enum with `@derive(discord.Modals)`, opened with `ctx.show_modal(Form.Feedback { .. })?` |
| messages and joins | variants that are named after the event: `MessageCreate(discord.Message)`, `GuildMemberAdd(discord.GuildMember)`. The intents follow by themselves |
| limits | `@discord.Commands(min: 1, max: 10)`, `max_length: 100` on an option |
| who may use it | `@discord.Commands(permission: .BanMembers, guild_only, cooldown: 10)` on a command |
| fixed choices | an enum with `@derive(discord.Choices, Copy)` as the type of the option |
| an answer for one person | `ctx.reply(discord.MessageOptions { content: "..", ephemeral: true })?` |
| to say no | `fail .Refused("The queue is full.")`. The person reads it, and nothing is logged |
| any other request | `ctx.client.rest()`: `blood map --sig 'discord.rest.Client.*'` |

## Tests

```rust
test "/since answers with a date" {
    provide { discord.Live } {
        let fake = discord.Fake.new()?
        defer fake.close()
        fake.run("/since who:500") { ctx, command => try on_command(ctx, command) }?
        assert fake.reply().content.starts_with("user500 joined Discord on <t:")
    }
}
```

`fake.reply()` has the `content`, `embeds`, `components`, `files` and `ephemeral` of the last answer. `fake.handle(fake.click(Click.Cancel)) { .. }` clicks, `fake.submit(Form.Feedback { .. })` sends a form, and `fake.allow([.ManageRoles])` gives the person permissions. They have none at first.

## What goes wrong

- Every command and option needs a `///` comment. Discord shows it to people.
- Options with `Option` come after those that people must fill in.
- Discord waits 3 seconds for the first answer. Call `ctx.defer_reply()?` before slow work, with `true` if only the person should see the answer.
- Several events are handled at once. A service that handlers share must be a `shareable service`.
- A closure can't be inside the one for `discord.run`. Move the work into a function.
- When you rename a variant of a button enum, keep `@discord.Components(name: "old")`, or buttons in old messages stop working.
- A `match` without `_` over one of Discord's enums needs the arm `.Other(_)`.
