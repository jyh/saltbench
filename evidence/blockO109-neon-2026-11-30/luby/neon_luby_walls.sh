#!/bin/bash
# neon_luby_walls.sh <problem> (bench r251, 2026-12-01) — read-only, run AS A FILE on the run box: for every fresh Neon root of one problem
# (~/cells-ncn-<problem>-neon-{plain,salt}-r<k>), one TSV row: root, id, arm, end-1, end-2, phase-1 turn-loop wall, phase-2 turn-loop
# wall. Phase 1's turn-loop record is read where the aside set it (<root>/_aside/<id>/phase1/ctl/). A value it cannot read prints UNREAD,
# never 0 or blank; a root with no cell prints NO-CELL.
set -u
P=${1:?problem, lower case (e.g. luby)}
printf '#root\tid\tarm\tend1\tend2\tp1_wall_s\tp2_wall_s\n'
for R in "$HOME"/cells-ncn-"$P"-neon-*; do
  [ -d "$R" ] || continue
  c=$(ls -d "$R"/*/ctl 2>/dev/null | grep -v '/_aside/' | head -1); [ -n "$c" ] || { printf '%s\tNO-CELL\n' "${R#$HOME/}"; continue; }
  C=${c%/ctl}; I=${C##*/}
  w(){ python3 -I -c 'import json,sys
try: print(json.load(open(sys.argv[1])).get("wall_seconds", "UNREAD"))
except Exception: print("UNREAD")' "$1"; }
  e(){ [ -r "$1" ] && cut -d' ' -f2 "$1" | head -1 || echo UNREAD; }
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "${R#$HOME/}" "$I" "$(head -1 "$C/ctl/arm" 2>/dev/null || echo UNREAD)" \
    "$(e "$C/ctl/end-1")" "$(e "$C/ctl/end-2")" "$(w "$R/_aside/$I/phase1/ctl/agy-turnloop-1.json")" "$(w "$C/ctl/agy-turnloop-2.json")"
done
