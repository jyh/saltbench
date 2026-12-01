#!/bin/bash
# tncn_cut_turns.sh <root> <id> (bench r251, 2026-12-01) — read-only: CUT TURNS per phase by the NCA table's rule (nca_facts.py:
# lines carrying `print timeout` across agy-stderr-N.txt AND agy-turnloop-stderr-N.txt), phase 1 read where the aside set it.
# A phase whose two files are not both readable prints UNREAD, never 0.
set -u
R=$HOME/${1:?root}; I=${2:?id}
for N in 1 2; do
  if [ "$N" = 1 ]; then D=$R/_aside/$I/phase1/ctl; else D=$R/$I/ctl; fi
  n=0; seen=0
  for f in "agy-stderr-$N.txt" "agy-turnloop-stderr-$N.txt"; do
    if [ -r "$D/$f" ]; then c=$(/usr/bin/grep -c -F 'print timeout' "$D/$f"); n=$((n + c)); seen=$((seen + 1)); echo "phase $N $f: $c line(s) carrying 'print timeout' ($(wc -c < "$D/$f" | tr -d ' ') B)"
    else echo "phase $N $f: UNREADABLE"; fi
  done
  [ "$seen" = 2 ] && echo "phase $N cut_turns_all: $n" || echo "phase $N cut_turns_all: UNREAD"
done
echo "read at $(date -u +%FT%TZ)"
