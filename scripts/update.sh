#!/usr/bin/env bash
# Daily catalog update on a self-managed host, started by cron.
# Setup and the reason it is not a GitHub job: README, "Where it runs".
#
# The body lives in functions so bash has read the whole file before the
# `git reset` below can swap it on disk in the middle of a run.
set -euo pipefail

publish() {
    # main can move while we scrape (a code push): rebase and retry instead of
    # losing the day. -X theirs = the freshly scraped catalog.json wins.
    local attempt
    for attempt in 1 2 3; do
        git push --quiet origin HEAD:main && return 0
        git pull --quiet --rebase -X theirs origin main
    done
    return 1
}

update() {
    cd "$(dirname "$(readlink -f "${BASH_SOURCE[0]}")")/.."
    local python=.venv/bin/python
    # cron starts without a locale, and the tests print Estonian package names
    export PYTHONUTF8=1

    echo "=== $(date -u +%FT%TZ) update start"
    # This clone belongs to the job. Starting from what is published means a
    # commit that could not be pushed yesterday, or a run killed halfway,
    # leaves nothing behind for today.
    git fetch --quiet origin main
    git reset --quiet --hard origin/main

    local test_script
    for test_script in tests/test_*.py; do
        "$python" "$test_script"
    done

    # exit 1 from main.py means "a supplier failed, previous data kept": the
    # catalog is still written and worth publishing, so publish first and
    # report the failure afterwards.
    local scrape_status=0
    "$python" scraper/main.py || scrape_status=$?

    git add catalog.json
    if git diff --cached --quiet; then
        echo "catalog.json unchanged, nothing to commit"
    else
        git -c user.name="taks-catalog-bot" \
            -c user.email="actions@users.noreply.github.com" \
            commit --quiet -m "catalog update $(date -u +%F)"
        publish
    fi
    echo "=== $(date -u +%FT%TZ) update end, scraper exit $scrape_status"
    return "$scrape_status"
}

update
