#!/bin/bash
# the cells of record only: rec/<level>/<root>/<cell> is a link to the cell; the instrument then reads those roots. Read-only on the cells.
cd "$(dirname "$0")" || exit 2
miss=0; while IFS=$'\t' read -r root cell; do l=$(echo "$root" | sed -E 's/^cells-(l[0-9]|b4|s3).*/\1/'); [ "$l" = "$root" ] && l=rest
  [ -d "$HOME/$root/$cell/ctl" ] || { echo "MISSING $root/$cell"; miss=$((miss+1)); continue; }
  mkdir -p "rec/$l/$root"; [ -e "rec/$l/$root/$cell" ] || ln -s "$HOME/$root/$cell" "rec/$l/$root/$cell"; done < rec.tsv; echo "missing $miss"
for d in rec/*/; do n=$(basename "$d"); ( python3 command_hazard_v3.py --roots "$PWD/rec/$n/cells-*" > "rec-$n.txt" 2> "recerr-$n.txt"; echo "$n rc=$? roots=$(ls "rec/$n" | wc -l | tr -d ' ') cells=$(ls -d rec/$n/*/* | wc -l | tr -d ' ') $(head -1 rec-$n.txt | cut -c1-40)" ) & done; wait
