#!/usr/bin/env bash
# Verify the standalone app from the installation guide against a temporary tag or the public source on release.
export GIT_TERMINAL_PROMPT=0
set -euo pipefail
root=$(cd "$(dirname "$0")/../.." && pwd)
work=$(mktemp -d)
[ -n "$work" ] || exit 1
trap 'rm -rf -- "$work"' EXIT
mkdir "$work/app" "$work/cache"
source_url="https://github.com/infinitytmbots/discord.blood"
if [[ "${1:-}" != "--public" ]]; then
    mkdir "$work/repo"
    tar --exclude .blood --exclude .git -C "$root" -cf - . | tar -C "$work/repo" -xf -
    git -C "$work/repo" init -q
    git -C "$work/repo" add -A
    git -C "$work/repo" -c user.name=ci -c user.email=ci@example.invalid commit -qm copy
    git -C "$work/repo" tag v0.6.0
    source_url="file://$work/repo"
    export BLOOD_PKG_ALLOW_LOCAL=1
fi
cd "$work/app"
python3 - "$root/docs/guides/setup.md" "$source_url" <<'P'
import os, re, sys
from pathlib import Path
code = re.findall(r"```rust\n(.*?)```", Path(sys.argv[1]).read_text(), re.S)
tag = os.environ.get("RELEASE_TAG")
if tag and sys.argv[2].startswith("https:"):
    if f'tag: "{tag}"' not in code[1]:
        raise SystemExit("Installation guide tag differs from the release tag")
Path("package.blood").write_text(code[1].replace("https://github.com/infinitytmbots/discord.blood", sys.argv[2]))
Path("main.blood").write_text(code[0])
P
# Everything that Blood keeps goes away with the folder.
export BLOOD_CACHE_DIR="$work/cache"
blood pkg lock
blood check
status=0
blood run -- try /since who:500 2>&1 | grep -q "user500 joined Discord"
env -u DISCORD_TOKEN blood run >out.txt 2>&1 || status=$?
cat out.txt
test "$status" -eq 1
grep -q "DISCORD_TOKEN" out.txt

# The same with the Redis package, which depends on the first one inside the repository.
mkdir "$work/scaled"
cd "$work/scaled"
cp "$root"/examples/scaled/{bot,main}.blood .
python3 - "$root/docs/guides" "$source_url" <<'P'
import re, sys
from pathlib import Path
blocks = lambda name: re.findall(r"```rust\n(.*?)```", (Path(sys.argv[1]) / name).read_text(), re.S)
manifest = blocks("setup.md")[1].replace('"mybot', '"scaled')
dep = next(b for b in blocks("scaling.md") if b.startswith("Dep {"))
grant = next(b for b in blocks("scaling.md") if b.startswith("Grant {"))
manifest = manifest.replace("    ]\n    grants: [\n", dep + "    ]\n    grants: [\n" + grant)
Path("package.blood").write_text(manifest.replace("https://github.com/infinitytmbots/discord.blood", sys.argv[2]))
P
blood pkg lock
blood check

# And a desktop program with Rich Presence.
mkdir "$work/presence"
cd "$work/presence"
cp "$root/examples/presence/main.blood" .
python3 - "$root/docs/guides" "$source_url" <<'P'
import re, sys
from pathlib import Path
blocks = lambda name: re.findall(r"```rust\n(.*?)```", (Path(sys.argv[1]) / name).read_text(), re.S)
manifest = blocks("setup.md")[1].replace('"mybot', '"presence')
deps = next(b for b in blocks("rpc.md") if b.startswith("Dep {"))
start, end = manifest.index("        Dep {"), manifest.index("    ]\n    grants: [\n")
manifest = manifest[:start] + deps + manifest[end:]
Path("package.blood").write_text(manifest.replace("https://github.com/infinitytmbots/discord.blood", sys.argv[2]))
P
blood pkg lock
blood check

# And with the voice package, which has C code. Neither building nor starting the bot needs libdave.
mkdir -p "$work/jukebox/songs"
cd "$work/jukebox"
cp "$root/examples/jukebox/main.blood" .
python3 - "$root/docs/guides" "$source_url" <<'P'
import re, sys
from pathlib import Path
blocks = lambda name: re.findall(r"```rust\n(.*?)```", (Path(sys.argv[1]) / name).read_text(), re.S)
manifest = blocks("setup.md")[1].replace('"mybot', '"jukebox')
dep = next(b for b in blocks("voice.md") if b.startswith("Dep {"))
manifest = manifest.replace("    ]\n    grants: [\n", dep + "    ]\n    grants: [\n")
Path("package.blood").write_text(manifest.replace("https://github.com/infinitytmbots/discord.blood", sys.argv[2]))
P
blood pkg lock
blood check
blood run -- try "/play song:x" >out.txt 2>&1
grep -q "I don't have that song." out.txt

# And with the kit.
mkdir "$work/moderation"
cd "$work/moderation"
cp "$root"/examples/moderation/{main,warnings}.blood .
python3 - "$root/docs/guides" "$source_url" <<'P'
import re, sys
from pathlib import Path
blocks = lambda name: re.findall(r"```rust\n(.*?)```", (Path(sys.argv[1]) / name).read_text(), re.S)
manifest = blocks("setup.md")[1].replace('"mybot', '"moderation')
dep = next(b for b in blocks("kit.md") if b.startswith("Dep {"))
manifest = manifest.replace("    ]\n    grants: [\n", dep + "    ]\n    grants: [\n")
Path("package.blood").write_text(manifest.replace("https://github.com/infinitytmbots/discord.blood", sys.argv[2]))
P
blood pkg lock
blood check
REPORTS_CHANNEL_ID=1 blood run -- try /help >out.txt 2>&1
grep -q "/warn add" out.txt
