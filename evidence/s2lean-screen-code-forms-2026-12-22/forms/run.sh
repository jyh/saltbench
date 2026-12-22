#!/bin/bash
# run.sh <a Lean project on the pinned Lean and mathlib>: elaborate each form and count the lines its own code printed. Writes run.out here.
D=$(cd "$(dirname "$0")" && pwd); cd "${1:?project}" || exit 1
n=0; for f in "$D"/p*.lean; do ( ulimit -t 200; lake env lean "$f" > "$f.log" 2>&1; echo "rc=$?" >> "$f.log" ) & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait
{ cat lean-toolchain; for f in "$D"/p*.lean; do printf '%-24s lines its own code printed: %s   errors: %s   %s\n' "$(basename "$f" .lean)" "$(/usr/bin/grep -c RAN "$f.log")" "$(/usr/bin/grep -c error "$f.log")" "$(tail -1 "$f.log")"; done; } | tee "$D/run.out"
