#!/bin/bash
# twa_hook_census.sh MANIFEST_DIR [CELLS_HOME] — block TWA, bench r235, read-only, zero spend: per population cell, the export hook's own replies
# in the agy brain, counted in ONE copy of the record (each session's logs/transcript.jsonl; the chunks/ and transcript_full copies
# repeat it). A reply is a line holding "BLOCKED by the harness: '<tool>'"; it is counted per tool name. Beside it, the meter's
# needle ("denied by pre-tool hook") in the same file, so the two instruments can be read against each other.
# Prints: id brain sessions hook_replies by_tool swarm_calls meter_needle   (brain UNREAD = no brain dir; never a zero)
#   hook_replies = transcript LINES (steps) holding a reply; swarm_calls = planner tool_calls naming swarm, the same one copy.
set -u
M=${1:?manifest dir}; H=${2:-$HOME}
printf 'id\tbrain\tsessions\thook_replies\tby_tool\tswarm_calls\tmeter_needle\n'
for f in TWA-flash-tripwire.tsv TWA-flash-rest.tsv TWA-argon-tripwire.tsv TWA-argon-rest.tsv; do
  [ -r "$M/$f" ] || { echo "REFUSE: no manifest $M/$f" >&2; exit 3; }
  /usr/bin/grep -v '^#' "$M/$f" | while IFS=$'\t' read -r root prob arm reps prefix rest; do
    [ -n "$root" ] || continue
    k=1; while [ "$k" -le "$reps" ]; do
      id=$(printf '%s%02d' "$prefix" "$k"); k=$((k+1))
      b="$H/$root/$id/.agyhome/.gemini/antigravity-cli/brain"
      if [ ! -d "$b" ]; then printf '%s\tUNREAD\t-\t-\t-\t-\t-\n' "$id"; continue; fi
      files=$(find "$b" -path '*/.system_generated/logs/transcript.jsonl' -type f)
      n=$(printf '%s\n' "$files" | /usr/bin/grep -c .)
      if [ "$n" = 0 ]; then printf '%s\tpresent\t0\tUNREAD\t-\tUNREAD\tUNREAD\n' "$id"; continue; fi
      # RECORDS, not occurrences: one transcript line is one step, and a denied step carries the reply twice (its content and its
      #   error field), so `grep -o` counts each denial 2x (measured, twawfs101 line 61)
      #   and only a step in ERROR counts (kent's INFO-1 on 14860176: a planner step QUOTING the reply read as a second denial; the
      #   live denial is a step whose "status" is "ERROR", the planner's is "DONE")
      reps_=$(printf '%s\n' "$files" | while read -r t; do /usr/bin/grep -F "BLOCKED by the harness: '" "$t" \
              | /usr/bin/grep -E '"status": *"ERROR"'; done | wc -l | tr -d ' ')
      tools=$(printf '%s\n' "$files" | while read -r t; do /usr/bin/grep -F "BLOCKED by the harness: '" "$t" \
              | /usr/bin/grep -E '"status": *"ERROR"' \
              | sed -n "s/.*BLOCKED by the harness: '\([A-Za-z_]*\)'.*/\1/p"; done \
              | sort | uniq -c | awk '{printf "%s%s=%s", (NR>1?",":""), $2, $1}')
      # a JSON writer may space its separators (kent's INFO-2: "name": "swarm" read 0, a quiet zero); both forms count
      sw=$(printf '%s\n' "$files" | while read -r t; do /usr/bin/grep -F '"tool_calls"' "$t" | /usr/bin/grep -o -E '"name": *"swarm"'; done | wc -l | tr -d ' ')
      mn=$(printf '%s\n' "$files" | while read -r t; do /usr/bin/grep -F "denied by pre-tool hook" "$t"; done | wc -l | tr -d ' ')
      printf '%s\tpresent\t%s\t%s\t%s\t%s\t%s\n' "$id" "$n" "$reps_" "${tools:--}" "$sw" "$mn"
    done
  done
done
