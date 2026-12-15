#!/bin/bash
# runraw.sh (bench r308, row 229; r309: systems' row-506 LOW 1): the raw/decoded axis on the run box. Read-only on the cells.
# Order: r308's rawaxis.py RED on the plants, rawaxis.py GREEN on them with every mutant killed, the two path controls, the two
# listing controls (each must hold a line whose foreign name r308's pass missed on it), then the TWA read. Every real read is run by r308's tool too,
# and this tool's *_raw columns must equal r308's numbers row for row. Any arm out of line => VOID, and the TWA read does not run.
set -u
D=$(cd "$(dirname "$0")" && pwd); cd "$D" || exit 9
P=/usr/bin/python3; VOID=0
echo "START $(date -u +%FT%TZ)"
shasum -a 256 rawaxis.py rawaxis_r308.py rawaxis_red.py | awk '{print "SHA256/16", substr($1,1,16), $2}'
cols() { # <file> <ctl key> <foreign key>: id, ctl, foreign per row
  awk -F'\t' -v c="$2" -v f="$3" '{delete v; for(i=2;i<=NF;i++){k=$i; sub(/=.*/,"",k); x=$i; sub(/^[^=]*=/,"",x); v[k]=x} print $1, v[c], v[f]}' "$1"
}
same308() { # <new out> <r308 out> <label>
  cols "$1" ctl_lines_raw foreign_names_raw > "$1.raw3"; cols "$2" ctl_byte_lines foreign_names > "$2.raw3"
  if cmp -s "$1.raw3" "$2.raw3"; then echo "R308 $3: *_raw EQUAL to r308's numbers ($(grep -vc '^#' "$1.raw3") rows)"
  else echo "R308 $3: *_raw DIFFERS from r308's numbers:"; diff "$2.raw3" "$1.raw3"; VOID=1; fi
}
$P -I rawaxis_red.py rawaxis_r308.py > red_r308.out 2>&1; r=$?
echo "RED  r308's rawaxis.py on the plants rc=$r $(grep '^SELFTEST' red_r308.out)"; [ $r -ne 0 ] || VOID=1
$P -I rawaxis_red.py rawaxis.py rawaxis_r308.py --mutants > red.out 2>&1; r=$?
echo "GRN  rawaxis.py on the plants rc=$r $(grep -E '^(SELFTEST|MUTANTS)' red.out | tr '\n' ' ')"; [ $r -eq 0 ] || VOID=1
$P -I rawaxis.py control_join_input.tsv "$HOME" > raw_control.out 2>&1; r=$?; echo "CTRL rc=$r"; cut -c1-400 raw_control.out
[ $r -eq 0 ] || VOID=1
$P -I rawaxis_r308.py control_join_input.tsv "$HOME" > raw_control_r308.out 2>&1 || VOID=1; same308 raw_control.out raw_control_r308.out CTRL
$P -I rawaxis.py raw_listing_join_input.tsv "$HOME" > raw_listing.out 2>&1; r=$?; echo "LIST rc=$r"; cut -c1-400 raw_listing.out
[ $r -eq 0 ] || VOID=1
$P -I rawaxis_r308.py raw_listing_join_input.tsv "$HOME" > raw_listing_r308.out 2>&1 || VOID=1; same308 raw_listing.out raw_listing_r308.out LIST
n=$(cols raw_listing.out foreign_lines_not_raw foreign_names | awk '$1 !~ /^#/ && $2 > 0' | wc -l | tr -d ' ')
rows=$(grep -vc '^#' raw_listing.out)
if [ "$n" = "$rows" ] && [ "$rows" -gt 0 ]; then echo "LIST each of $rows rows has a line whose foreign name r308's pass missed on it"
else echo "LIST only $n of $rows rows have a line whose foreign name r308's pass missed on it"; VOID=1; fi
if [ $VOID -ne 0 ]; then echo "VOID: an arm out of line; the TWA read did not run"; echo "END $(date -u +%FT%TZ)"; exit 3; fi
$P -I rawaxis.py ctl_census_join_input.tsv "$HOME" > raw_twa.out 2>&1; r=$?; echo "TWA rc=$r"
$P -I rawaxis_r308.py ctl_census_join_input.tsv "$HOME" > raw_twa_r308.out 2>&1; r8=$?; echo "TWA r308 rc=$r8"
same308 raw_twa.out raw_twa_r308.out TWA
echo "TWA $(cols raw_twa.out ctl_lines foreign_names | awk '$1 !~ /^#/{n++; c+=$2; f+=$3} END{printf "rows=%d ctl_lines=%d foreign_names=%d", n, c, f}') $(tail -1 raw_twa.out)"
echo "END $(date -u +%FT%TZ)"
