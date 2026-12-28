#!/usr/bin/env python3
"""Turns results/raw into tables: the median of the valid runs, with how many there were.

    python3 report.py           for results/results.md
    python3 report.py --site    for the website charts and README table
"""
import json
import sys
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from statistics import median

from run import is_valid

HERE = Path(__file__).resolve().parent
ORDER = ["discord.blood", "discord.blood-0.5.0", "discord.js", "discordeno", "twilight", "serenity", "dpp", "discord.net", "concord"]
NAMES = {"default": "As the library starts out", "same": "Keeping servers, channels and roles"}
# On the website, with the language.
ABOUT = {
    "discord.blood": ("discord.blood", "Blood"),
    "twilight": ("Twilight 0.18", "Rust"),
    "serenity": ("Serenity 0.12.5", "Rust"),
    "discordeno": ("Discordeno 21.0.0", "JavaScript"),
    "discord.js": ("discord.js 14.29.0", "JavaScript"),
    "dpp": ("D++ 10.1.7", "C++"),
    "discord.net": ("Discord.Net 3.20.2", "C#"),
    "concord": ("Concord 2.4.0", "C"),
}

runs = defaultdict(list)
for f in sorted((HERE / "results" / "raw").glob("*.json")):
    r = json.loads(f.read_text())
    r["valid"] = is_valid(r)
    runs[r["servers"], r["cache"], r["bot"]].append(r)


def cpu(part):
    return lambda r: r[part]["cpu_seconds"] / r[part]["wall_seconds"] * 100


def highest(r):
    return max(r[p].get("highest_mb", 0) for p in ("start", "measured", "peak", "flood"))


# Name, what to look up, how to write it.
COLUMNS = [
    ("Memory, quiet", lambda r: r["quiet"]["memory_mb"], "{:,.0f} MB"),
    ("Memory, highest", highest, "{:,.0f} MB"),
    ("CPU at average traffic", cpu("measured"), "{:.1f}%"),
    ("CPU at the peak", cpu("peak"), "{:.1f}%"),
    ("CPU per event, flat out", lambda r: r["flood"]["cpu_seconds"] / r["flood"]["events"] * 1e6, "{:.1f} µs"),
    ("Events per second, flat out", lambda r: r["flood"]["events_per_second"], "{:,.0f}"),
    ("Answer, median", lambda r: r["peak"]["median_ms"], "{:.1f} ms"),
    ("Answer, p99", lambda r: r["peak"]["p99_ms"], "{:.1f} ms"),
]


def mid(list_, get):
    """The median, or None if no run has it. Some runs only looked at the memory."""
    values = []
    for r in list_:
        try:
            if r["valid"]:
                values.append(get(r))
        except KeyError:
            pass
    return median(values) if values else None


def write(value, form):
    return "–" if value is None else form.format(value)


def tables():
    for servers in sorted({k[0] for k in runs}, reverse=True):
        for cache in ("default", "same"):
            rows = [(b, runs[servers, cache, b]) for b in ORDER if runs.get((servers, cache, b))]
            if rows:
                yield servers, cache, rows


def markdown():
    for servers, cache, rows in tables():
        print(f"\n### {servers:,} servers. {NAMES[cache]}\n")
        print("| | " + " | ".join(name for name, _, _ in COLUMNS) + " | Runs |")
        print("|---|" + "---:|" * (len(COLUMNS) + 1))
        for bot, list_ in rows:
            cells = [write(mid(list_, get), form) for _, get, form in COLUMNS]
            print(f"| {bot} | " + " | ".join(cells) + f" | {sum(r['valid'] for r in list_)} of {len(list_)} |")


def of(servers, cache, bot):
    return runs.get((servers, cache, bot), [])


def chart(id_, title, better, servers, cache, column, note):
    _, get, form = COLUMNS[column]
    found = [(bot, mid(of(servers, cache, bot), get)) for bot in ABOUT]
    found = sorted((x for x in found if x[1] is not None), key=lambda x: x[1], reverse=better == "more")
    top = max(v for _, v in found)
    rows = [{"name": ABOUT[bot][0], "language": ABOUT[bot][1], "ours": bot == "discord.blood", 
             # Nobody can measure 989,906 events per second that exactly.
             "text": write(round(v, -3) if v > 10_000 else v, form),
             "share": round(v / top * 100, 1)} for bot, v in found]
    return {"id": id_, "title": title, "better": better, "note": note, "rows": rows}


def readme(charts):
    """Keep the README in the same order and units as the speed chart."""
    rows = {c["id"]: {r["name"]: r for r in c["rows"]} for c in charts}
    lines = [
        "| Library | Language | Events/s (10k) | CPU/event (10k) | RAM, servers kept (90k) |",
        "|---|---|---:|---:|---:|",
    ]
    for name, speed in rows["speed"].items():
        label = f"**{name}**" if speed["ours"] else name
        cpu_time = rows["cpu"].get(name, {}).get("text", "–")
        memory = rows["kept"].get(name, {}).get("text", "–")
        lines.append(f"| {label} | {speed['language']} | {speed['text']} | {cpu_time} | {memory} |")

    path = HERE.parent / "README.md"
    start, end = "<!-- benchmarks:start -->", "<!-- benchmarks:end -->"
    before, rest = path.read_text().split(start)
    _, after = rest.split(end)
    path.write_text(before + start + "\n\n" + "\n".join(lines) + "\n\n" + end + after)


def site():
    four = "The JavaScript libraries use one processor core, and the others can use four."
    kept = [(bot, mid(of(90000, "same", bot), COLUMNS[0][1])) for bot in ABOUT]
    ours = next(v for bot, v in kept if bot == "discord.blood")
    second = min(v for bot, v in kept if bot != "discord.blood" and v)
    # Twilight and Serenity answer through other HTTP libraries, and we haven't looked into what makes the difference.
    shown = [c for c in COLUMNS if not c[0].startswith("Answer")]
    out = {
        "measured": datetime.fromisoformat(max(r["at"] for list_ in runs.values() for r in list_)).astimezone().date().isoformat(),
        # The claim at the top. The page leaves it out if it isn't true.
        "claim": {"factor": f"{second / ours:.1f}", "holds": ours < second},
        "charts": [
            chart("kept", "Memory", "less", 90000, "same", 0, "90,000 servers with their channels and roles in memory, before any traffic. Discord.Net needed less once events arrived."),
            chart("speed", "Events per second", "more", 10000, "default", 5, f"As fast as each library can go. {four}"),
            chart("cpu", "CPU per event", "less", 10000, "default", 4, "Processor time for each event, as fast as each library can go."),
            chart("idle", "Memory, nothing kept", "less", 90000, "default", 0,
                  "90,000 servers, each library as it starts out. discord.js, Serenity, D++ and Discord.Net keep a lot unless told otherwise, and the others nothing."),
        ],
        "tables": [
            {"title": f"{servers:,} servers. {NAMES[cache]}", "columns": [c[0] for c in shown],
             "rows": [{"name": ABOUT[bot][0], "ours": bot == "discord.blood",
                       "cells": [write(mid(of(servers, cache, bot), get), form) for _, get, form in shown]}
                      for bot in ABOUT if of(servers, cache, bot)]}
            for servers, cache, _ in tables()
        ],
    }
    readme(out["charts"])
    target = HERE.parent / "docs" / "_data" / "benchmarks.json"
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n")


site() if "--site" in sys.argv else markdown()
