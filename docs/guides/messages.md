---
title: 3. Replies
seo_title: Replies, embeds and files in Blood
description: "Answer Discord commands in Blood with text, embeds, private messages and files, and take your time when something is slow."
nav_order: 4
redirect_from: /messages.html
---

# Replies

At the end of this page, your bot sends embeds, ephemeral replies and deferred replies.

`ctx.reply` takes a text, an embed, or `discord.MessageOptions`, which has everything a message can have.

## Embeds

An *embed* is the box with a colored stripe that many bots use.

```rust
/// Shows someone's profile
@derive(discord.SlashCommand)
struct Profile {
    /// Whose
    who: discord.User,
}

fn Profile.run(c: Profile, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply(discord.Embed.new()
        .with_title(c.who.display_name())
        .with_description("On Discord since ${discord.time_mention(c.who.id.created_at(), .LongDate)}")
        .with_thumbnail(c.who.avatar_url())
        .with_color(0x5865F2))?
}
```

Each part is optional. There are also `with_field(name, value)` for a small heading with text, `with_image`, `with_author`, `with_footer`, `with_url` and `with_timestamp`. The description has room for 4,096 characters, and all texts of the embeds in a message for 6,000.

## Ephemeral replies

```rust
/// Tells you a secret
@derive(discord.SlashCommand, Copy)
struct Secret {}

fn Secret.run(_: Secret, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("Only you can read this.", ephemeral: true)?
}
```

Only the user who ran the command sees an *ephemeral* reply. In `discord.MessageOptions`, write `ephemeral: true` next to the content.

## When it takes longer

**The first response is due within three seconds.** After that the interaction fails, and Discord shows "The application did not respond". If the handler can take longer, defer first:

```rust
/// Writes a long report
@derive(discord.SlashCommand, Copy)
struct Report {}

fn Report.run(_: Report, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.defer_reply()?
    ctx.reply(write_report())?
}

/// This may take longer than three seconds.
fn write_report() -> str { "The report is ready." }
```

Discord shows "thinking…", and you have 15 minutes for `ctx.reply`. For an ephemeral reply, defer with `ctx.defer_reply(ephemeral: true)?`. The visibility can't be changed afterwards.

## When a command fails

If a handler fails, the bot logs the error and keeps running, but the user only sees "The application did not respond". To tell them, put [one function around `on_event`](errors.html#a-global-error-handler). It covers every command, so add it early.

## After the first answer

This works for 15 minutes:

| | |
|---|---|
| `ctx.reply("More")?` | Adds another message |
| `ctx.edit_reply("New text")?` | Changes the answer |
| `ctx.delete_reply()?` | Deletes it |

## Files

```rust
ctx.reply(discord.MessageOptions {
    content: "Here you are."
    files: [discord.File.new("hello.txt", std.bytes.of_str("Hello!"))]
})?
```

To show an uploaded picture in an embed, use its name: `.with_image("attachment://cat.png")`.

## Mentions, times and formatting

| | |
|---|---|
| `user.mention()`, `role.mention()`, `channel.mention()` | A mention. With only an id: `discord.user_mention(id)`, `role_mention`, `channel_mention` |
| `discord.time_mention(time, .Relative)` | A time in the reader's language and time zone, such as "in 2 hours". Also `.ShortTime`, `.LongDate` and [others](../docs/discord-types.html#timestyle) |
| `discord.escape_markdown(text)` | Shows text from others as it is, without Discord's formatting |

Texts can use Discord's Markdown, such as `**bold**` or `[a link](https://example.com)`.

By default, a message pings the users it mentions, but not roles or `@everyone`, so that user input can't trigger mass pings. To allow them for one message, set `allowed_mentions` to `.Some(discord.AllowedMentions.all())`. With `.Some(discord.AllowedMentions.none())`, it pings no one.

## Layouts

Instead of text and embeds, a message can be built from blocks. Discord calls this *Components V2*.

```rust
fn release_notes() -> discord.MessageOptions {
    discord.MessageOptions {
        components: [.Container {
            accent_color: .Some(0x5865F2),
            components: [
                .TextDisplay("## Version 2"),
                .Section {
                    texts: ["Faster, and with **pictures**."],
                    accessory: .Button(discord.Button.link("https://example.com", "Read more")),
                },
                .Separator {},
                .MediaGallery([discord.MediaItem { url: "https://example.com/new.png", description: .Some("The new look") }]),
            ],
        }],
    }
}
```

Leave `content` and `embeds` empty: Discord doesn't take them together with blocks.

[Everything a message can have](../docs/discord-types.html#messageoptions)

Next: [Channels, roles and messages](actions.html)
