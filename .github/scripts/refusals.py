#!/usr/bin/env python3
"""Checks what the compiler says about enums that Discord would refuse.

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
OPTION = "/// d\n    Ban {{\n        /// d\n        {} }}"

COMMANDS = {
    "Ping: Discord shows a description here": "Ping",
    "Ban.who: Discord shows a description here": "/// d\n    Ban { who: str }",
    "Ping: Discord allows 100 characters here, and the first paragraph of the comment has 101": "/// " + "ü" * 101 + "\n    Ping",
    "Ping: Discord doesn't allow the name `Pong`": '/// d\n    @discord.Commands(name: "Pong")\n    Ping',
    "PingPing: two commands are called `ping_ping`": '/// d\n    @discord.Commands(name: "ping_ping")\n    Ping,\n    /// d\n    PingPing',
    "Ban.b: Discord wants the options that people must fill in before those with `Option`": "/// d\n    Ban {\n        /// d\n        a: Option<str>,\n        /// d\n        b: str }",
    "Ban.b: two options are called `a`": '/// d\n    Ban {\n        /// d\n        a: str,\n        /// d\n        @discord.Commands(name: "a")\n        b: str }',
    "Ban: Discord allows 25 options": "/// d\n    Ban { " + ",".join(f"\n        /// d\n        o{n}: str" for n in range(26)) + " }",
    "Ban.a: write `i64`, `u64` or `f64`": OPTION.format("a: i32"),
    "Ban.a: a value from Discord can't have this type": OPTION.format("a: (str, str)"),
    "Ban.a: one `Option` is enough": OPTION.format("a: Option<Option<str>>"),
    "Ban.a: an option can't be a message": OPTION.format("a: discord.Message"),
    "Ban.a: `min` doesn't go on an option of this type": OPTION.format("@discord.Commands(min: 1)\n        a: str"),
    "Ban.a: `autocomplete` doesn't go on an option of this type": OPTION.format("@discord.Commands(autocomplete)\n        a: discord.User"),
    "Ban.a: no number fits between `min` and `max`": OPTION.format("@discord.Commands(min: 5, max: 4)\n        a: i64"),
    "Ban.a: no text fits between `min_length` and `max_length`": OPTION.format("@discord.Commands(min_length: 5, max_length: 4)\n        a: str"),
    "Ban.a: `max_length` goes from 0 to 6000": OPTION.format("@discord.Commands(max_length: 6001)\n        a: str"),
    "Ban.a: there is no channel type `Text`": OPTION.format('@discord.Commands(channels: "Text")\n        a: discord.Channel'),
    "Ban.a: `pdf` isn't a file type": OPTION.format('@discord.Commands(file_types: "pdf")\n        a: discord.Attachment'),
    "Ping: `min` doesn't go on a command": "/// d\n    @discord.Commands(min: 1)\n    Ping",
    "Ping: there is no permission `Ban`": '/// d\n    @discord.Commands(permissions: "KickMembers | Ban")\n    Ping',
    "Ping: `dm_only` and what only exists in servers exclude each other": "/// d\n    @discord.Commands(dm_only, permission: .BanMembers)\n    Ping",
    "Look: a menu command has one field, for what it was used on": "@discord.Commands(menu: .User)\n    Look",
    "Look: a command in the menu of messages gets a `discord.Message`": "@discord.Commands(menu: .Message)\n    Look { a: discord.User }",
    "Ban: give the options names": "/// d\n    Ban(discord.User)",
    "Ban: `flatten` goes on a variant that holds one enum": "@discord.Commands(flatten)\n    Ban { a: str }",
    "Ban: `guild_only` doesn't go on a flattened enum": "@discord.Commands(flatten, guild_only)\n    Ban(u64)",
    "Discord allows 100 slash commands": ",\n    ".join(f"/// d\n    C{n}" for n in range(101)),
}

OTHER = {
    "Tag.Show: `nsfw` is for a whole command": "@derive(discord.Commands)\nenum {n} {{\n    /// d\n    Tag({n}Tag),\n}}\n@derive(discord.Commands)\nenum {n}Tag {{\n    /// d\n    @discord.Commands(nsfw)\n    Show,\n}}",
    "A.B.C: Discord has commands, groups and subcommands, and nothing deeper": "".join(f"@derive(discord.Commands)\nenum {{n}}{i} {{{{\n    /// d\n    {'ABC'[i]}({{n}}{i + 1}),\n}}}}\n" for i in range(3)) + "@derive(discord.Commands)\nenum {n}3 {{\n    /// d\n    D,\n}}",
    "B.Two: two commands are called `two`: the other one is `Two`": "@derive(discord.Commands)\nenum {n} {{\n    /// d\n    Two,\n    @discord.Commands(flatten)\n    B({n}B),\n}}\n@derive(discord.Commands)\nenum {n}B {{\n    /// d\n    Two,\n}}",
    "`@derive(discord.Commands)` goes on an enum": "@derive(discord.Commands)\nstruct {n} {{ a: str }}",
    "`@derive(discord.Choices)` goes on an enum of 1 to 25 variants": "@derive(discord.Choices)\nenum {n} {{ A {{ b: str }} }}",
    "Everything: put the variant with `discord.Event` last": "@derive(discord.Commands)\nenum {n}S {{\n    /// d\n    Ping,\n}}\n@derive(discord.Events)\nenum {n} {{ Everything(discord.Event), Command({n}S) }}",
    "MessageCreate: the event with this name holds a `discord.Message`": "@derive(discord.Events)\nenum {n} {{ MessageCreate(discord.User) }}",
    "B: two choices have the same name or value": '@derive(discord.Choices)\nenum {n} {{ A, @discord.Choices(value: "a") B }}',
}


COMPONENTS = {
    "Go.who: an id has no room for this": "Go { who: discord.User }",
    "Go.e: an id has 100 characters, and with this field it can need 107": "Go { a: u64, b: u64, c: u64, d: u64, e: u64 }",
    "Go.b: one `Vec` is enough": "Go { a: Vec<str>, b: Vec<str> }",
    "Go: give the fields names": "Go(u64)",
    "Go: the name has 1 to 100 characters": '@discord.Components(name: "a:b")\n    Go',
    "Stop: two variants are called `go`": 'Go, @discord.Components(name: "go") Stop',
}

FIELD = "/// t\n    Ask {{\n        /// l\n        {} }}"
MODALS = {
    "Ask: Discord shows a description here": "Ask {\n        /// l\n        a: str }",
    "Ask: Discord allows 45 characters here": "/// " + "t" * 46 + "\n    Ask {\n        /// l\n        a: str }",
    "Ask: Discord wants 1 to 5 inputs in a form": "/// t\n    Ask",
    "Ask.a: a form can't ask for this: mark it with `@discord.Modals(state)`": FIELD.format("a: discord.UserId"),
    "Ask.a: a form opens before this is picked": FIELD.format("a: discord.User"),
    "Ask.a: a checkbox is a `bool`": FIELD.format("a: Option<bool>"),
    "Ask.a: a form can't ask for a list of these": FIELD.format("a: Vec<str>"),
    "Ask.a: `min` and `max` are for a `Vec`": FIELD.format("@discord.Modals(max: 2)\n        a: Option<discord.User>"),
    "Ask.a: `paragraph` doesn't go on an input of this type": FIELD.format("@discord.Modals(paragraph)\n        a: bool"),
    "Ask.a: `max_length` goes from 0 to 4000": FIELD.format("@discord.Modals(max_length: 4001)\n        a: str"),
}


def enum(trait, code):
    return f"@derive(discord.{trait})\nenum {{n}} {{{{\n    " + code.replace("{", "{{").replace("}", "}}") + ",\n}}"


def main():
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder) / "repo"
        shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".git", ".blood", "docs"))
        bad = work / "examples" / "bad"
        bad.mkdir()
        deps = "caps: [.Clock, .Env, .Fs, .Net, .Process, .Random, .Scheduler, .Stdio]"
        (bad / "package.blood").write_text(f'Package {{ name: "bad", deps: [Dep {{ name: "discord", source: .Path {{ path: "../../discord" }}, {deps} }}] }}\n')
        workspace = work / "workspace.blood"
        workspace.write_text(workspace.read_text().replace('"examples/first"', '"examples/first", "examples/bad"', 1))
        cases = [(want, enum(trait, code)) for trait, list_ in (("Commands", COMMANDS), ("Components", COMPONENTS), ("Modals", MODALS)) for want, code in list_.items()]
        cases += list(OTHER.items())
        for n, (_, code) in enumerate(cases):
            (bad / f"case{n}.blood").write_text("namespace bad\n\n" + code.format(n=f"Case{n}x") + "\n")
        subprocess.run(["blood", "pkg", "lock"], cwd=work, check=True, capture_output=True)
        env = os.environ | {"NO_COLOR": "1"}
        run = subprocess.run(["blood", "check", "--all-errors", "examples/bad"], cwd=work, capture_output=True, text=True, env=env)
        said = run.stdout + run.stderr
        problems = []
        for n, (want, _) in enumerate(cases):
            lines = [line for line in said.splitlines() if f"case{n}.blood:" in line and "rejected" in line]
            if not any(want in line for line in lines):
                problems.append(f"case {n}: expected `{want}`, got: {lines[0][:300] if lines else 'nothing'}")
        print("\n".join(problems) or f"{len(cases)} bad enums are refused with the right words")
        if "--show" in sys.argv:
            print(said)
        return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
