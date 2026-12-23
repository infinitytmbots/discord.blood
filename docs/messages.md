---
title: Messages
description: "Send, reply to, edit and delete Discord messages in Blood, with embeds, layouts, files, webhooks and safe mentions."
nav_order: 2
---

# Messages

## Intents

Discord only sends what a bot asks for. List the groups of events you need:

```rust
fn options() -> discord.ClientOptions {
    discord.ClientOptions { intents: [.Guilds, .GuildMessages, .DirectMessages, .MessageContent] }
}
```

- `GuildMessages` and `DirectMessages` bring messages. Without `MessageContent` their `content` is empty, except in direct messages and where the bot is mentioned.
- `Guilds` brings servers, channels and roles, and lets the client cache them.
- `MessageContent`, `GuildMembers` and `GuildPresences` are **privileged**. Turn them on in the Developer Portal, or Discord closes the connection with code 4014.

## Send

Wherever a message is expected, you can pass text, an `Embed` or `MessageOptions`.

```rust
fn announce(client: discord.Client, channel: discord.model.ChannelId) needs { discord.Io } fails { discord.model.Error } {
    let sent = client.send(channel, "Hello!")?
    client.react(sent, "👍")?
    let _ = client.send(channel, discord.model.Embed.new().with_title("News").with_description("Version 2 is out."))?
    let _ = client.edit(sent, "Hello, everyone!")?
    let _ = client.reply(sent, discord.model.MessageOptions {
        content: "The full list is attached.",
        files: [discord.model.File.new("changes.txt", std.bytes.of_str("..."))],
    })?
}
```

To write to a user, open the direct channel first:

```rust
fn tell(client: discord.Client, user: discord.model.UserId, text: str) needs { discord.Io } fails { discord.model.Error } {
    let direct = client.rest().create_dm(user)?
    let _ = client.send(direct.id, text)?
}
```

## Layouts

Instead of text and embeds, a message can be a layout of texts, pictures, sections and frames, which Discord calls Components V2. The library sets the flag for it:

```rust
fn release_notes() -> discord.model.MessageOptions {
    discord.model.MessageOptions {
        components: [.Container {
            accent_color: .Some(0x5865F2),
            components: [
                .TextDisplay("## Version 2"),
                .Section { texts: ["Faster, and with **pictures**."], accessory: .Button(discord.model.Button.link("https://example.com", "Read more")) },
                .Separator {},
                .MediaGallery([discord.model.MediaItem { url: "https://example.com/new.png", description: .Some("The new look") }]),
            ],
        }],
    }
}
```

`content` and `embeds` must stay empty then.

## Webhooks

A webhook posts to one channel without a bot. Its address is as secret as a token.

```rust
fn notify(url: str, text: str) needs { discord.rest.Io } fails { discord.model.Error } {
    let (id, token) = discord.model.parse_webhook_url(url)?
    let api = discord.rest.Client.without_token()?
    defer api.close()
    let _ = api.execute_webhook(id, token, text, discord.model.WebhookOptions { username: "Build" })?
}
```

`provide { discord.rest.Live }` is enough for this. A webhook that is gone is remembered, because Discord blocks those who keep calling it.

## Mentions

`user.mention()`, `role.mention()` and `channel.mention()` give the text for a mention.

A message pings the users it names, and nobody else. `@everyone` and roles stay quiet, because the text may come from someone else. To change that, set `allowed_mentions` to `.all()`, `.none()`, or your own list.

## Read

Discord can turn a link into a [component embed](https://docs.discord.com/developers/link-previews/component-embeds). For an embed with `kind` set to `.Some("components")`, read `embed.components`. A received `Component.File` can include `name` and `size` in bytes. Missing size and zero bytes are distinct. The [file component](https://docs.discord.com/developers/components/reference#file) still takes just `url` and an optional `spoiler` when sending.

Discord can add [content scanning flags](https://docs.discord.com/developers/resources/message#embed-object-embed-flags) after a message arrives. Check `MessageUpdate` as well as `MessageCreate` before reposting user media. Read `embed.flags`, `attachment.flags` and `metadata.content_scan_metadata` on files, thumbnails and gallery items. A missing scan gives no assurance of safety.

The cache retains received previews and metadata. Sends and edits include only rich embeds and omit response-only media fields. To send a file again, supply its bytes and use an `attachment://` URL.

```rust
fn last_words(client: discord.Client, channel: discord.model.ChannelId) -> Vec<str> needs { discord.Io } fails { discord.model.Error } {
    let recent = client.rest().get_messages(channel, discord.rest.MessageQuery { limit: 10 })?
    [m.content.clone() for m in recent]
}
```

`client.message(channel, id)` gets a single one. With `.Messages` in the options' `cache`, it even finds messages that were deleted in the last hour:

```rust
fn with_messages() -> discord.ClientOptions {
    discord.ClientOptions { intents: [.Guilds, .GuildMessages, .MessageContent], cache: [.Guilds, .Channels, .Messages] }
}

fn log_deleted(client: discord.Client, log: discord.model.ChannelId, gone: discord.model.MessageDelete) needs { discord.Io } fails { discord.model.Error } {
    let message = client.message(gone.channel_id, gone.id)?
    let _ = client.send(log, "${message.author.username} deleted: ${discord.model.escape_markdown(message.content)}")?
}
```

`client.rest()` has the other calls of Discord's HTTP API: pins, search, threads, forum posts, polls, members, roles, bans, invites, scheduled events and more. Those that change a server take a `reason` for its audit log. See the [reference](reference/discord-rest.html).
