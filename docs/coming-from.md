---
title: Coming from another library
description: "How discord.js, discord.py and poise tasks look with discord for Blood."
nav_order: 14
---

# Coming from another library

The names are close to what you know. The main difference: commands are one enum, and one `match` answers them.

## discord.js

| discord.js | Here |
|---|---|
| `new SlashCommandBuilder().setName(..).setDescription(..)` | a variant with a `///` comment |
| `.addUserOption(o => o.setName("who").setRequired(true))` | `who: discord.User` |
| `client.on(Events.InteractionCreate, ..)` | `on_command`, or `on_action` for clicks and forms, too |
| `interaction.options.getUser("who")` | the field `who` |
| `interaction.reply("Hi")` | `ctx.reply("Hi")?` |
| `flags: MessageFlags.Ephemeral` | `ephemeral: true` |
| `interaction.deferReply()`, `editReply(..)` | `ctx.defer_reply()?`, `ctx.reply(..)?` |
| `interaction.update(..)` | `ctx.update(..)?` |
| `new ModalBuilder()`, `fields.getTextInputValue(..)` | [an enum of forms](forms.html) |
| `customId: "give:" + id`, `customId.split(":")` | `Click.Give { who }` |
| `rest.put(Routes.applicationCommands(..))` | happens when the bot starts |
| `new Client({ intents: [..] })` | happens by itself, or `discord.Options { intents: .Only([..]) }` |
| `client.channels.cache.get(id)` | `ctx.client.channel(id)?` |

## discord.py

| discord.py | Here |
|---|---|
| `@tree.command()` on a function | a variant of `Slash`, and a line in `match` |
| `interaction.response.send_message("Hi")` | `ctx.reply("Hi")?` |
| `interaction.response.defer()`, `followup.send(..)` | `ctx.defer_reply()?`, `ctx.reply(..)?` |
| `@app_commands.describe(who="..")` | a `///` comment above `who` |
| `app_commands.Choice`, `Literal` | an enum with `@derive(discord.Choices)` |
| `app_commands.Range[int, 1, 10]` | `@discord.Commands(min: 1, max: 10)` |
| `@app_commands.checks.has_permissions(..)` | `permission: .BanMembers` |
| `@app_commands.checks.cooldown(1, 10)` | `cooldown: 10` |
| `discord.ui.View`, `DynamicItem` | [an enum of buttons](components.html) |
| `discord.ui.Modal` | [an enum of forms](forms.html) |
| `await tree.sync()` | happens when the bot starts |
| a cog | [an enum in a file of its own](modules.html) |

## poise

| poise | Here |
|---|---|
| `#[poise::command(slash_command)]` on a function | a variant of `Slash`, and a line in `match` |
| `ctx.say("Hi").await?` | `ctx.reply("Hi")?` |
| `#[description = ".."]` | a `///` comment |
| `Option<serenity::User>` | `Option<discord.User>` |
| `#[derive(poise::ChoiceParameter)]` | `@derive(discord.Choices)` |
| `required_permissions = ".."` | `permission: .BanMembers` |
| `user_cooldown = 10` | `cooldown: 10` |
| `Data` | [a service](database.html) |
| `event_handler` | `MessageCreate(discord.Message)` and the like in [the enum](events.html) |
| `on_error` | [a function around yours](errors.html#one-place-for-all-errors) |
| `register_globally` | happens when the bot starts |
