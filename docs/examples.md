---
title: Command examples
description: "Handle slash command options, check ban permissions, show private buttons and defer a reply."
nav_order: 10
---

# Command examples

Use these handlers with the [starter bot](index.html#first-program). Dispatch commands and button clicks from `InteractionCreate` as shown in the [commands guide](commands.html).

## Commands with options

```rust
fn commands() -> Vec<discord.model.Command> {
    [
        discord.model.Command.new("roll", "Rolls a die")
            .with_option(discord.model.CommandOption.new(.Integer, "sides", "How many sides").required()),
        discord.model.Command.new("ban", "Bans someone")
            .with_option(discord.model.CommandOption.new(.User, "who", "User to ban"))
            .with_option(discord.model.CommandOption.new(.String, "user_id", "User ID if they are outside the server"))
            .with_default_member_permissions([.BanMembers]),
    ]
}

fn on_command(client: discord.Client, i: discord.model.Interaction, c: discord.model.CommandData) needs { discord.Io } fails { discord.model.Error } {
    match c.name {
        "roll" => {
            let sides = std.num.max(c.get_integer("sides") ?? 6, 1)
            let _ = client.reply(i, "You rolled ${std.sys.Clock.now().to_i64() % sides + 1}")?
        },
        "ban" => {
            let guild = i.guild_id ?? return
            client.defer_reply(i, true)?
            let target: Option<discord.model.UserId> = match (c.get("who"), c.get_string("user_id")) {
                (.Some(.User(id)), .None) => .Some(id),
                (.None, .Some(text)) => (try discord.model.UserId.from_str(text)).ok(),
                _ => .None,
            }
            let .Some(id) = target else {
                let _ = client.edit_reply(i, "Choose one user or enter one valid user ID.")?
                return
            }
            if !client.can_ban_member(i, id)? {
                let _ = client.edit_reply(i, "Check both Ban Members permissions and role positions.")?
                return
            }
            client.rest().ban_member(guild, id, 0, "Requested by ${i.user.id}")?
            let _ = client.edit_reply(i, "User banned.")?
        },
        _ => (),
    }
}
```

Use `client.rest().create_guild_command(client.application_id()?, guild, command)?` to add or update one command. `set_guild_commands` **replaces the whole guild list**. `set_commands` replaces the global list. Run these during deployment only.

Choose `who` for a member or enter `user_id` for someone outside the server. Register the updated `/ban` command to expose both options. The handler checks the caller’s and bot’s current permissions, then requires both to outrank a current member. Only a [confirmed Unknown Member](https://docs.discord.com/developers/topics/opcodes-and-status-codes#json-json-error-codes) skips the target role check. Other lookup errors abort the action.

## Embeds, buttons and private replies

```rust
fn ask(client: discord.Client, i: discord.model.Interaction) needs { discord.Io } fails { discord.model.Error } {
    let _ = client.reply(i, discord.model.MessageOptions {
        embeds: [discord.model.Embed.new().with_title("Delete everything?").with_color(0xC4162F)],
        components: [.buttons([discord.model.Button.new(.Danger, "yes", "Delete"), discord.model.Button.new(.Secondary, "no", "Keep")])],
        ephemeral: true,
    })?
}

fn on_click(client: discord.Client, i: discord.model.Interaction, c: discord.model.ComponentData) needs { discord.Io } fails { discord.model.Error } {
    let text = if c.custom_id == "yes" { "Deleted." } else { "Kept." }
    client.update(i, discord.model.MessageEdit { content: .Some(text), embeds: .Some([]), components: .Some([]) })?
}
```

## Work that takes longer

Call `defer_reply` within three seconds to acknowledge the interaction. You then have up to 15 minutes to edit the reply.

```rust
fn report(client: discord.Client, i: discord.model.Interaction) needs { discord.Io } fails { discord.model.Error } {
    client.defer_reply(i)?
    let text = "a long report"
    let _ = client.edit_reply(i, discord.model.MessageEdit { files: [discord.model.File.new("report.txt", std.bytes.of_str(text))] })?
}
```
