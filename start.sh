#!/usr/bin/env bash
# Open Chromium (its installed Claude extension loads with it), then start the boox Claude session here.
cd "$(dirname "$(readlink -f "$0")")" || exit 1

# If Chromium is already open, this only adds a window to it.
setsid -f chromium >/dev/null 2>&1 </dev/null

# With no arguments, start the daily batch; any arguments replace that (e.g. ./start.sh --resume).
if [ $# -eq 0 ]; then
  set -- "Check the Boox for new screenshots, then run today's daily Wikcionario batch (proactive-definitions memory). Do all the BOOX work first: patch the dictionary, check the copies, and delete the screenshots you have read (only those, by full name, once their words are patched), then shut it down with adb (reboot -p, only if adb lists it as model Go7) and tell me it can be unplugged before you start the waits between publishes. Before anything goes live, show me each page's definitions in chat (the senses, examples and synonyms as they will read, what changes from the live page, the source of each sense and the edit summary) and wait for my OK; publish only the pages I approve, with any changes I ask for, from my Wikcionario account (Sibshops). If a page has an issue (Codex does not agree, a sense has no dictionary source, the live page changed since the draft, a patroller objected to or reverted our edits, or the wrong account is signed in), hold that page and tell me."
fi

# Same as the claude-idle alias in ~/.bashrc (aliases don't work in scripts).
exec systemd-run --user --scope -p CPUWeight=idle -p IOWeight=1 nice -n 19 \
  claude -n boox --chrome "$@"
