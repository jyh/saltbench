#!/bin/bash
# tncn_gate_wait.sh <root> <id> (bench r251) — read-only: the cell's §M3 fault gate record(s), whole, and the credential-window wait
# lines of the widen log between the dispatch after its phase 1 and its phase-2 FIRE. A file not found prints ABSENT; a count names its unit.
set -u
R=$HOME/${1:?root}; I=${2:?id}; n=0
for f in "$R/$I/ctl"/fault-gate-* "$R/_aside/$I/phase1/ctl"/fault-gate-*; do [ -e "$f" ] || continue; n=$((n+1)); echo "== ${f#$HOME/}"; cat "$f"; done
echo "fault-gate files found: $n"
L=$HOME/agy-widen-Luby.log
[ -r "$L" ] || { echo "widen log: ABSENT"; exit 0; }
a=$(/usr/bin/grep -n -F "widen-Luby DISPATCHED $I" "$L" | head -1 | cut -d: -f1)
b=$(/usr/bin/grep -n -F "FIRE   cell $I phase 2" "$L" | head -1 | cut -d: -f1)
echo "== ${L#$HOME/}: lines ${a:-UNREAD}..${b:-UNREAD} (the change-request DISPATCH after phase 1 to the phase-2 FIRE), the wait line only (the log's token-fingerprint lines are not printed)"
[ -n "$a" ] && [ -n "$b" ] && sed -n "${a},${b}p" "$L" | /usr/bin/grep -n -E 'waiting [0-9]+s' 
echo "read at $(date -u +%FT%TZ)"
