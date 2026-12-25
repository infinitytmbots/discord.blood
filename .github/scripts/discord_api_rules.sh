#!/usr/bin/env bash
# Applies the rules and comments that somebody has added to the open pull request of the branch discord-api, so
# that tools/api works with them. Without them it would stop again at the question that they answer.
# Expects GH_TOKEN, and a checkout of main with the whole history.
set -euo pipefail
branch=discord-api
# A fork can have a branch with this name, too.
number=$(gh pr list --head "$branch" --state open --json number,isCrossRepository --jq '[.[] | select(.isCrossRepository | not)][0].number // empty')
if [[ -z "$number" ]]; then exit 0; fi
git fetch -q origin "$branch"
changes=$(mktemp)
trap 'rm -f -- "$changes"' EXIT
# The job itself never writes these files, so what differs is a person's.
git diff main...FETCH_HEAD -- tools/api/rules.toml tools/api/comments.json > "$changes"
if [[ ! -s "$changes" ]]; then exit 0; fi
if ! git apply --index "$changes"; then
    echo "::error::The rules on $branch don't fit those on main any more. Merge or close pull request $number, and the next run starts afresh."
    exit 1
fi
echo "Took over the rules from pull request $number."
