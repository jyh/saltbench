#!/bin/bash
# prep229.sh (bench r308, row 229): stage the shipped dir ship/ from saltbench origin/main, every input DERIVED from a tracked blob.
set -u
SB=~/projects/claude/saltbench; H=$(cd "$(dirname "$0")" && pwd); S="$H/ship"; R=origin/main
[ -e "$S" ] && { echo "REFUSE: $S exists (stage fresh)"; exit 2; }
mkdir -p "$S"
C=evidence/o37-agy-ctl-read-census-2026-11-25
pin() { # $1 path at $R, $2 blob12, $3 dest
  local b; b=$(git -C "$SB" rev-parse "$R:$1" | cut -c1-12)
  [ "$b" = "$2" ] || { echo "REFUSE: $R:$1 is $b, not the pin $2"; exit 2; }
  git -C "$SB" show "$R:$1" > "$3"
  [ "$(git hash-object "$3" | cut -c1-12)" = "$2" ] || { echo "REFUSE: $3 written is not $2"; exit 2; }
  echo "PIN $2 $1 -> $(basename "$3")"
}
pin $C/ctl_census.py 3c9cb8366f7e "$S/ctl_census.py"
pin $C/other_seen.py 6df1c7471bdf "$S/other_seen.py"
cp "$H/ctl_census_join_input.tsv" "$S/"
# the red-first mutant: OTHER-RECORD never set (one line, asserted to occur once)
python3 -I - "$S/ctl_census.py" "$S/ctl_census_mut_other.py" <<'PY'
import sys
s = open(sys.argv[1]).read(); old = "out['other'] += oth"
assert s.count(old) == 1, s.count(old)
open(sys.argv[2], 'w').write(s.replace(old, "out['other'] += 0"))
print('MUTANT ctl_census_mut_other.py: %r -> += 0' % old)
PY
# positive controls, derived from tracked rows (never typed): naaefs01 (NCA join input), l8rfss03 (the 11-20 join, first six columns)
{ echo '#block	id	model	arm	how	families   (bench r308: positive controls, derived from tracked join rows)'
  git -C "$SB" show $R:evidence/blockNCA-WCA-result-2026-11-24/ctl_census_join_input.tsv | awk -F'\t' '$2=="naaefs01"'
  git -C "$SB" show $R:evidence/o37-agy-web-served-2026-11-20/join.tsv | awk -F'\t' -v OFS='\t' '$2=="l8rfss03"{print $1,$2,$3,$4,$5,$6}'
} > "$S/control_join_input.tsv"
{ git -C "$SB" show $R:evidence/blockNCA-WCA-result-2026-11-24/ctl_census_join.tsv | awk -F'\t' '$2=="naaefs01"' | cut -f1-14
  git -C "$SB" show $R:$C/census.tsv | awk -F'\t' '$2=="l8rfss03"' | cut -f1-14
} > "$S/control_expect_census.tsv"
git -C "$SB" show $R:$C/other_seen.tsv | awk -F'\t' '$2=="l8rfss03"' | cut -f1-5 > "$S/control_expect_other.tsv"
n1=$(grep -vc '^#' "$S/control_join_input.tsv"); n2=$(wc -l < "$S/control_expect_census.tsv"); n3=$(wc -l < "$S/control_expect_other.tsv")
[ $((n1)) -eq 2 ] && [ $((n2)) -eq 2 ] && [ $((n3)) -eq 1 ] || { echo "REFUSE: controls read $n1/$n2/$n3 rows, not 2/2/1"; exit 2; }
cp "$H/run229.sh" "$S/"
( cd "$S" && shasum -a 256 * | awk '{print substr($1,1,16), $2}' ) | tee "$H/ship.sha"
