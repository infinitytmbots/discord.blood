#!/usr/bin/env bash
# Opens an issue when the newest Blood no longer accepts the version that this repository asks for with `toolchain`.
# Expects GH_TOKEN and GITHUB_REPOSITORY.
set -euo pipefail

manifest=package.blood
if [[ -f workspace.blood ]]; then manifest=workspace.blood; fi
number='[0-9]+\.[0-9]+\.[0-9]+'
pin=$(sed -nE "s/^ *toolchain: \"($number)\".*/\1/p" "$manifest")
newest=$(gh api repos/anomalyco/blood/releases/latest --jq .tag_name)
newest=${newest#v}
# Blood keeps the oldest version that a project may ask for in its own code.
source="https://raw.githubusercontent.com/anomalyco/blood/v$newest/compiler/drive_core/toolchain/dispatch.blood"
oldest=$(curl -fsSL --retry 3 --connect-timeout 10 --max-time 60 "$source" | sed -nE "s/^.*const OLDEST_CHECKOUT_PIN: str = \"($number)\".*/\1/p")
for one in "$pin" "$newest" "$oldest"; do
    if [[ ! "$one" =~ ^$number$ ]]; then
        echo "::error::Can't read the versions: this repository '$pin', newest '$newest', oldest allowed '$oldest'. If Blood has moved the number, change $0."
        exit 1
    fi
done
echo "This repository asks for Blood $pin. The newest is $newest, which accepts $oldest and later."
if [[ "$(printf '%s\n' "$pin" "$oldest" | sort -V | head -n 1)" == "$oldest" ]]; then exit 0; fi

start="Update Blood: "
title="$start$newest no longer accepts $pin"
body="[Blood $newest](https://github.com/anomalyco/blood/releases/tag/v$newest) accepts projects for Blood $oldest and later. This repository asks for $pin in \`$manifest\`, so \`blood\` $newest refuses to work in it.

1. Read the release notes, and those of the versions in between.
2. \`BLOOD_TOOLCHAIN=local blood rewrite --to $newest --from $pin\` shows what has to change. Add \`--apply\` to change it.
3. \`blood toolchain use $newest\`, then \`blood pkg update\`.
4. Change the other places that name $pin, such as \`BLOOD_VERSION\` in \`.github/workflows/ci.yml\`, and run the tests."

issues=$(gh api --paginate "repos/$GITHUB_REPOSITORY/issues?state=all&creator=github-actions%5Bbot%5D&per_page=100" \
    --jq '.[] | select(.pull_request | not) | [.number, .state, .title] | @tsv')
# Whoever closes one doesn't want to hear about the same versions again.
if grep -Fxq "$title" <<<"$(cut -f 3 <<<"$issues")"; then
    echo "There is an issue for this already."
    exit 0
fi
open=$(awk -F '\t' -v start="$start" '$2 == "open" && index($3, start) == 1 { print $1; exit }' <<<"$issues")
if [[ -n "$open" ]]; then
    gh issue edit "$open" --repo "$GITHUB_REPOSITORY" --title "$title" --body "$body"
else
    gh issue create --repo "$GITHUB_REPOSITORY" --title "$title" --body "$body"
fi
