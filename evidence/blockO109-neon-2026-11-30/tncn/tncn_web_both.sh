#!/bin/bash
# tncn_web_both.sh <root> <id> (bench r251, 2026-12-01) — read-only. The web read of a FRESH agy cell on BOTH phases' brains:
# agy_phase_aside_v3.py moves phase 1's .agyhome WHOLE to <root>/_aside/<id>/phase1/ before phase 2, so phase 2 runs with a new brain
# and a read of <root>/<id>/.agyhome covers phase 2 only. Counts each needle's occurrences per brain; run_command is the positive
# control (a brain the client used must name it). A brain dir that is absent prints ABSENT, never 0.
set -u
R=$HOME/${1:?root}; I=${2:?id}
for P in "phase1 $R/_aside/$I/phase1/.agyhome/.gemini/antigravity-cli/brain" "phase2 $R/$I/.agyhome/.gemini/antigravity-cli/brain"; do
  set -- $P; n=$1; B=$2
  if [ ! -d "$B" ]; then echo "$n ABSENT $B"; continue; fi
  printf '%s conversations %s · files %s · bytes %s\n' "$n" "$(ls "$B" | wc -l | tr -d ' ')" "$(find "$B" -type f | wc -l | tr -d ' ')" "$(find "$B" -type f -exec cat {} + | wc -c | tr -d ' ')"
  printf '%s transcript_full %s\n' "$n" "$(ls "$B"/*/.system_generated/logs/transcript_full.jsonl 2>/dev/null | wc -l | tr -d ' ')"
  for s in search_web read_url_content 'BLOCKED by the harness' swarm web_fetch run_command; do
    printf '%s %-24s %s\n' "$n" "$s" "$(/usr/bin/grep -r -h -o -F -- "$s" "$B" 2>/dev/null | wc -l | tr -d ' ')"
  done
done
echo "read at $(date -u +%FT%TZ)"
