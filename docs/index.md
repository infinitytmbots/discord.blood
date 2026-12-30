---
layout: landing
title: discord.blood
seo_title: "discord.blood: a Discord bot library for the Blood language"
description: "discord.blood is a library for Discord bots in the Blood programming language. The compiler finds mistakes before Discord does, and tests need no token."
nav_exclude: true
nav_order: 0
---

{% include hero.html %}

<section class="split" markdown="1">
<div markdown="1">
## A whole bot

It has one command, `/since`, which shows when an account was created.

- The struct is the command, and its fields are the options.
- The `///` comments are the descriptions that people see in Discord.
- `Since.run` answers. `ctx` knows who asked, and where.

[What each line means](guides/setup.html#what-the-code-means)
</div>
<div markdown="1">
```rust
namespace mybot

/// Shows since when someone has been on Discord
@derive(discord.SlashCommand)
struct Since {
    /// Whose account
    who: discord.User,
}

fn Since.run(c: Since, ctx: discord.Context) needs { discord.Io } fails { discord.Error } {
    ctx.reply("${c.who.display_name()} joined Discord on ${discord.time_mention(c.who.id.created_at(), .LongDate)}")?
}

pub fn main() -> u8 {
    provide { discord.Live, tls.awslc.Sys, tls.awslc.Live } {
        discord.cli.run(discord.Options { register: .Global }) { ctx, c: Since => try c.run(ctx) }
    }
}
```
</div>
</section>

{% assign claim = site.data.benchmarks.claim %}
<section>
<div class="bench-top">
<h2>Small and fast</h2>
<div>
{% if claim.holds %}<p>With 90,000 servers in memory, the next library needs <mark>{{ claim.factor }}×</mark> as much.</p>{% endif %}
<p><a href="{{ '/guides/benchmarks.html' | relative_url }}">All results, and how we measure</a></p>
</div>
</div>
{% include benchmarks.html %}
</section>

<section class="split" markdown="1">
<div markdown="1">
## Mistakes show up before Discord sees them

Discord refuses a command with a missing description, a name in capitals or a text that is too long. Here, the bot doesn't compile, and the message says what to change.
</div>
<div markdown="1">
```text
$ blood check
rejected derive_attr: Since.who: Discord shows a description here:
write a `///` comment above it
```
</div>
</section>

<section class="split" markdown="1">
<div markdown="1">
## Try it without a token

`try` runs a command against a fake Discord on your computer. The same fake is there for tests, with buttons, forms and errors from Discord.

[Tests](guides/testing.html)
</div>
<div markdown="1">
```text
$ blood run -- try /since who:500
user500 joined Discord on <t:1420070400:D>
```
</div>
</section>

<section class="next" markdown="1">
## Where to go

- [**Guide**](guides/)<br>From an empty folder to a bot on a server. You don't need to know Blood.
- [**Docs**](docs/)<br>Every function and type, for each version.
- [**Coming from another library**](guides/coming-from.html)<br>discord.js, discord.py and poise, side by side.
- [**A moderation bot**](guides/examples.html)<br>A complete one, to read and to copy from.
</section>

<section class="questions" markdown="1">
## Questions

<div markdown="1">
### What is discord.blood?

A library for writing Discord bots in [Blood](https://blood-lang.org/), a programming language. It has slash commands, buttons, forms, events, voice, sharding and Discord's HTTP API.
</div>
<div markdown="1">
### Do I need to know Blood?

No, but it helps if you have programmed before. [The guide](guides/) starts with an empty folder and explains Blood as it comes up.
</div>
<div markdown="1">
### How does it compare to discord.js?

discord.js is mature, and far more bots use it. discord.blood checks your commands when you build the bot, and has a fake Discord for tests. [See both side by side](guides/coming-from.html).
</div>
<div markdown="1">
### Is it ready for production?

Not yet. Each release is tried on the real Discord, but nobody has audited Blood's TLS and cryptography. [What has been tested](guides/security-and-limits.html).
</div>
<div markdown="1">
### Who makes it?

Joshua Varghese, who also made [Discortics](https://discortics.com/), a Discord bot in more than 90,000 servers. discord.blood operates solely on a non-profit basis.
</div>
<div markdown="1">
### May I use it in a commercial bot?

Yes. It has the [MIT license](https://github.com/infinitytmbots/discord.blood/blob/main/LICENSE), which allows that. Only keep the license text with copies of the code.
</div>
<div markdown="1">
### Which discord.blood is this?

Several projects have that name. This one is [infinitytmbots/discord.blood](https://github.com/infinitytmbots/discord.blood) on GitHub, and these are its docs.
</div>
</section>
