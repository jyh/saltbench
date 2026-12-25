#!/bin/bash
# The three smoke cells of matrix #1, which claude-cost-raw.tsv does not have (run on the run box, 2026-12-23). The first eight columns are those of
# claude-cost-raw.tsv, by the same meter: cell_meter --json, COST to seven decimals, the caps from the cell's ctl/budgets.env. final_T and final_COST are a
# second source: what the harness wrote into ctl/post-end-1.tsv when the cell ended. The config dir is the one that the root's CELLS.tsv names.
M=${CELL_METER:?set CELL_METER to the cell_meter.py of the harness export (export 9d873183acab)}; R=~/cells
printf 'cell\troot\tconfig_dirs\tT\tCOST\tvoid\tC1_USD\tC2_USD\tfinal_T\tfinal_COST\n'
for c in ae304f63 a69e9131 b7537006; do
  cfg=~/$(awk -F'\t' -v c="$c" '$1==c{print $6}' "$R/CELLS.tsv"); S=$(printf '%s' "$R/$c/repo" | sed 's#[/.]#-#g'); [ -d "$cfg/projects/$S" ] || { echo "REFUSED: no transcripts of $c" >&2; exit 1; }
  cap() { grep -E "^(export )?$1=" "$R/$c/ctl/budgets.env" | tail -1 | cut -d= -f2; }
  python3 "$M" "$cfg/projects/$S" --json | python3 -c '
import json,sys
c,c1,c2,t,cost=sys.argv[1:]; d=json.load(sys.stdin)
print("\t".join(map(str,[c,"cells",1,d["T"],round(d["COST"],7),";".join(sorted({v.split(" ")[0] for v in d["void"]})) or "-",c1,c2,t,cost])))
' "$c" "$(cap C1_USD)" "$(cap C2_USD)" $(awk -F'\t' 'NR==1{for(i=1;i<=NF;i++)k[$i]=i} NR==2{print $k["final_T"], $k["final_COST"]}' "$R/$c/ctl/post-end-1.tsv") || exit 1
done
