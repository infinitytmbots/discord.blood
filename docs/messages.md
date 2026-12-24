---
title: 3. Replies
description: "Answer Discord commands in Blood with text, embeds, private messages and files, and take your time when something is slow."
nav_order: 4
---

# Replies

At the end of this page, your bot answers with an embed, privately, and after taking its time.

```rust
@derive(discord.Commands)
enum Slash {
    /// Shows someone's profile
    Profile {
        /// Whose
        who: discord.User,
    },
    /// Tells you a secret
    Secret,
    /// Writes a long report
    Report,
}

fn on_command(ctx: discord.Context, command: Slash) needs { discord.Io } fails { discord.Error } {
    match command {
        .Profile { who } => ctx.reply(profile(who))?,
        .Secret => ctx.reply(discord.MessageOptions { content: "Only you can read this.", ephemeral: true })?,
        .Report => {
            ctx.defer_reply()?
            ctx.reply(write_report())?
        },
    }
}

fn profile(who: discord.User) -> discord.Embed {
    discord.Embed.new()
        .with_title(who.display_name())
        .with_description("On Discord since ${discord.time_mention(who.id.created_at(), .LongDate)}")
        .with_thumbnail(who.avatar_url())
        .with_color(0x5865F2)
}

/// This may take longer than three seconds.
fn write_report() -> str { "The report is ready." }
```

- `ctx.reply` takes text, an embed, or `discord.MessageOptions`, which has everything a message can have.
- An *embed* is the box with a colored stripe. `.with_field("Name", "value")` adds a line to it.
- `ephemeral: true` means that only the person who used the command sees the answer.
- **Discord waits three seconds for an answer.** If the work takes longer, call `ctx.defer_reply()?` first. Discord shows "thinking…", and you have 15 minutes. Use `ctx.defer_reply(true)?` if only the person should see the answer.

## More than one message

The first `ctx.reply` answers the command. Every further one adds a message.

| | |
|---|---|
| `ctx.edit_reply("New text")?` | Changes the answer |
| `ctx.delete_reply()?` | Deletes it |

## Files

```rust
ctx.reply(discord.MessageOptions {
    content: "Here you are."
    files: [discord.File.new("hello.txt", std.bytes.of_str("Hello!"))]
})?
```

## Messages elsewhere

`ctx.client` does everything that isn't an answer:

```rust
fn announce(client: discord.Client, channel: discord.ChannelId) needs { discord.Io } fails { discord.Error } {
    let sent = client.send(channel, "Hello!")?
    client.react(sent, "👍")?
    let _ = client.send(channel, discord.Embed.new().with_title("News").with_description("Version 2 is out."))?
    let _ = client.edit(sent, "Hello, everyone!")?
    let _ = client.reply(sent, discord.MessageOptions {
        content: "The full list is attached.",
        files: [discord.File.new("changes.txt", std.bytes.of_str("..."))],
    })?
}
```

```rust
fn tell(client: discord.Client, user: discord.UserId, text: str) needs { discord.Io } fails { discord.Error } {
    let direct = client.rest().create_dm(user)?
    let _ = client.send(direct.id, text)?
}
```

## Mentions

`user.mention()`, `role.mention()` and `channel.mention()` give the text for a mention.

A message pings the users it names. It never pings roles or `@everyone`, because the text may come from someone else. To change that, set `allowed_mentions` to `.Some(discord.AllowedMentions.all())`, or to `.none()` to ping nobody.

## Layouts

A message can also be built from texts, pictures and frames. Discord calls this Components V2. `content` and `embeds` stay empty then.

```rust
fn release_notes() -> discord.MessageOptions {
    discord.MessageOptions {
        components: [.Container {
            accent_color: .Some(0x5865F2),
            components: [
                .TextDisplay("## Version 2"),
                .Section { texts: ["Faster, and with **pictures**."], accessory: .Button(discord.Button.link("https://example.com", "Read more")) },
                .Separator {},
                .MediaGallery([discord.MediaItem { url: "https://example.com/new.png", description: .Some("The new look") }]),
            ],
        }],
    }
}
```

## Webhooks

A *webhook* is an address that posts into one channel, without a bot. The address is as secret as a token.

```rust
fn notify(url: str, text: str) needs { discord.rest.Io } fails { discord.Error } {
    let (id, token) = discord.parse_webhook_url(url)?
    let api = discord.rest.Client.without_token()?
    defer api.close()
    let _ = api.execute_webhook(id, token, text, discord.WebhookOptions { username: "Build" })?
}
```

`provide { discord.rest.Live }` in `main` is enough for this.

[Everything a message can have](reference/discord-types.html#messageoptions) · [everything the client can do](reference/discord-rest.html)

Next: [Buttons and menus](components.html)
