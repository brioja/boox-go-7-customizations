#!/usr/bin/env bash
# SessionStart hook: if the last proactive-definitions batch was >= 18 h ago (or never),
# tell Claude to run today's batch. The batch touches the stamp file when it finishes.
stamp="$HOME/.local/share/boox-dict-patches/proactive-last-run"
now=$(date +%s)
last=$(stat -c %Y "$stamp" 2>/dev/null || echo 0)
hours=$(( (now - last) / 3600 ))
[ "$hours" -lt 18 ] && exit 0
msg="Proactive definitions are due (last batch ${hours} h ago; 18 h rule). Before anything else, tell Brandon in one line, then run the daily batch in the proactive-definitions memory: feedback check, new screenshots and anchor, position estimate, then tools/daily_words.py POSITION for the day's random 3-8 pages (screenshot fixes count toward it; check each live page first), each through DLE + Codex + preview + device patch, then show Brandon each page's definitions, sources and edit summary in chat and publish only the pages he approves, holding any page with an issue. When the batch ends (published or declined), run tools/daily_words.py done WORD... and touch $stamp"
jq -n --arg m "$msg" '{hookSpecificOutput:{hookEventName:"SessionStart",additionalContext:$m}}'
