#!/usr/bin/env bash
# Commits what tools/api has changed to the branch discord-api, and opens a pull request for it.
# If one is open, that one is refreshed: the branch is made again from main with everything that Discord has
# changed since, and commits that people have added to it are put on top.
# Expects VERSION, TESTS (success or failure) and GH_TOKEN, and a checkout with the whole history.
set -euo pipefail
report=$1
branch=discord-api
title="Follow Discord's API: $VERSION"

if [[ "$TESTS" != success ]]; then
    printf '\n> [!CAUTION]\n> The library or its tests failed with what the generator wrote. Fix that on this branch before merging. Your commits stay when the pull request is refreshed.\n' >> "$report"
fi
git config user.name "github-actions[bot]"
bot="41898282+github-actions[bot]@users.noreply.github.com"
git config user.email "$bot"
git switch -c "$branch"
git add -A
git commit -qm "$title"

# A fork can have a branch with this name, too.
number=$(gh pr list --head "$branch" --state open --json number,isCrossRepository --jq '[.[] | select(.isCrossRepository | not)][0].number // empty')
there=false
if git fetch -q origin "$branch" 2>/dev/null; then there=true; fi
if [[ "$there" == true && -n "$number" ]]; then
    for commit in $(git rev-list --reverse --no-merges main..FETCH_HEAD); do
        [[ "$(git show -s --format=%ae "$commit")" == "$bot" ]] && continue
        if ! git cherry-pick --allow-empty --keep-redundant-commits "$commit" >/dev/null; then
            git cherry-pick --abort
            echo "::error::Commit $commit on $branch doesn't fit what Discord has changed since. The branch stays as it is: merge or close pull request $number, and the next run starts afresh."
            exit 1
        fi
    done
fi
# Somebody may have looked at this already, and may have closed it on purpose.
if [[ "$there" == true ]] && git diff --quiet HEAD FETCH_HEAD; then
    seen=$(gh pr list --head "$branch" --state all --json headRefOid,isCrossRepository --jq ".[] | select((.isCrossRepository | not) and .headRefOid == \"$(git rev-parse FETCH_HEAD)\") | .headRefOid")
    if [[ -n "$seen" ]]; then
        echo "The pull request is up to date."
        exit 0
    fi
fi
# Fails if somebody has pushed in the meantime.
if [[ "$there" == true ]]; then git push -q --force-with-lease="$branch:$(git rev-parse FETCH_HEAD)" origin "$branch"; else git push -q origin "$branch"; fi
if [[ -n "$number" ]]; then
    gh pr edit "$number" --title "$title" --body-file "$report"
else
    gh pr create --base main --head "$branch" --title "$title" --body-file "$report"
fi
gh workflow run ci.yml --ref "$branch"
