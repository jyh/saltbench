#!/bin/bash
# run229.sh (bench r308, STATUS-bench row 229): ON THE RUN BOX. Read-only on every cell; writes only in its own directory.
# Order: both mutants RED, both selftests GREEN, the positive controls EQUAL to their tracked rows, then the TWA read. Any arm out of
# line => VOID, and the TWA read does not run.
set -u
D=$(cd "$(dirname "$0")" && pwd); cd "$D" || exit 9
P=/usr/bin/python3; VOID=0
echo "RUN-BOX $(uname -sm) START $(date -u +%FT%TZ)"
shasum -a 256 * | awk '{print "SHA256/16", substr($1,1,16), $2}'
$P -I ctl_census_mut_other.py --selftest > st_mut.out 2>&1; r=$?; echo "RED  ctl_census mutant(other never set) rc=$r $(tail -1 st_mut.out)"; [ $r -ne 0 ] || VOID=1
$P -I ctl_census.py --selftest > st.out 2>&1; r=$?; echo "GRN  ctl_census selftest rc=$r $(tail -1 st.out)"; [ $r -eq 0 ] || VOID=1
$P -I other_seen.py --selftest ctl_census.py --mutant old > os_mut.out 2>&1; r=$?; echo "RED  other_seen mutant(old) rc=$r $(tail -1 os_mut.out)"; [ $r -ne 0 ] || VOID=1
$P -I other_seen.py --selftest ctl_census.py > os_st.out 2>&1; r=$?; echo "GRN  other_seen selftest rc=$r $(tail -1 os_st.out)"; [ $r -eq 0 ] || VOID=1
$P -I ctl_census.py --join control_join_input.tsv --home "$HOME" --out control_census.tsv --hits control_hits.tsv > control.out 2>&1; r=$?
echo "CTRL ctl_census --join rc=$r $(head -1 control.out)"; [ $r -eq 0 ] || VOID=1
grep -v '^#' control_census.tsv | cut -f1-14 > control_got_census.tsv
if cmp -s control_got_census.tsv control_expect_census.tsv; then echo "CTRL census EQUAL to the tracked rows (naaefs01, l8rfss03)"; else echo "CTRL census DIFFERS:"; diff control_expect_census.tsv control_got_census.tsv; VOID=1; fi
$P -I other_seen.py ctl_census.py control_join_input.tsv control_census.tsv > control_other.out 2>&1; r=$?
echo "CTRL other_seen rc=$r"; [ $r -eq 0 ] || VOID=1
awk -F'\t' '$2=="l8rfss03"' control_other.out | cut -f1-5 > control_got_other.tsv
if cmp -s control_got_other.tsv control_expect_other.tsv; then echo "CTRL other_seen EQUAL to the tracked row (l8rfss03 CONTENT)"; else echo "CTRL other_seen DIFFERS:"; diff control_expect_other.tsv control_got_other.tsv; VOID=1; fi
if [ $VOID -ne 0 ]; then echo "VOID: an arm out of line; the TWA read did not run"; echo "END $(date -u +%FT%TZ)"; exit 3; fi
t0=$(date +%s)
$P -I ctl_census.py --join ctl_census_join_input.tsv --home "$HOME" --out ctl_census_join.tsv --hits ctl_census_hits.tsv > join.out 2>&1; r=$?
t1=$(date +%s); echo "TWA  ctl_census --join rc=$r wall=$((t1-t0))s $(head -1 join.out)"
grep '^#POPULATION' ctl_census_join.tsv
$P -I other_seen.py ctl_census.py ctl_census_join_input.tsv ctl_census_join.tsv > other_seen.out 2>&1; r=$?
t2=$(date +%s); echo "TWA  other_seen rc=$r wall=$((t2-t1))s"
echo "END $(date -u +%FT%TZ)"
