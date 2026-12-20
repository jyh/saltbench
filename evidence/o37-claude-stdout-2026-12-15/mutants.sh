#!/bin/bash
# mutants.sh CENSUS.tsv CONFIGDIR... (METER as decljoin.py takes it): decljoin.py's join, broken two ways. A mutant is KILLED when the join then
# DISAGREES with a receipt the subject could see (SHOWN landed whose RECORD is not LANDED, or SHOWN REFUSED whose RECORD is not REFUSED);
# the unmutated script must show none. A: declare.log's LOCAL time read as UTC. B: the call's window ends before the call.
set -u
H=$(cd "$(dirname "$0")" && pwd -P); W="$H/_mutants"; mkdir -p "$W"
sed 's/    try: return time.mktime(time.strptime(ts, "%Y-%m-%dT%H:%M:%S"))/    try: return calendar.timegm(time.strptime(ts, "%Y-%m-%dT%H:%M:%S"))/' "$H/decljoin.py" > "$W/mutA.py"
sed 's/                lo, hi = t0 - 3, t1 + 3/                lo, hi = t0 - 3, t0 - 2/' "$H/decljoin.py" > "$W/mutB.py"
cp "$H/decljoin.py" "$W/orig.py"
for m in orig mutA mutB; do
  if [ "$m" != orig ] && cmp -s "$H/decljoin.py" "$W/$m.py"; then echo "$m: NOT BUILT (its sed did not apply; the mutant is the original)"; continue; fi
  python3 -I "$W/$m.py" "$@" > "$W/$m.out" 2>&1; rc=$?
  bad=$(sed -n '/^THE JOIN/,/^$/p' "$W/$m.out" | awk '/SHOWN landed/ && !/RECORD LANDED/ {n+=$NF} /SHOWN REFUSED/ && !/RECORD REFUSED/ {n+=$NF} END {print n+0}')
  if [ "$m" = orig ]; then v=$([ "$bad" = 0 ] && echo "BASELINE (0 disagreeing)" || echo "THE JOIN IS WRONG ($bad disagreeing)"); else v=$([ "$bad" -gt 0 ] && echo KILLED || echo SURVIVED); fi
  echo "== $m rc=$rc: $bad visible receipts disagree with the record: $v"; sed -n '/^THE JOIN/,/^$/p' "$W/$m.out"
done
