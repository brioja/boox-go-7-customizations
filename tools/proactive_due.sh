#!/usr/bin/env bash
# SessionStart hook: if the last proactive-definitions batch was >= 18 h ago (or never),
# tell Claude to run today's batch. The batch touches the stamp file when it finishes.
stamp="$HOME/.local/share/boox-dict-patches/proactive-last-run"
now=$(date +%s)
last=$(stat -c %Y "$stamp" 2>/dev/null || echo 0)
hours=$(( (now - last) / 3600 ))
[ "$hours" -lt 18 ] && exit 0
msg="Proactive definitions are due (last batch ${hours} h ago; 18 h rule). Before anything else, tell Brandon in one line, then run the daily batch in the proactive-definitions memory: feedback check, BOOX work and new screenshots if it is connected, publish the pages already approved for today (only those tools/approved.py check marks OK; no need to ask again), then prepare the next day's random 3-8 pages (tools/daily_words.py POSITION; screenshot fixes count toward it; check each live page first), each through DLE + Codex + preview, and show Brandon each page's definitions, sources and edit summary at the end. Record the ones he approves with tools/approved.py add. Publish nothing he has not approved. When today's pages are out, run tools/daily_words.py done WORD... and touch $stamp"
jq -n --arg m "$msg" '{hookSpecificOutput:{hookEventName:"SessionStart",additionalContext:$m}}'
