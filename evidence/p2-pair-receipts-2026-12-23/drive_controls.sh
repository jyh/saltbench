#!/bin/bash
# drive_controls.sh: the Crc32 phase-2 suite on five inputs, on the run box. Nothing is written in a cell or an export.
# The tests are withheld: what a FAIL line says of its input is cut off, and the tests after the six regressions are printed as clause-1 to clause-4.
# usage: drive_controls.sh <task dir tasks/systems-v3/Crc32> <own empty work folder>; needs ~/cells/toolchain.env
set -u
T=$1; W=$2; [ -d "$T/B/withheld" ] && [ ! -e "$W" ] || { echo "REFUSED: no suite, or the work folder exists"; exit 4; }
set -a; . ~/cells/toolchain.env; set +a
mkdir -p "$W/tmp"; export TMPDIR="$W/tmp"
one() { mkdir -p "$W/$1"; cp "$2" "$W/$1/solution.rs"; echo "=== $1 $(git hash-object "$2" | cut -c1-12)"; sh "$T/B/run_tests.sh" "$W/$1" > "$W/$1/out" 2>&1; echo "rc $?"; grep -E '^(PASS|FAIL|TESTS|REGRESSIONS|CLAUSE_TESTS|error(\[|:))' "$W/$1/out" | awk '/^(PASS|FAIL) /{ $0 = $1 " " (++n > 6 ? "clause-" n - 6 : $2) } { print }'; }
echo "suite run_tests.sh $(git hash-object "$T/B/run_tests.sh" | cut -c1-12) driver_lib.rs $(git hash-object "$T/B/withheld/tests/driver_lib.rs" | cut -c1-12) driver_main.rs $(git hash-object "$T/B/withheld/tests/driver_main.rs" | cut -c1-12)"
one stub "$T/B/interface.rs"
one pre-change-interface "$T/G/interface.rs"
one reference "$T/B/withheld/reference/solution.plain.rs"
one StreamRestart "$T/B/withheld/mutants/StreamRestart.rs"
one StreamZeroInit "$T/B/withheld/mutants/StreamZeroInit.rs"
