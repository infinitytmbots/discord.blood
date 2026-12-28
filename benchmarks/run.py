#!/usr/bin/env python3
"""Replays the traffic in traffic.json to the same bot in several libraries, and measures it.

    python3 run.py                           all of them, with 90,000 servers
    python3 run.py --servers 10000 --bots discord.blood,discord.js --caches same --rounds 1
    python3 run.py --servers 1000            a small bot, with one connection

Needs Docker. Writes one JSON file per run into results/raw.
"""
import argparse
import http.client
import json
import math
import os
import platform
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
BOTS = ["discord.blood", "discord.js", "discordeno", "twilight", "serenity", "dpp", "discord.net", "concord"]
# discord.js leaves out an update of a member it knows if nothing has changed. The made-up traffic has a few of those.
# Concord doesn't know new entries of the audit log. D++ only reports an update of a member that it remembers, if it remembers any.
FEWER = {
    ("discord.js", "default", "GUILD_MEMBER_UPDATE"), ("discord.js", "same", "GUILD_MEMBER_UPDATE"),
    ("concord", "default", "GUILD_AUDIT_LOG_ENTRY_CREATE"), ("concord", "same", "GUILD_AUDIT_LOG_ENTRY_CREATE"),
    ("dpp", "default", "GUILD_MEMBER_UPDATE"),
}
# These can't open several connections, which Discord asks for from 2,500 servers.
ONE_CONNECTION = {"concord"}
CONTROL = "http://127.0.0.1:18080/control/"
# Nobody else's containers have these names, because leftovers of an earlier run are removed.
NET = "discord-blood-bench"
FAKE, BOT = f"{NET}-fake", f"{NET}-bot"


def docker(*args, check=True):
    done = subprocess.run(["docker", *args], capture_output=True, text=True)
    if check and done.returncode:
        raise RuntimeError(f"docker {' '.join(args)}: {done.stderr.strip()}")
    return done.stdout.strip()


class Engine(http.client.HTTPConnection):
    """Docker's own API, because `docker stats` rounds."""

    def connect(self):
        self.sock = socket.socket(socket.AF_UNIX)
        self.sock.connect(os.environ.get("DOCKER_SOCK", "/var/run/docker.sock"))


def usage(name):
    """Processor seconds so far, and megabytes now. Files that Linux keeps in memory don't count."""
    c = Engine("localhost")
    c.request("GET", f"/containers/{name}/stats?stream=false&one-shot=true")
    s = json.loads(c.getresponse().read())
    c.close()
    m = s["memory_stats"]
    if not m:
        raise RuntimeError(f"{name} isn't running: {docker('logs', '--tail', '15', name, check=False)}")
    return s["cpu_stats"]["cpu_usage"]["total_usage"] / 1e9, (m["usage"] - m["stats"].get("inactive_file", 0)) / 1e6


def ask(what, timeout=1500):
    """Asks the fake Discord for something that may take a while, and gives up if the bot has ended."""
    from concurrent.futures import ThreadPoolExecutor, TimeoutError as Late

    def get():
        with urllib.request.urlopen(CONTROL + what, timeout=timeout) as answer:
            return json.load(answer)

    pool = ThreadPoolExecutor(1)
    waiting = pool.submit(get)
    try:
        while True:
            try:
                return waiting.result(timeout=2)
            except Late:
                if docker("inspect", "-f", "{{.State.Running}}", BOT, check=False) != "true":
                    docker("rm", "-f", FAKE, check=False)
                    raise RuntimeError("the bot ended")
    except urllib.error.HTTPError as e:
        raise RuntimeError(e.read().decode().strip())
    finally:
        pool.shutdown(wait=False)


def on_battery():
    """A laptop on battery can be several times slower, which would only show in the numbers."""
    return sys.platform == "darwin" and "Battery Power" in subprocess.run(["pmset", "-g", "batt"], capture_output=True, text=True).stdout


class Highest:
    """The most memory between start and end, looked at twice a second."""

    def __init__(self, name):
        import threading
        self.name, self.top, self.on = name, 0, True
        self.thread = threading.Thread(target=self.look, daemon=True)

    def look(self):
        while self.on:
            try:
                self.top = max(self.top, usage(self.name)[1])
            except Exception:
                return
            time.sleep(0.5)

    def __enter__(self):
        self.thread.start()
        return self

    def __exit__(self, *_):
        self.on = False
        self.thread.join()


def measure(bot, what):
    """Runs `what`, and says what it cost the bot."""
    before, fake = usage(bot), usage(FAKE)
    begin = time.time()
    with Highest(bot) as high:
        out = ask(what)
    after = usage(bot)
    out["cpu_seconds"] = after[0] - before[0]
    out["wall_seconds"] = time.time() - begin
    out["fake_cpu_seconds"] = usage(FAKE)[0] - fake[0]
    out["memory_mb"] = after[1]
    out["highest_mb"] = max(high.top, after[1])
    return out


def shards_for(servers, traffic):
    return max(1, math.ceil(servers / (traffic["servers"] / traffic["shards"])))


def is_valid(r):
    """Whether the bot has handled every event and answered every command. A run that only looked at the memory says so itself."""
    if "check" not in r:
        return r["valid"]
    wrong = [w for w in r["check"]["wrong"] if (r["bot"], r["cache"], w.split(":")[0]) not in FEWER]
    return not wrong and not r["measured"]["lost"] and not r["peak"]["lost"]


def one(bot, cache, servers, args):
    traffic = json.loads((HERE / "traffic.json").read_text())
    shards = shards_for(servers, traffic)
    name = BOT
    docker("rm", "-f", FAKE, name, check=False)
    # Not a private range, because discord.blood doesn't connect to those. Nothing on the internet uses this one.
    docker("network", "create", "--subnet", "7.77.77.0/24", NET, check=False)
    certs = HERE / "results" / "certs"
    certs.mkdir(parents=True, exist_ok=True)
    (certs / "ca.pem").unlink(missing_ok=True)
    # In this network, the fake is Discord.
    docker("run", "-d", "--name", FAKE, "--network", NET, "--network-alias", "discord.com", "--network-alias", "gateway.discord.gg",
           "--cpuset-cpus", args.fake_cpus, "-p", "127.0.0.1:18080:8080", "-v", f"{certs}:/certs",
           "-v", f"{HERE / 'traffic.json'}:/traffic.json:ro", "bench-fake", "-traffic", "/traffic.json", "-servers", str(servers), "-shards", str(shards))
    for _ in range(100):
        if (certs / "ca.pem").exists():
            break
        time.sleep(0.1)
    time.sleep(1)
    docker("run", "-d", "--name", name, "--network", NET, "--cpuset-cpus", args.bot_cpus, "-e", f"CACHE={cache}",
           "-v", f"{certs / 'ca.pem'}:/etc/ssl/certs/ca-certificates.crt:ro", "bench-" + bot.replace(".", "-"))
    out = {"bot": bot, "cache": cache, "servers": servers, "shards": shards}
    try:
        with Highest(name) as high:
            out["start"] = ask("loaded")
        out["start"]["cpu_seconds"], out["start"]["memory_mb"] = usage(name)
        out["start"]["highest_mb"] = high.top
        # Time to tidy up. What a bot needs while nothing happens is measured, too.
        time.sleep(args.rest)
        before = usage(name)
        time.sleep(args.rest)
        after = usage(name)
        out["quiet"] = {"memory_mb": after[1], "cpu_seconds_per_second": (after[0] - before[0]) / args.rest}
        rate = sum(v for k, v in traffic["events_per_second"].items() if k != "INTERACTION_CREATE")
        out["measured"] = measure(name, f"replay?rate={rate}&seconds={args.seconds}")
        out["peak"] = measure(name, f"replay?rate={rate * traffic['peak_factor']}&seconds={args.seconds}")
        guess = ask(f"flood?seed=1&events={args.warm_up}")
        size = int(max(args.warm_up, min(args.most, guess["events_per_second"] * args.flood_seconds)))
        out["flood"] = measure(name, f"flood?seed=2&events={size}")
        out["check"] = ask("verify")
        out["logs"] = docker("logs", "--tail", "5", name, check=False)[-600:]
        out["valid"] = is_valid(out)
    except Exception as e:
        out["valid"], out["error"] = False, str(e)[:900]
        state = json.loads(docker("inspect", name))[0]["State"]
        out["ended"] = {k: state[k] for k in ("Status", "ExitCode", "OOMKilled")}
        out["logs"] = subprocess.run(["docker", "logs", "--tail", "15", name], capture_output=True, text=True).stderr[-1500:]
    finally:
        docker("rm", "-f", FAKE, name, check=False)
    return out


def line(r):
    if "flood" not in r:
        return f"{r['bot']:<14}{r['cache']:<9}FAILED {r.get('error', '')[:150]} {r.get('ended', '')}"
    p = r["peak"]
    return (f"{r['bot']:<14}{r['cache']:<9}{'ok ' if r['valid'] else 'BAD'} start {r['start']['seconds']:6.1f} s  quiet {r['quiet']['memory_mb']:7.0f} MB"
            f"  peak {p['cpu_seconds'] / p['wall_seconds'] * 100:5.2f}% cpu, answers {p['median_ms']:.2f}/{p['p99_ms']:.2f} ms"
            f"  most {r['flood']['events_per_second']:8.0f}/s, {r['flood']['cpu_seconds'] / r['flood']['events'] * 1e6:6.1f} us cpu each, {r['flood']['highest_mb']:6.0f} MB (fake {r['flood']['fake_cpu_seconds'] / r['flood']['wall_seconds']:.1f} cores)")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--servers", type=int, default=90000)
    p.add_argument("--bots", default=",".join(BOTS))
    p.add_argument("--caches", default="default,same")
    p.add_argument("--rounds", type=int, default=3)
    p.add_argument("--seconds", type=int, default=60, help="how long to replay each speed")
    p.add_argument("--rest", type=int, default=15)
    p.add_argument("--warm-up", type=int, default=100_000, help="events before the flood that counts")
    p.add_argument("--flood-seconds", type=int, default=15)
    p.add_argument("--most", type=int, default=3_000_000)
    p.add_argument("--bot-cpus", default="4-7")
    p.add_argument("--fake-cpus", default="0-3")
    p.add_argument("--build", action="store_true")
    args = p.parse_args()
    if args.build:
        for folder in ["fake"] + [f"bots/{b}" for b in BOTS]:
            # Ours needs the library, which is above this folder.
            context = HERE.parent if folder.endswith("discord.blood") else HERE / folder
            docker("build", "-q", "-t", "bench-" + Path(folder).name.replace(".", "-"), "-f", str(HERE / folder / "Dockerfile"), str(context))
    raw = HERE / "results" / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    is_large = shards_for(args.servers, json.loads((HERE / "traffic.json").read_text())) > 1
    good = True
    for n in range(args.rounds):
        # The other way round every second time, so that a slow drift hits all of them.
        bots = args.bots.split(",")[:: -1 if n % 2 else 1]
        for cache in args.caches.split(","):
            for bot in bots:
                if is_large and bot in ONE_CONNECTION:
                    continue
                if on_battery():
                    sys.exit("This computer runs on battery. Plug it in, and start again.")
                r = one(bot, cache, args.servers, args)
                if on_battery():
                    r["valid"] = False
                r["machine"] = {"system": platform.platform(), "docker": docker("info", "--format", "{{.NCPU}} cpus, {{.MemTotal}} bytes, {{.Architecture}}, {{.OperatingSystem}}"), "bot_cpus": args.bot_cpus}
                r["at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                (raw / f"{args.servers}-{bot}-{cache}-{time.strftime('%H%M%S')}.json").write_text(json.dumps(r, indent=1) + "\n")
                print(line(r), flush=True)
                good = good and r["valid"]
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
