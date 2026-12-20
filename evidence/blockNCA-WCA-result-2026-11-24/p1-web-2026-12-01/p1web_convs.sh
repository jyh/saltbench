#!/bin/bash
# p1web_convs.sh (bench 2026-12-01, kent's LOW on saltbench #500) — read-only, over the two farms p1web.sh built: one line per brain
# transcript, "<farm>\t<root>/<id>\t<conversation id>". p1_vs_table.py checks that no cell's phase-1 conversation is one of its
# phase-2 conversations (a phase-1 read pointed at phase 2's brain again would share every id) and that each farm's per-cell count
# equals its transcripts file. Prints nothing else; an unreadable farm prints UNREAD.
set -u
H=$(cd "$(dirname "$0")" && pwd)
for P in p2 p1; do F=$H/farm-$P
  [ -d "$F" ] || { echo "UNREAD	farm-$P"; continue; }
  for t in "$F"/*/*/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript_full.jsonl; do
    [ -e "$t" ] || continue
    c=${t#$F/}; cell=${c%%/.agyhome/*}; conv=${c#*/brain/}; conv=${conv%%/*}
    printf '%s\t%s\t%s\n' "$P" "$cell" "$conv"
  done
done
