#!/usr/bin/env python3
"""Checks what the compiler says about commands, buttons and forms that Discord would refuse.

Each case is a few lines of Blood and the message that must come out. They are all checked at once,
in a copy of the workspace, because Blood has no way to test a compile error.
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def command(fields="", attrs="", name="Ban", doc="/// d\n"):
    """A command with these fields."""
    more = f"@discord.SlashCommand({attrs})\n" if attrs else ""
    return f"{doc}@derive(discord.SlashCommand)\n{more}struct {name} {{\n{fields}\n}}"


def option(code, attrs=""):
    """A command with one option."""
    more = f"    @discord.SlashCommand({attrs})\n" if attrs else ""
    return command(f"    /// d\n{more}    {code}")


def group(variants, *inner, name="Note", attrs=""):
    """A command with subcommands."""
    more = f"@discord.SlashCommand({attrs})\n" if attrs else ""
    return "\n".join([f"/// d\n@derive(discord.SlashCommand)\n{more}enum {name} {{ {variants} }}", *inner])


COMMANDS = {
    "Ban: Discord shows a description here": command(doc=""),
    "Ban.who: Discord shows a description here": command("    who: str"),
    "Ban: Discord allows 100 characters here, and the first paragraph of the comment has 101": command(doc="/// " + "ü" * 101 + "\n"),
    "Ban: Discord doesn't allow the name `Pong`": command(attrs='name: "Pong"'),
    "Ban: Discord doesn't allow the name `ban👍`": command(attrs='name: "ban👍"'),
    "Ban: Discord doesn't allow the name `größe!`": command(attrs='name: "größe!"'),
    "Ban.b: Discord wants the options that people must fill in before those with a default or `Option`": command("    /// d\n    a: Option<str>,\n    /// d\n    b: str"),
    "Ban.d: Discord wants the options that people must fill in before those with a default or `Option`": command("    /// d\n    c: u64 = 1,\n    /// d\n    d: str"),
    "Ban.a: `Option` is enough: an option that is left out is `.None`": option("a: Option<str> = .None"),
    "Ban.b: two options are called `a`": command('    /// d\n    a: str,\n    /// d\n    @discord.SlashCommand(name: "a")\n    b: str'),
    "Ban: Discord allows 25 options": command(",\n".join(f"    /// d\n    o{n}: str" for n in range(26))),
    "Ban.a: write `i64`, `u64` or `f64`": option("a: i32"),
    "Ban.a: a value from Discord can't have this type": option("a: (str, str)"),
    "Ban.a: one `Option` is enough": option("a: Option<Option<str>>"),
    "Ban.a: an option can't be a message": option("a: discord.Message"),
    "Ban.a: Discord has no option for this id": option("a: discord.MessageId"),
    "Ban.a: `min` doesn't go on an option of this type": option("a: str", "min: 1"),
    "Ban.a: `autocomplete` doesn't go on an option of this type": option("a: discord.User", "autocomplete"),
    "Ban.b: `autocomplete` doesn't go on an option of this type": option("b: Color", "autocomplete") + "\n@derive(discord.Choices)\nenum Color { Red }",
    "Ban.b: `max_length` doesn't go on an option of this type": option("b: Color", "max_length: 5") + "\n@derive(discord.Choices)\nenum Color { Red }",
    "Ban.a: `channels` doesn't go on an option of this type": option("a: discord.UserId", 'channels: "GuildText"'),
    "Ban.a: no number fits between `min` and `max`": option("a: i64", "min: 5, max: 4"),
    "Ban.a: the default isn't between `min` and `max`": option("a: u64 = 6", "min: 10"),
    "Ban.b: the default isn't between `min` and `max`": option("b: i64 = 11", "max: 10"),
    "Ban.c: the default isn't between `min` and `max`": option("c: i64 = -1", "min: 0"),
    "Ban.d: the default isn't between `min` and `max`": option("d: f64 = 10.5", "max: 10"),
    "Ban.e: the default has more or fewer characters than `min_length` and `max_length` allow": option('e: str = "üü"', "max_length: 1"),
    "Ban.f: the default has more or fewer characters than `min_length` and `max_length` allow": option('f: str = ""', "min_length: 2"),
    "Ban.a: no text fits between `min_length` and `max_length`": option("a: str", "min_length: 5, max_length: 4"),
    "Ban.a: `max_length` goes from 0 to 6000": option("a: str", "max_length: 6001"),
    "Ban.a: there is no channel type `Text`": option("a: discord.Channel", 'channels: "Text"'),
    "Ban.a: `pdf` isn't a file type": option("a: discord.Attachment", 'file_types: "pdf"'),
    "Ban: `min` doesn't go on a command": command(attrs="min: 1"),
    "Ban: there is no permission `Kick`": command(attrs='permissions: "BanMembers | Kick"'),
    "Ban: `dm_only` and what only exists in servers exclude each other": command(attrs="dm_only, permission: .BanMembers"),
    "Ban: a menu command has one field, for what it was used on": command(attrs="menu: .User"),
    "Ban: a command in the menu of messages gets a `discord.Message`": command("    a: discord.User", "menu: .Message"),
    "Ban: a command in the menu of users gets a `discord.User` or `discord.Member`": command("    a: str", "menu: .User"),
    "Note.Show: `nsfw` is for a whole command: put it over `Note`": group("Show(Ban)", command(attrs="nsfw")),
    "Note.Show: Discord checks `permission` only for a whole command: put it over `Note`": group("Show(Ban)", command(attrs="permission: .BanMembers")),
    "Note.Show: `guild_only` is for a whole command: put it over `Note`": group("Show(Ban)", command(attrs="guild_only")),
    "Note.Show: `dm_only` is for a whole command: put it over `Note`": group("Show(Ban)", command(attrs="dm_only")),
    "Note.B: Discord checks `permissions` only for a whole command: put it over `Note`": group("B(B)", group("D(Ban)", name="B", attrs='permissions: "BanMembers"'), command()),
    "Note.Show: a subcommand is called like its variant": group("Show(Ban)", command(attrs='name: "x"')),
    "Note.Show: a subcommand has a struct of its own": group("Show"),
    "Note.Two: two subcommands are called `one`": group('One(Ban), @discord.SlashCommand(name: "one") Two(Ban)', command()),
    "Note.Show: `permission` doesn't go on a subcommand here: put it over the struct": group("@discord.SlashCommand(permission: .BanMembers) Show(Ban)", command()),
    "Note: Discord allows 25 subcommands": group(", ".join(f"S{n}(Ban)" for n in range(26)), command()),
    "Note: a command in a menu has no subcommands": group("Show(Ban)", command(), attrs="menu: .User"),
    "Note.B.C: Discord has commands, groups and subcommands, and nothing deeper": group("B(B)", group("C(C)", name="B"), group("D(Ban)", name="C"), command()),
    "`@derive(discord.Choices)` goes on an enum of 1 to 25 variants": "@derive(discord.Choices)\nenum Color { Red { b: str } }",
    "Blue: two choices have the same name or value": '@derive(discord.Choices)\nenum Color { Red, @discord.Choices(value: "red") Blue }',
    "Blue: either all choices have a `number`, or none": "@derive(discord.Choices)\nenum Color { @discord.Choices(number: 1) Red, Blue }",
    "Green: two choices have the same name or value": "@derive(discord.Choices)\nenum Color { @discord.Choices(number: 1) Red, @discord.Choices(number: 1) Green }",
    "Everything: put the variant with `discord.Event` last": command() + "\n@derive(discord.Events)\nenum Bot { Everything(discord.Event), Ban(Ban) }",
    "MessageCreate: the event with this name holds a `discord.Message`": "@derive(discord.Events)\nenum Bot { MessageCreate(discord.User) }",
    "MessageCreated: there is no event with this name": "@derive(discord.Events)\nenum Bot { MessageCreated(discord.Message) }",
}

PING = command(name="Ping")
PONG = command(attrs='name: "ping"', name="Pong")

CLICK = "@derive(discord.kit.Components)\nenum Click { @discord.kit.Components(everyone) Go }"

# The compiler only gets to these if nothing else is wrong.
CLASHES = {
    "EACH_COMMAND_OF_Bot_HAS_ITS_OWN_NAME": f"{PING}\n{PONG}\n@derive(discord.Events)\nenum Bot {{ Ping(Ping), Pong(Pong) }}",
    "EACH_COMMAND_OF_All_HAS_ITS_OWN_NAME": f"{PING}\n{PONG}\n@derive(discord.Events)\nenum Some {{ Ping(Ping) }}\n@derive(discord.Events)\nenum All {{ Some(Some), Pong(Pong) }}",
}

ANYONE = "@discord.kit.Components(everyone)\n    "

# A click can't get past the check of who may click.
UNCHECKED = {
    "no impl of `discord.Events` for `bad.case0.Click`": f"{CLICK}\n@derive(discord.Events)\nenum Bot {{ Click(Click) }}",
}

COMPONENTS = {
    "Go: Discord lets everyone click who sees it, so say who may": "Go",
    "Go: `permission` and `everyone` exclude each other": "@discord.kit.Components(permission: .BanMembers, everyone)\n    Go",
    "`permission` has unknown variant `.BanMember`": "@discord.kit.Components(permission: .BanMember)\n    Go",
    "Go.who: an id has no room for this": ANYONE + "Go { who: discord.User }",
    "Go.e: an id has 100 characters, and with this field it can need 107": ANYONE + "Go { a: u64, b: u64, c: u64, d: u64, e: u64 }",
    "Go.b: one `Vec` is enough": ANYONE + "Go { a: Vec<str>, b: Vec<str> }",
    "Go: give the fields names": "Go(u64)",
    "Go: the name has 1 to 100 characters": '@discord.kit.Components(name: "a:b")\n    Go',
    "Stop: two variants are called `go`": ANYONE + 'Go, @discord.kit.Components(name: "go") Stop',
    "Go.a: `name` doesn't go on a field here": ANYONE + 'Go { @discord.kit.Components(name: "b") a: u64 }',
    "Go.at: one `Option` is enough": ANYONE + "Go { at: Option<Option<u64>> }",
}

FIELD = "/// t\n    Ask {{\n        /// l\n        {} }}"
MODALS = {
    "Ask: Discord shows a description here": "Ask {\n        /// l\n        a: str }",
    "Ask: Discord allows 45 characters here": "/// " + "t" * 46 + "\n    Ask {\n        /// l\n        a: str }",
    "Ask: Discord wants 1 to 5 inputs in a form": "/// t\n    Ask",
    "Ask.a: a form can't ask for this: mark it with `@discord.kit.Modals(state)`": FIELD.format("a: discord.UserId"),
    "Ask.a: a form opens before this is picked": FIELD.format("a: discord.User"),
    "Ask.a: a checkbox is a `bool`": FIELD.format("a: Option<bool>"),
    "Ask.a: a form can't ask for a list of these": FIELD.format("a: Vec<str>"),
    "Ask.a: `min` and `max` are for a `Vec`": FIELD.format("@discord.kit.Modals(max: 2)\n        a: Option<discord.User>"),
    "Ask.a: `paragraph` doesn't go on an input of this type": FIELD.format("@discord.kit.Modals(paragraph)\n        a: bool"),
    "Ask.a: no text fits between `min_length` and `max_length`": FIELD.format("@discord.kit.Modals(min_length: 5, max_length: 4)\n        a: str"),
    "Ask.a: `min` is more than `max`": FIELD.format("@discord.kit.Modals(min: 3, max: 2)\n        a: Vec<discord.User>"),
    "Ask.a: `max` is at least 1": FIELD.format("@discord.kit.Modals(max: 0)\n        a: Vec<discord.User>"),
    "Ask.a: there is no channel type `Text`": FIELD.format('@discord.kit.Modals(channels: "Text")\n        a: Vec<discord.Channel>'),
    "Ask.a: `pdf` isn't a file type": FIELD.format('@discord.kit.Modals(file_types: "pdf")\n        a: Vec<discord.Attachment>'),
    "Ask.a: `max_length` goes from 0 to 4000": FIELD.format("@discord.kit.Modals(max_length: 4001)\n        a: str"),
}


def enum(trait, code):
    return f"@derive(discord.kit.{trait})\nenum Bad {{\n    {code},\n}}"


def main():
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder) / "repo"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".git", ".blood", ".env", ".claude", "docs"))
        bad = work / "examples" / "bad"
        bad.mkdir()
        deps = "caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]"
        (bad / "package.blood").write_text(f'Package {{ name: "bad", deps: [Dep {{ name: "discord", source: .Path {{ path: "../../discord" }}, {deps} }}, Dep {{ name: "discord.kit", source: .Path {{ path: "../../kit" }}, {deps} }}] }}\n')
        workspace = work / "workspace.blood"
        workspace.write_text(workspace.read_text().replace('"examples/first"', '"examples/first", "examples/bad"', 1))
        cases = list(COMMANDS.items())
        cases += [(want, enum(trait, code)) for trait, bad_ones in (("Components", COMPONENTS), ("Modals", MODALS)) for want, code in bad_ones.items()]
        # Blood keeps what it has built outside the workspace, so it is told to use this folder.
        env = os.environ | {"NO_COLOR": "1", "BLOOD_DB": str(Path(folder) / "store")}
        subprocess.run(["blood", "pkg", "lock"], cwd=work, check=True, capture_output=True, env=env)
        problems = []
        for some in (cases, list(CLASHES.items()), list(UNCHECKED.items())):
            for old in bad.glob("case*.blood"):
                old.unlink()
            for n, (_, code) in enumerate(some):
                (bad / f"case{n}.blood").write_text(f"namespace bad.case{n}\n\n{code}\n")
            run = subprocess.run(["blood", "check", "--all-errors", "examples/bad"], cwd=work, capture_output=True, text=True, env=env)
            said = run.stdout + run.stderr
            for n, (want, _) in enumerate(some):
                lines = [line for line in said.splitlines() if f"case{n}.blood:" in line and "rejected" in line]
                if not any(want in line for line in lines):
                    problems.append(f"expected `{want}`, got: {lines[0][:300] if lines else 'nothing'}")
            if "--show" in sys.argv:
                print(said)
        print("\n".join(problems) or f"{len(cases) + len(CLASHES) + len(UNCHECKED)} mistakes are refused with the right words")
        return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
