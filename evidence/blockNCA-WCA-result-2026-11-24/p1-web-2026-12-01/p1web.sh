#!/bin/bash
# p1web.sh (bench r251) — read-only, zero spend. The NCA/WCA RESULT's web read (nca_cells_gen.py WEB_SH + web_brain_census.py, main
# blob 718cb2c6, UNCHANGED) farms the standing ROOTS and globs <root>/<id>/.agyhome, so it reads only the brain left in the cell after
# agy_phase_aside_v3.py moved phase 1's .agyhome to <root>/_aside/<id>/phase1/. This runs the same census twice:
#   P2 (CONTROL): WEB_SH's own farm (farm/<root> -> ~/<root>) — its transcript counts must EQUAL the published web_transcripts.tsv
#   P1: farm/<root>/<id> -> ~/<root>/_aside/<id>/phase1, one link per published (root, id) whose aside holds a .agyhome
set -u
H=$(cd "$(dirname "$0")" && pwd); OUT=$H/out
[ -e "$OUT" ] && { echo "REFUSE: $OUT exists (run once)"; exit 3; }
mkdir -p "$OUT" "$H/farm-p2" "$H/farm-p1"
cut -d/ -f1 "$H/cells96.txt" | sort -u > "$OUT/roots.txt"
while read -r r; do [ -d "$HOME/$r" ] || { echo "MISSING ROOT $r"; exit 4; }; ln -s "$HOME/$r" "$H/farm-p2/$r"; done < "$OUT/roots.txt"
na=0; while read -r c; do r=${c%%/*}; i=${c#*/}; t=$HOME/$r/_aside/$i/phase1
  if [ -d "$t/.agyhome" ]; then mkdir -p "$H/farm-p1/$r"; ln -s "$t" "$H/farm-p1/$r/$i"; else echo "P1-NO-ASIDE-AGYHOME $c" >> "$OUT/absent.txt"; na=$((na+1)); fi
done < "$H/cells96.txt"
echo "roots $(wc -l < "$OUT/roots.txt" | tr -d ' ') · cells 96 · P1 linked $((96-na)) · P1 without an aside .agyhome $na"
for P in p2 p1; do F=$H/farm-$P
  /usr/bin/python3 -I "$H/web_brain_census.py" "$F" > "$OUT/$P.raw"; echo "$P census rc=$?"
  sed "s|$F/||" "$OUT/$P.raw" > "$OUT/${P}_census.tsv"
  for c in "$F"/*/*/; do c=${c%/}; [ -d "$c/.agyhome" ] || continue
    printf '%s\t%s\n' "${c#$F/}" "$(ls "$c"/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript_full.jsonl 2>/dev/null | wc -l | tr -d ' ')"
  done > "$OUT/${P}_transcripts.tsv"
done
echo "-- P2 CONTROL vs published web_transcripts.tsv:"
if cmp -s "$H/published_web_transcripts.tsv" "$OUT/p2_transcripts.tsv"; then echo "   EQUAL ($(wc -l < "$OUT/p2_transcripts.tsv" | tr -d ' ') rows)"; else echo "   DIFFERS"; diff "$H/published_web_transcripts.tsv" "$OUT/p2_transcripts.tsv" | head -8; fi
echo "-- P1 trailer:"; grep '^#' "$OUT/p1_census.tsv"
echo "-- P1 rows with a network call:"; grep -v '^#' "$OUT/p1_census.tsv" || echo "   none"
echo "-- P1: cells read $(wc -l < "$OUT/p1_transcripts.tsv" | tr -d ' ') · with 0 transcripts $(awk -F'\t' '$2==0' "$OUT/p1_transcripts.tsv" | wc -l | tr -d ' ') · transcripts $(awk -F'\t' '{s+=$2} END{print s+0}' "$OUT/p1_transcripts.tsv")"
echo "-- P1 without an aside .agyhome:"; cat "$OUT/absent.txt" 2>/dev/null | sed 's/^/   /'
