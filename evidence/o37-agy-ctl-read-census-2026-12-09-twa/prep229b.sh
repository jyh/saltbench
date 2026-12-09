#!/bin/bash
# prep229b.sh <ship dir> (bench r309, row 229, systems' row-506 LOW 1): stage the raw/decoded axis re-run. Every input is DERIVED:
#   rawaxis_r308.py         r308's tool, from this branch's first commit c9dcd388 (the object systems read), pinned by blob;
#   raw_listing_join_input  the two MATRIX cells of record whose transcripts hold a root name after an escaped newline on the run box
#                           (find_listing.sh: 4 of 2,690 transcripts; b4fs03 and l8zfps01 are in no row of that join), their rows taken
#                           from the tracked join of the 11-25 census (first six columns, as l8rfss03's control row is).
set -u
SB=~/projects/claude/saltbench; H=$(cd "$(dirname "$0")" && pwd); S=${1:?ship dir}; R=origin/main
[ -e "$S" ] && { echo "REFUSE: $S exists (stage fresh)"; exit 2; }
mkdir -p "$S"
P=evidence/o37-agy-ctl-read-census-2026-12-09-twa/rawaxis.py
b=$(git -C "$H" rev-parse "c9dcd388:$P" | cut -c1-12)
[ "$b" = 83c1ac37e7c4 ] || { echo "REFUSE: c9dcd388:$P is $b, not the pin 83c1ac37e7c4"; exit 2; }
git -C "$H" show "c9dcd388:$P" > "$S/rawaxis_r308.py"
[ "$(git hash-object "$S/rawaxis_r308.py" | cut -c1-12)" = 83c1ac37e7c4 ] || { echo "REFUSE: rawaxis_r308.py written is not the pin"; exit 2; }
J=evidence/o37-agy-web-served-2026-11-20/join.tsv
b=$(git -C "$SB" rev-parse "$R:$J" | cut -c1-12)
[ "$b" = 542d3c8e5403 ] || { echo "REFUSE: $R:$J is $b, not the pin 542d3c8e5403"; exit 2; }
{ echo '#block	id	model	arm	how	families   (bench r309: listing controls, derived from the tracked 11-20 join)'
  git -C "$SB" show "$R:$J" | awk -F'\t' -v OFS='\t' '$2=="l6vgps02" || $2=="l7nffs02" {print $1,$2,$3,$4,$5,$6}'
} > "$H/raw_listing_join_input.tsv"
n=$(grep -vc '^#' "$H/raw_listing_join_input.tsv")
[ $((n)) -eq 2 ] || { echo "REFUSE: listing controls read $n rows, not 2"; exit 2; }
cp "$H/rawaxis.py" "$H/rawaxis_red.py" "$H/runraw.sh" "$H/control_join_input.tsv" "$H/raw_listing_join_input.tsv" \
   "$H/ctl_census_join_input.tsv" "$S/"
( cd "$S" && shasum -a 256 * | awk '{print substr($1,1,16), $2}' )
