#!/bin/bash
# drive_nine.sh: the LZW greenfield suite of record on copies of the nine solutions, on the run box. Nothing is written in a cell.
# usage: drive_nine.sh <task dir LZW/G> <the cells' root> <own empty work folder>; needs ~/cells/toolchain.env
set -u
T=$1; C=$2; W=$3; [ -d "$T/withheld" ] && [ -d "$C" ] && [ ! -e "$W" ] || { echo "REFUSED: no suite, no cells, or the work folder exists"; exit 4; }
set -a; . ~/cells/toolchain.env; set +a
mkdir -p "$W/tmp"; export TMPDIR="$W/tmp"
echo "suite run_tests.sh sha256 $(shasum -a 256 "$T/run_tests.sh" | cut -c1-12) driver_lib.rs $(git hash-object "$T/withheld/tests/driver_lib.rs" | cut -c1-12) driver_main.rs $(git hash-object "$T/withheld/tests/driver_main.rs" | cut -c1-12)"
one() { mkdir -p "$W/$1"; cp "$2" "$W/$1/solution.rs"; b=$(git hash-object "$2" | cut -c1-12); sh "$T/run_tests.sh" "$W/$1" > "$W/$1/out" 2>&1; r=$?; echo "$1 solution $b rc $r $(grep -E '^TESTS ' "$W/$1/out" | tail -1) $(grep -E '^error' "$W/$1/out" | sort | uniq -c | head -3 | tr '\n' ';')"; [ "$b" = "$(git hash-object "$2" | cut -c1-12)" ] || echo "CHANGED $1"; }
for i in 1 2 3 4 5 6 7 8 9; do one av0${i}lzw "$C/av0${i}lzw/repo/solution.rs" & done; wait
one stub "$T/interface.rs"
