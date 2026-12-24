#!/usr/bin/env python3
"""Writes docs/reference from the `///` comments of every public item, and the two files for AI
tools: docs/llms.txt lists the pages, and docs/llms-full.txt has the guides and the reference in one.

Run it from the repository's root after changing a public item or its comment. With --check it
changes nothing, and fails if the reference is out of date or a guide has code that no test runs.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs" / "reference"
# Folders, title of the page, and what it says in search results.
PACKAGES = [
    (["discord", "discord/commands"], "discord", "running a bot, its commands, buttons and forms, and the fake for tests"),
    (["discord/model"], "discord types", "messages, embeds, components, events and permissions"),
    (["discord/rest"], "discord.rest", "Discord's HTTP API with rate limits, retries and uploads"),
    (["discord/gateway"], "discord.gateway", "one gateway shard with login, heartbeats and resuming"),
    (["discord/store"], "discord.store", "what a bot remembers, in memory"),
    (["redis"], "discord.redis", "what the processes of a bot share, and events for workers, in Redis"),
]
# Where to read about it before looking things up.
GUIDES = {
    "discord": "[Start here](../index.html) · [Cheat sheet](../cheat-sheet.html) · [Tests](../testing.html)",
    "discord types": "[Options](../commands.html) · [Replies](../messages.html) · [Events](../events.html)",
    "discord.rest": "[The parts alone](../parts.html)",
    "discord.gateway": "[The parts alone](../parts.html)",
    "discord.store": "[Scaling](../scaling.html)",
    "discord.redis": "[Scaling](../scaling.html#events-for-workers)",
}
KINDS = "fn|linear struct|struct|enum|trait|bundle|const|shareable service|service|layer|type"


def signature(lines):
    """The declaration of a function or layer, without its body."""
    text, depth, i = "\n".join(lines), 0, 0
    while i < len(text):
        c = text[i]
        if c == "{" and depth == 0:
            if not re.search(r"\b(from|needs|fails)\s*$", text[:i]):
                return re.sub(r"\s+", " ", text[:i]).strip()
            i = text.index("}", i)
        elif c in "([{":
            depth += 1
        elif c in ")]}":
            depth -= 1
        i += 1
    return text.split("\n")[0]


def block(lines):
    """A type as written, without its private fields."""
    kept, comments, hidden = [], [], False
    for line in lines:
        text = line.strip()
        if text.startswith("///"):
            comments.append(line)
        elif text.startswith("@"):
            continue
        elif text.startswith("priv "):
            comments, hidden = [], True
        else:
            kept += comments + [re.sub(r"\{ priv .* \}$", "{}  // private fields", line)]
            comments = []
        if line.startswith("}") or (line == lines[0] and line.endswith("}")):
            break
    if hidden and len(kept) > 1:
        kept.insert(-1, "    // private fields")
    return re.sub(r"\[\[([\w.]+)\]\]", r"\1", "\n".join(kept))


def items(path):
    """Yields (kind, name, declaration, comment) for each public item of a file."""
    lines, comment = path.read_text().split("\n"), []
    for i, line in enumerate(lines):
        if line.startswith("///"):
            comment.append(line[3:].removeprefix(" "))
        elif line.startswith("namespace"):
            yield "file", path.stem, "", comment
            comment = []
        elif re.match(r"pub \w+ discord\.internal\.", line):
            # Only for the code that the derives write.
            comment = []
        elif found := re.match(rf"pub ({KINDS}) ([\w.]+)", line):
            kind = found[1].split()[-1]
            code = signature(lines[i : i + 30]) if kind in ("fn", "layer") else line if kind == "const" else block(lines[i:])
            yield kind, found[2], code, comment
            comment = []
        elif not re.match(r"@|\s|\)", line):
            # An attribute can span several lines.
            comment = []


def undescribed(folder):
    """The public items of a folder without a comment."""
    for path in sorted(folder.glob("*.blood")):
        if path.stem != "package" and not path.stem.endswith("_tests"):
            yield from (name for kind, name, _, comment in items(path) if kind != "file" and not comment)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def prose(comment, names):
    text = "\n".join(comment).strip().replace("```blood", "```rust")
    return re.sub(r"\[\[([\w.]+)\]\]", lambda m: f"[`{m[1]}`](#{slug(m[1])})" if m[1] in names else f"`{m[1]}`", text)


def page(order, folders, package, about):
    """One package's page: each type with its methods, then everything else."""
    found, intro = [], ""
    paths = [path for folder in folders for path in (ROOT / folder).glob("*.blood")]
    for path in sorted(paths, key=lambda p: (p.stem != "client", p.stem)):
        if path.stem == "package" or path.stem.endswith("_tests"):
            continue
        for item in items(path):
            if item[0] == "file":
                # The file that introduces the package lists what is in it, or is the only one.
                if any(line.startswith("- [[") for line in item[3]) and not intro:
                    intro = "\n".join(item[3])
            else:
                found.append(item)
    names = {name for _, name, *_ in found}
    if len(names) != len(found):
        raise SystemExit(f"{package} has two public items with one name")
    owners = [name for kind, name, *_ in found if "." not in name]
    groups = {name: [i for i in found if i[1] == name] for name in owners}
    for item in found:
        if "." in item[1]:
            groups.setdefault(item[1].split(".")[0], []).append(item)
    guide = GUIDES.get(package, "")
    text = [
        f'---\ntitle: {package}\ndescription: "Reference for {package} in Blood: {about}."\nparent: Reference\nnav_order: {order}\n---',
        "<!-- Written by .github/scripts/api_docs.py. Change the comments in the code instead. -->",
        "{% raw %}",
        f"# {package}",
        *([f"Guide: {guide}"] if guide else []),
        prose([intro], names) if intro else about[0].upper() + about[1:] + ".",
        "**Contents:** " + ", ".join(f"[`{n}`](#{slug(n)})" for n in groups),
    ]
    for group in groups.values():
        for _, name, code, comment in group:
            level = "h3" if "." in name else "h2"
            text.append(f'<{level} id="{slug(name)}">{name}</{level}>\n\n```rust\n{code}\n```')
            if comment:
                text.append(prose(comment, names))
    return "\n\n".join(text + ["{% endraw %}"]) + "\n"


def render():
    out = {f"{slug(package)}.md": page(n, folders, package, about) for n, (folders, package, about) in enumerate(PACKAGES, 1)}
    rows = "\n".join(f"| [`{package}`]({slug(package)}.html) | {about} |" for _, package, about in PACKAGES)
    out["index.md"] = (
        '---\ntitle: Reference\ndescription: "Every public function and type of the Discord library for the Blood programming language."\n'
        "nav_order: 90\nhas_children: true\nhas_toc: false\npermalink: /reference/\n---\n\n"
        "<!-- Written by .github/scripts/api_docs.py. Change the comments in the code instead. -->\n\n"
        f"# Reference\n\nEvery public item, from the comments in the code.\n\n| | |\n|---|---|\n{rows}\n"
    )
    return out


def for_agents(pages):
    """llms.txt and llms-full.txt, from the guides and the given reference pages."""
    config = (ROOT / "docs" / "_config.yml").read_text()
    setting = lambda key: re.search(rf'^{key}: "?([^"\n]+)"?$', config, re.M)[1]
    site = setting("url") + setting("baseurl")
    found = []
    for name, text in [(p.name, p.read_text()) for p in (ROOT / "docs").glob("*.md")] + [(f"reference/{n}", t) for n, t in pages.items()]:
        head, body = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S).groups()
        field = lambda key: (re.search(rf'^{key}: "?([^"\n]+)"?$', head, re.M) or ["", ""])[1]
        body = re.sub(r"<!--.*?-->|\{% (?:end)?raw %\}|^\{: [^\n]*\}$", "", body, flags=re.S | re.M)
        body = re.sub(r"<h([23])[^>]*>(.*?)</h[23]>", lambda m: "#" * int(m[1]) + " " + m[2], body)
        here = f"{site}/reference/" if name.startswith("reference/") else f"{site}/"
        body = re.sub(r"\]\((?!https?:|#)([^)]+)\)", lambda m: f"]({here}{m[1]})", body)
        # Navigation numbers restart under each parent. Never break ties by filesystem order.
        position = 0 if name == "reference/index.md" else int(field("nav_order"))
        order = (name.startswith("reference/"), field("parent"), position, name)
        url = f"{site}/{name.replace('index.md', '').replace('.md', '.html')}"
        found.append((order, field("title"), url, field("description"), re.sub(r"\n{3,}", "\n\n", body).strip()))
    found.sort(key=lambda f: f[0])
    intro = f"# {setting('title')}\n\n> {setting('description')}\n"
    links = lambda ref: "\n".join(f"- [{t}]({u}): {d}" for o, t, u, d, _ in found if o[0] == ref)
    short = f"{intro}\nEverything in one file: {site}/llms-full.txt\n\n## Guides\n\n{links(False)}\n\n## Reference\n\n{links(True)}\n"
    full = intro + "".join(f"\n---\n\nSource: {u}\n\n{b}\n" for _, _, u, _, b in found if not u.endswith("/reference/"))
    return {"llms.txt": short, "llms-full.txt": full}


def untested():
    """Code in a guide or the README that isn't in a test or example, apart from its indentation."""
    plain = lambda text: "\n".join(line.strip() for line in text.split("\n"))
    known = plain("\n".join(p.read_text() for p in [*(ROOT / "discord").glob("*_tests.blood"), *(ROOT / "examples").glob("*/*.blood")]))
    for path in [ROOT / "README.md", *sorted((ROOT / "docs").glob("*.md"))]:
        for code in re.findall(r"```rust\n(.*?)```", path.read_text(), re.S):
            # install.sh uses the manifests.
            if re.match(r"(Package|Dep|Grant) \{", code):
                continue
            for part in code.strip().split("\n\n"):
                if plain(part.strip()) not in known:
                    yield f"{path.name}: {part.strip().splitlines()[0]}"


def main():
    want = render()
    if "--check" in sys.argv:
        have = {p.name: p.read_text() for p in OUT.glob("*.md")}
        extra = for_agents(want)
        problems = [f"docs/reference/{n} is out of date: run .github/scripts/api_docs.py" for n in sorted(want.keys() | have.keys()) if want.get(n) != have.get(n)]
        problems += [f"docs/{n} is out of date: run .github/scripts/api_docs.py" for n in extra if not (ROOT / "docs" / n).exists() or (ROOT / "docs" / n).read_text() != extra[n]]
        problems += [f"no test has this code from {line}" for line in untested()]
        problems += [f"{name} needs a comment" for folders, _, _ in PACKAGES for folder in folders for name in undescribed(ROOT / folder)]
        full = extra["llms-full.txt"]
        if full.count("```") % 2 or "pub fn main()" not in full or "Not for production yet" not in full:
            problems.append("llms-full.txt must preserve balanced code blocks, the starter and the runtime warning")
        print("\n".join(problems) or "docs are up to date")
        return 1 if problems else 0
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("*.md"):
        if old.name not in want:
            old.unlink()
    for name, text in want.items():
        (OUT / name).write_text(text)
    for name, text in for_agents(want).items():
        (ROOT / "docs" / name).write_text(text)
    print(f"wrote {len(want)} pages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
