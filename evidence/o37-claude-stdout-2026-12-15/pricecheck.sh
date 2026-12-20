#!/bin/bash
# pricecheck.sh CENSUS.tsv CONFIGDIR... (METER as decljoin.py takes it): decljoin.py's COST and T for single-session cell projects against cell_meter.py's
# own head bucket for the same project. Config dirs are named by their number in the sorted list, never by name.
set -u
H=$(cd "$(dirname "$0")" && pwd -P); C="$1"; shift
mapfile_sorted() { printf '%s\n' "$@" | LC_ALL=C sort; }
DIRS=($(mapfile_sorted "$@"))
PRICECHECK=1 python3 -I "$H/decljoin.py" "$C" "$@" | grep '^PRICECHECK' | while read -r _ idx proj _ cost _ t; do
  i=${idx#configdir#}; d="$HOME/${DIRS[$i]}/projects/-Users-$(id -un)-$proj"
  python3 -I "$METER/cell_meter.py" "$d" --json | python3 -I -c 'import json,sys; r=json.load(sys.stdin); c,t=float(sys.argv[1]),int(sys.argv[2]); ok=abs(r["COST_head"]-c)<1e-5 and r["T_head"]==t; print("%s %s decljoin COST %.6f T %d | cell_meter COST_head %.6f T_head %d heads %d" % ("EQUAL " if ok else "DIFFER", sys.argv[3], c, t, r["COST_head"], r["T_head"], r["heads"]))' "$cost" "$t" "$proj"
done
