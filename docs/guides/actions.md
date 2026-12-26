---
title: 4. Channels, roles and messages
seo_title: Channels, roles and messages in Blood
description: "Send messages to other channels, react, start threads, give roles, and make channels with a Discord bot in Blood."
nav_order: 5
redirect_from: /actions.html
---

# Channels, roles and messages

At the end of this page, `/ticket` opens a private channel for the user and the bot.

`ctx` responds to the interaction. **`ctx.api()` is the REST client for everything else**, with a method for each [endpoint](../docs/discord-rest.html).

```rust
/// Opens a private channel for you
@derive(discord.SlashCommand)
@discord.SlashCommand(guild_only)
struct Ticket {
    /// What you need help with
    @discord.SlashCommand(max_length: 100)
    topic: str,
}

fn Ticket.run(c: Ticket, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.defer_reply(ephemeral: true)?
    let guild = ctx.guild_id()?
    let person = ctx.user()?.id
    let bot = ctx.api().get_current_user()?.id
    let channel = ctx.api().create_channel(guild, .{
        name: "ticket"
        topic: c.topic.clone()
        permission_overwrites: [
            .{ who: .Role(guild.everyone()), deny: .of([.ViewChannel]) },
            .{ who: .Member(person), allow: .of([.ViewChannel, .SendMessages]) },
            .{ who: .Member(bot), allow: .of([.ViewChannel, .SendMessages]) },
        ]
    })?
    let _ = ctx.api().create_message(channel.id, "${discord.user_mention(person)} needs help with: ${c.topic}")?
    ctx.reply("Your ticket: ${channel.mention()}")?
}
```

- These are several requests, so `ctx.defer_reply` comes first.
- `.{ .. }` is a struct literal with an inferred type, here `discord.NewChannel`.
- `permission_overwrites` hide the channel from `@everyone` and show it to the user and the bot. Without the last one, the bot would lock itself out.
- `run` borrows `c`, so the string has to be cloned. Strings are never copied implicitly.
- `let _ =` discards the result, here the created message.

The bot needs the permission **Manage Channels**: see [What the bot may do](errors.html#the-bots-permissions).

`try` can't run this command. It fetches the bot's own user, and `try` has no data to return. In a [test](testing.html#stub-api-responses), you can stub the response.

## Messages

```rust
fn announce(client: discord.Client, channel: discord.ChannelId) needs { discord.Io } fails { discord.Error } {
    let api = client.api()
    let sent = api.create_message(channel, "Hello!")?
    api.create_reaction(channel, sent.id, "👍")?
    let _ = api.create_message(channel, discord.Embed.new().with_title("News").with_description("Version 2 is out."))?
    let _ = api.edit_message(channel, sent.id, "Hello, everyone!")?
    let _ = api.create_message(channel, discord.MessageOptions {
        content: "The full list is attached.",
        files: [discord.File.new("changes.txt", std.bytes.of_str("..."))],
        reply_to: .Some(sent.id),
    })?
}
```

`create_message` takes the same as `ctx.reply`, but nothing can be ephemeral. This function takes the client, so it also works without a command. Inside a command, that is `ctx.client`.

For a reaction with an emoji of your server, write `discord.Emoji.custom("name", id)` instead of `"👍"`.

A direct message goes to a channel, too, which you ask for first:

```rust
fn tell(client: discord.Client, user: discord.UserId, text: str) needs { discord.Io } fails { discord.Error } {
    let direct = client.api().create_dm(user)?
    let _ = client.api().create_message(direct.id, text)?
}
```

This fails if the user has blocked the bot or disabled direct messages.

## Threads

A thread is a channel as well. Start one from a message, and write to it by its id:

```rust
let thread = ctx.api().create_thread_from_message(channel, sent.id, .{ name: "Questions" })?
let _ = ctx.api().create_message(thread.id, "Ask here.")?
```

`create_thread(channel, .{ name: "Questions" })` starts one without a message, and `create_forum_post` a post in a forum.

## Members and roles

```rust
ctx.api().add_member_role(guild, user.id, role)?
ctx.api().remove_member_role(guild, user.id, role)?
let in_an_hour = std.time.Timestamp { ns: std.sys.Clock.wall().ns + 3_600_000_000_000 }
let _ = ctx.api().edit_member(guild, user.id, .{ communication_disabled_until: .Set(in_an_hour) }, "Spam")?
ctx.api().kick_member(guild, user.id, "The reason, for the audit log")?
ctx.api().ban_member(guild, user.id, "The reason")?
```

`communication_disabled_until` is a timeout, here for an hour. The last argument of most requests is the audit log reason.

## Changing something

```rust
let _ = ctx.api().edit_channel(ticket.id, .{ name: .Some("closed") })?
let _ = ctx.api().edit_channel(ticket.id, .{ topic: .Set("Done") })?
let _ = ctx.api().edit_channel(ticket.id, .{ topic: .Clear })?
```

What you leave out stays as it is. What can be empty, such as a topic, takes `.Set(value)` or `.Clear`. What is always there, such as a name, takes `.Some(value)`.

A program can also post into a channel without being a bot: see [Webhooks](parts.html#webhooks).

Next: [Buttons and menus](components.html)
