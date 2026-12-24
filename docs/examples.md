---
title: A moderation bot
description: "A complete Discord moderation bot in Blood with subcommands, a button, a form and a service of its own."
parent: When you need more
nav_order: 3
---

# A moderation bot

This bot asks before it bans, keeps warnings, and lets people report messages from their menu. It is in [examples/moderation](https://github.com/infinitytmbots/discord.blood/tree/main/examples/moderation), with [tests](https://github.com/infinitytmbots/discord.blood/blob/main/examples/moderation/main_tests.blood).

**`main.blood`**:

```rust
@derive(discord.Commands)
enum Slash {
    /// Bans someone, after asking you
    @discord.Commands(permission: .BanMembers, bot_permission: .BanMembers)
    Ban {
        /// Who to ban
        who: discord.User,
        /// Which of their messages to delete
        delete: Option<Period>,
    },
    /// Warns members
    @discord.Commands(permission: .ModerateMembers)
    Warn(Warn),
    @discord.Commands(menu: .Message, name: "Report", guild_only, cooldown: 30)
    Report { message: discord.Message },
}

@derive(discord.Commands)
enum Warn {
    /// Warns a member
    Add {
        /// Who to warn
        who: discord.Member,
        /// What they did
        @discord.Commands(max_length: 200)
        reason: str,
    },
    /// Shows the warnings someone has
    List {
        /// Whose warnings
        who: discord.User,
    },
}

@derive(discord.Choices, Copy)
enum Period { LastHour, LastDay, LastWeek }

@derive(discord.Components, Copy)
enum Click {
    @discord.Components(permission: .BanMembers)
    Ban { who: discord.UserId, delete: Option<Period> },
    Cancel,
}

@derive(discord.Modals)
enum Form {
    /// Report a message
    Report {
        @discord.Modals(state)
        channel: discord.ChannelId,
        @discord.Modals(state)
        message: discord.MessageId,
        /// What is wrong with it?
        @discord.Modals(paragraph, max_length: 1000)
        what: str,
    },
}

@derive(discord.Events)
enum Action { Command(Slash), Click(Click), Form(Form) }

/// Where the reports go, from the environment.
@derive(Copy)
struct Settings { reports: discord.ChannelId }

fn on_action(ctx: discord.Context, action: Action, settings: Settings) needs { discord.Io, Warnings } fails { discord.Error } {
    match action {
        .Command(.Ban { who, delete }) => ask(ctx, who, delete)?,
        .Command(.Warn(command)) => on_warn(ctx, command)?,
        .Command(.Report { message }) => ctx.show_modal(Form.Report { channel: message.channel_id, message: message.id, what: "" })?,
        .Click(.Ban { who, delete }) => ban(ctx, who, delete)?,
        .Click(.Cancel) => ctx.update(closing("Nothing happened."))?,
        .Form(.Report { channel, message, what }) => {
            let link = "https://discord.com/channels/${ctx.guild_id()?}/$channel/$message"
            let report = discord.Embed.new().with_title("Report").with_description(what).with_url(link)
            let _ = ctx.client.send(settings.reports, report)?
            ctx.reply(privately("Thank you. The moderators will look at it."))?
        },
    }
}

fn ask(ctx: discord.Context, who: discord.User, delete: Option<Period>) needs { discord.Io } fails { discord.Error } {
    ctx.reply(discord.MessageOptions {
        content: "Ban ${who.mention()}?"
        components: [.buttons([
            discord.Button.new(.Danger, Click.Ban { who: who.id, delete }, "Ban"),
            discord.Button.new(.Secondary, Click.Cancel, "Cancel"),
        ])]
        ephemeral: true
    })?
}

fn ban(ctx: discord.Context, who: discord.UserId, delete: Option<Period>) needs { discord.Io } fails { discord.Error } {
    ctx.defer_update()?
    // The permission is checked already. This is about whose role is higher.
    if !ctx.client.can_ban_member(ctx.interaction()?, who)? { fail .Refused("You and I both need a higher role than they have.") }
    let seconds: u64 = match delete { .None => 0, .Some(.LastHour) => 3600, .Some(.LastDay) => 86_400, .Some(.LastWeek) => 604_800 }
    ctx.client.rest().ban_member(ctx.guild_id()?, who, seconds, "Asked for by ${ctx.user()?.username}")?
    ctx.update(closing("${discord.user_mention(who)} is banned."))?
}

fn on_warn(ctx: discord.Context, command: Warn) needs { discord.Io, Warnings } fails { discord.Error } {
    let guild = ctx.guild_id()?
    match command {
        .Add { who, reason } => {
            let user = who.user ?? return
            let count = Warnings.add(guild, user.id, reason)
            ctx.reply("${user.mention()} has been warned: $reason ($count in all)")?
        },
        .List { who } => {
            let list = Warnings.of(guild, who.id)
            ctx.reply(privately(if list.is_empty() { "None." } else { std.text.join(list, "\n") }))?
        },
    }
}

fn privately(text: str) -> discord.MessageOptions { discord.MessageOptions { content: text.clone(), ephemeral: true } }

/// Changes a question to its answer, and takes the buttons away.
fn closing(text: str) -> discord.MessageEdit { discord.MessageEdit { content: .Some(text.clone()), components: .Some([]) } }

pub fn main() -> u8 {
    provide { discord.Live, Warnings.Memory } {
        let id = std.sys.Env.var("REPORTS_CHANNEL_ID") ?? ""
        let reports = discord.ChannelId.from_str(id) catch {
            std.Malformed { .. } => {
                std.sys.Stdio.eprintln("Set REPORTS_CHANNEL_ID to the id of the channel for reports.")
                return 1
            },
        }
        let settings = Settings { reports }
        discord.run { ctx, action => try on_action(ctx, action, settings) }
    }
}
```

**`warnings.blood`** forgets everything when the bot stops. [A database](database.html) shows how to keep it.

```rust
shareable service Warnings {
    /// Returns how many the person has now.
    fn add(guild: discord.GuildId, user: discord.UserId, reason: str) -> u64
    fn of(guild: discord.GuildId, user: discord.UserId) -> Vec<str>
}

layer Warnings.Memory: Warnings {
    let lists: std.sync.Mutex<Map<str, Vec<str>>> = std.sync.Mutex.new(Map.new())
    fn add(guild: discord.GuildId, user: discord.UserId, reason: str) -> u64 {
        lists.with { mut all =>
            let list = all.remove("$guild/$user") ?? []
            list.push(reason.clone())
            let count = list.len()
            all.insert("$guild/$user", list)
            count
        }
    }
    fn of(guild: discord.GuildId, user: discord.UserId) -> Vec<str> { lists.with { mut all => all.lookup("$guild/$user") ?? [] } }
}
```

Run it with the id of a channel for the reports. To copy an id, turn on **Developer Mode** in Discord under **Advanced**, and right-click the channel.

```sh
REPORTS_CHANNEL_ID=123 blood run moderation.main
```

A permission doesn't say whose role is higher. `can_ban_member` asks Discord for the current roles of all three: the moderator, the bot and the person to ban.

Next: [Scaling](scaling.html)
