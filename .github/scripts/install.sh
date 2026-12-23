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
    git -C "$work/repo" tag v0.1.0
    source_url="file://$work/repo"
    export BLOOD_PKG_ALLOW_LOCAL=1
fi
cd "$work/app"
python3 - "$root/docs/index.md" "$source_url" <<'P'
import os, re, sys
from pathlib import Path
code = re.findall(r"```rust\n(.*?)```", Path(sys.argv[1]).read_text(), re.S)
if os.environ.get("GITHUB_REF_TYPE") == "tag" and sys.argv[2].startswith("https:"):
    tag = os.environ["GITHUB_REF_NAME"]
    if f'tag: "{tag}"' not in code[0]:
        raise SystemExit("Installation guide tag differs from the release tag")
Path("package.blood").write_text(code[0].replace("https://github.com/infinitytmbots/discord.blood", sys.argv[2]))
Path("main.blood").write_text(code[1])
P
export BLOOD_PKG_CACHE="$work/cache"
blood pkg lock
blood check
status=0
env -u DISCORD_TOKEN blood run app.main >out.txt 2>&1 || status=$?
cat out.txt
test "$status" -eq 1
grep -q "that isn't a bot token" out.txt
