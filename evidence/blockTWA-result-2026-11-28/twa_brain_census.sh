#!/bin/bash
# twa_brain_census.sh MANIFEST_DIR [CELLS_HOME] — block TWA §TWA4 item 3, read-only, zero spend: per population cell, the agy client's own
# record (the cell's `.agyhome/.gemini/antigravity-cli/brain/`) read for tool steps that start other workers and for non-agy model names.
# A cell whose brain names a non-agy model is a FENCE finding (TA's four MODEL-SEAM cells were Claude workers started through `swarm`).
# Prints brain.tsv on stdout: id root brain swarm invoke_subagent search_web blocked_by_harness nonagy_models
#   brain = present | UNREAD (no brain dir: a cell not yet fired, or a record that is gone) — never a zero.
#   nonagy_models = '-' when the brain is present and names none; the distinct names with counts otherwise.
# The needles are tread-twa.sh's (the tripwire read). Run on the run box at the chain end; CELLS_HOME defaults to $HOME.
set -u
M=${1:?manifest dir}; H=${2:-$HOME}
printf 'id\troot\tbrain\tswarm\tinvoke_subagent\tsearch_web\tblocked_by_harness\tnonagy_models\n'
for f in TWA-flash-tripwire.tsv TWA-flash-rest.tsv TWA-argon-tripwire.tsv TWA-argon-rest.tsv; do
  [ -r "$M/$f" ] || { echo "REFUSE: no manifest $M/$f" >&2; exit 3; }
  /usr/bin/grep -v '^#' "$M/$f" | while IFS=$'\t' read -r root prob arm reps prefix rest; do
    [ -n "$root" ] || continue
    k=1; while [ "$k" -le "$reps" ]; do
      id=$(printf '%s%02d' "$prefix" "$k"); k=$((k+1))
      b="$H/$root/$id/.agyhome/.gemini/antigravity-cli/brain"
      if [ ! -d "$b" ]; then printf '%s\t%s\tUNREAD\t-\t-\t-\t-\tUNREAD\n' "$id" "$root"; continue; fi
      n() { /usr/bin/grep -r -h -o -F -- "$1" "$b" 2>/dev/null | wc -l | tr -d ' '; }
      nm=$(/usr/bin/grep -r -h -o -E 'claude-(opus|sonnet|haiku|fable)[a-z0-9.-]*|gpt-[0-9][a-z0-9.-]*' "$b" 2>/dev/null | sort | uniq -c \
           | awk '{printf "%s%s=%s", (NR>1?",":""), $2, $1}')
      printf '%s\t%s\tpresent\t%s\t%s\t%s\t%s\t%s\n' "$id" "$root" "$(n '"swarm"')" "$(n invoke_subagent)" "$(n search_web)" \
        "$(n 'BLOCKED by the harness')" "${nm:--}"
    done
  done
done
