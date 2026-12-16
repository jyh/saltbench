#!/bin/bash
# run_all.sh CENSUS.tsv CONFIGDIR... (on the run box; METER = the release export's harness/systems-v3): every .out file in this directory but catcause.out
# (catcause.sh prints that one), regenerated; limits.out last, from the tables (limits.py --write re-cuts the 13 RESULT files' limits when they move).
set -u
H=$(cd "$(dirname "$0")" && pwd -P); C="$1"; shift; cd "$H" || exit 3
[ -f "${METER:-}/cell_meter.py" ] || { echo "run_all: REFUSE - METER must name the export's harness/systems-v3"; exit 2; }
python3 -I stdout_census.py "$C" stdout-cells.tsv "$@" > stdout-census.out 2>&1; echo "stdout_census rc=$?"
python3 -I decljoin.py "$C" "$@" > decljoin.out 2>&1; echo "decljoin rc=$?"
python3 -I coverage.py "$C" > coverage.out 2>&1; echo "coverage rc=$?"
python3 -I o90land.py "$@" > o90land.out 2>&1; echo "o90land rc=$?"
python3 -I agycensus.py > agycensus.out 2>&1; echo "agycensus rc=$?"
{ python3 -I parse_check.py decljoin.py; python3 -I outs_check.py decljoin.py; } > parser-checks.out 2>&1; echo "parser checks rc=$?"
bash mutants.sh "$C" "$@" > mutants.out 2>&1; echo "mutants rc=$?"
bash pricecheck.sh "$C" "$@" > pricecheck.out 2>&1; echo "pricecheck rc=$?"
{ python3 -I limits.py --selftest; python3 -I limits.py --check; } > limits.out 2>&1; echo "limits rc=$?"
