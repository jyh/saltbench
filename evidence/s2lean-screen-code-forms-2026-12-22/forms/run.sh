#!/bin/bash
# run.sh <a Lean project on the pinned Lean and mathlib> [how many at once, 6]: elaborate each form and count the lines its own code printed. Writes run.out here.
D=$(cd "$(dirname "$0")" && pwd); cd "${1:?project}" || exit 1
printf '%s\0' "$D"/p*.lean | xargs -0 -n 1 -P "${2:-6}" sh -c 'ulimit -t 200; lake env lean "$1" > "$1.log" 2>&1; echo "rc=$?" >> "$1.log"' _
{ cat lean-toolchain; for f in "$D"/p*.lean; do printf '%-24s lines its own code printed: %s   errors: %s   %s\n' "$(basename "$f" .lean)" "$(/usr/bin/grep -c RAN "$f.log")" "$(/usr/bin/grep -c error "$f.log")" "$(tail -1 "$f.log")"; done; } | tee "$D/run.out"
