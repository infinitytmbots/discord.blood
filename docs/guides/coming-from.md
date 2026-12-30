---
title: Coming from another library
seo_title: From discord.js, discord.py or poise to Blood
description: "How tasks from discord.js, discord.py and poise look in discord.blood."
nav_order: 15
redirect_from: /coming-from.html
---

# Coming from another library

A command is a struct with its options, and a function that answers. One enum lists what the bot handles. Most names are close to what you know.

## discord.js

| discord.js | Here |
|---|---|
| `new SlashCommandBuilder().setName(..).setDescription(..)` | a struct with `@derive(discord.SlashCommand)` and a `///` comment |
| `.addUserOption(o => o.setName("who").setRequired(true))` | `who: discord.User` |
| `.addIntegerOption(o => o.setName("count"))` | `count: Option<i64>`, or `count: i64 = 1` |
| `async execute(interaction)` | `fn Ban.run(c: Ban, ctx: discord.Context)` |
| `client.commands`, a file for each command | `enum Bot`, and [files](modules.html) as you like |
| `client.on(Events.MessageCreate, ..)` | `MessageCreate(discord.Message)` in `Bot`, and its line in `match` |
| `interaction.options.getUser("who")` | `c.who` |
| `interaction.reply("Hi")` | `ctx.reply("Hi")?` |
| `interaction.reply({ content: "Hi", flags: MessageFlags.Ephemeral })` | `ctx.reply("Hi", ephemeral: true)?` |
| `interaction.deferReply()`, `editReply(..)` | `ctx.defer_reply()?`, `ctx.reply(..)?` |
| `interaction.update(..)` | `ctx.update(..)?` |
| `new ModalBuilder()`, `fields.getTextInputValue(..)` | [`discord.Modal.new(..)`, `form.get_text(..)`](forms.html) |
| `customId: "unban:" + id`, `customId.split(":")` | `Click.Unban { who }` |
| `rest.put(Routes.applicationCommands(..))` | `register: .Global` in the options, or [`client.register(..)`](registering.html) in a script of its own |
| `.setDefaultMemberPermissions(..)` | `permission: .BanMembers` over the command |
| `channel.send("Hi")` | `ctx.api().create_message(channel.id, "Hi")?` |
| `guild.members.ban(user)` | `ctx.api().ban_member(guild, user.id)?` |
| `guild.channels.create({ name: "x" })` | `ctx.api().create_channel(guild, .{ name: "x" })?` |
| `channel.edit({ topic: "y" })`, `{ topic: null }` | `ctx.api().edit_channel(id, .{ topic: .Set("y") })?`, `.Clear` |
| `new Client({ intents: [..] })` | nothing: the library asks for what `Bot` needs. Or `intents: .Only([..])` in the options |
| `client.channels.cache.get(id)` | `ctx.client.channel(id)?`, which asks Discord unless you turn on [the cache](scaling.html#the-cache) |
| `guild.channels.cache` | `ctx.client.channels(guild)?`, without threads |
| `voiceChannel.members` | `ctx.client.voice_states(guild)`, with everybody in voice in the server: see [the cache](scaling.html#who-is-in-voice) |
| `guild.members.fetch()` | `ctx.client.fetch_members(guild)?`, which needs the `GuildMembers` [intent](events.html#intents) |
| `client.on(Events.MessageUpdate, (old, now) => ..)` | `MessageUpdate(discord.Message)`, and [`ctx.before()`](events.html#the-state-before-a-change) for the old one |
| `awaitMessages(..)`, `awaitMessageComponent(..)` | [`ctx.client.wait_for(..)`](events.html#wait-for-an-answer) |
| a `cooldowns` collection, a confirm button, pages | [`discord.kit`](kit.html) |
| `new EmbedBuilder().setTitle(..)` | `discord.Embed.new().with_title(..)` |
| `joinVoiceChannel(..)`, `createAudioPlayer()`, `player.play(resource)` | `discord.voice.join(ctx.client, guild, channel)?`, `discord.voice.play(guild, audio)?`: see [Voice](voice.html) |
| `player.on(AudioPlayerStatus.Idle, ..)` | `discord.voice.wait(guild)` |
| `@discordjs/brokers`: `broker.publish(..)`, `broker.on(..)`, `ack()` | `discord.brokers.publish("topic", x)?`, `subscribe(client, "topic") { x: T => .. }?`: see [Messages between processes](brokers.html) |
| `broker.call(..)`, `client.shard.fetchClientValues(..)` | `discord.brokers.ask("topic", x)?`, and `ask_all` for every process |
| `@discordjs/rpc`: `client.user.setActivity(..)` | `app.set_activity(discord.rpc.Activity { .. })?`: see [Rich Presence](rpc.html) |
| `time(date, TimestampStyles.RelativeTime)` | `discord.time_mention(time, .Relative)` |

## discord.py

| discord.py | Here |
|---|---|
| `@tree.command()` on a function | a struct with a `run` function, and a line in `match` |
| `interaction.response.send_message("Hi")` | `ctx.reply("Hi")?` |
| `interaction.response.defer()`, `followup.send(..)` | `ctx.defer_reply()?`, `ctx.reply(..)?` |
| `@app_commands.describe(who="..")` | a `///` comment above `who` |
| `app_commands.Choice`, `Literal` | an enum with `@derive(discord.Choices)` |
| `app_commands.Range[int, 1, 10]` | `@discord.SlashCommand(min: 1, max: 10)` |
| `@app_commands.default_permissions(..)` | `permission: .BanMembers` over the command |
| `@app_commands.checks.has_permissions(..)` | [`discord.kit.check_permission(ctx, .BanMembers)?`](errors.html#what-discord-doesnt-check) in your function |
| `discord.ui.View`, `DynamicItem` | [an enum of buttons](components.html#buttons-that-remember-something) from `discord.kit` |
| `discord.ui.Modal` | [an enum of forms](forms.html#forms-from-an-enum) from `discord.kit` |
| `await tree.sync()` | `register: .Global` in the options |
| `await bot.wait_for("message", ..)` | [`ctx.client.wait_for(..)`](events.html#wait-for-an-answer) |
| `@app_commands.checks.cooldown(1, 5)` | [`discord.kit.cooldown(ctx, "name", seconds: 5)?`](kit.html#cooldowns) |
| `@tree.error` | [a function around yours](kit.html#say-why) |
| a cog | [a file of its own](modules.html) |
| `channel.connect()`, `voice_client.play(..)` | [`discord.voice`](voice.html) |

## poise

| poise | Here |
|---|---|
| `#[poise::command(slash_command)]` on a function | a struct with a `run` function, and a line in `match` |
| `ctx.say("Hi").await?` | `ctx.reply("Hi")?` |
| `#[description = ".."]` | a `///` comment |
| `Option<serenity::User>` | `Option<discord.User>` |
| `#[derive(poise::ChoiceParameter)]` | `@derive(discord.Choices)` |
| `default_member_permissions = ".."` | `permission: .BanMembers` over the command |
| `required_permissions = ".."` | [`discord.kit.check_permission(ctx, .BanMembers)?`](errors.html#what-discord-doesnt-check) in your function |
| `Data` | [a service](database.html) |
| `event_handler` | `MessageCreate(discord.Message)` and the like in [the enum](events.html) |
| `on_error` | [a function around yours](errors.html#a-global-error-handler) |
| `user_cooldown = 5` | [`discord.kit.cooldown(ctx, "name", seconds: 5)?`](kit.html#cooldowns) |
| `poise::builtins::paginate`, `help` | [`discord.kit.Page` and `discord.kit.help`](kit.html#pages-and-help) |
| `register_globally` | `register: .Global` in the options |
| songbird: `manager.join(..)`, `handler.play_input(..)` | [`discord.voice`](voice.html) |
