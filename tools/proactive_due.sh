#!/usr/bin/env bash
# SessionStart hook: if the last proactive-definitions batch was >= 20 h ago (or never),
# tell Claude to run today's batch. The batch touches the stamp file when it finishes.
stamp="$HOME/.local/share/boox-dict-patches/proactive-last-run"
now=$(date +%s)
last=$(stat -c %Y "$stamp" 2>/dev/null || echo 0)
hours=$(( (now - last) / 3600 ))
[ "$hours" -lt 20 ] && exit 0
msg="Proactive definitions are due (last batch ${hours} h ago; 20 h rule). Before anything else, tell Brandon in one line, then run the daily batch in the proactive-definitions memory: feedback check, new screenshots and anchor, scan_ahead.py, the next two lemmas through DLE + Codex + preview + device patch, then ask his yes to publish. When the batch ends (published or declined), run: touch $stamp"
jq -n --arg m "$msg" '{hookSpecificOutput:{hookEventName:"SessionStart",additionalContext:$m}}'
