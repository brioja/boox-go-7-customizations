#!/usr/bin/env bash
# Open Chromium (its installed Claude extension loads with it), then start the boox Claude session here.
cd "$(dirname "$(readlink -f "$0")")" || exit 1

# If Chromium is already open, this only adds a window to it.
setsid -f chromium >/dev/null 2>&1 </dev/null

# With no arguments, start the daily batch; any arguments replace that (e.g. ./start.sh --resume).
if [ $# -eq 0 ]; then
  set -- "Run today's daily Wikcionario batch (proactive-definitions memory). If the BOOX is connected, do all its work first: read new screenshots, patch the dictionary, check the copies, delete the screenshots you have read (only those, by full name, once their words are patched), then shut it down with adb (reboot -p, only if adb lists it as model Go7) and tell me it can be unplugged. Words from new screenshots go in the next day's batch. Then publish the pages I already approved for today, without asking again: only those that tools/approved.py check marks OK, with the usual waits, from my Wikcionario account (Sibshops). Hold a page and tell me if it is marked HOLD, a patroller objected to or reverted our edits, or the wrong account is signed in. During the waits, prepare the next day's batch (DLE, Codex, preview), and at the end show me each page's definitions in chat (the senses, examples and synonyms as they will read, what changes from the live page, the source of each sense, the edit summary and any problem) so I can approve them for the next day. Publish nothing I have not approved."
fi

# Same as the claude-idle alias in ~/.bashrc (aliases don't work in scripts).
exec systemd-run --user --scope -p CPUWeight=idle -p IOWeight=1 nice -n 19 \
  claude -n boox --chrome "$@"
