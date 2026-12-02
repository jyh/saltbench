#!/bin/bash
# rerun_on_committed.sh: re-runs pause_slice_check.sh and its mutants on the COMMITTED copies in this directory, so every arm
# can be re-derived from the repository alone (kent's read of #503, MED 2). It lays the tracked files out as the checker's
# runs-dir in a scratch dir, runs both, and deletes the scratch dir. Expected differences from pause_slice_check.out (the run
# on the as-written bytes): the INPUT hashes of the four substituted files (SUBSTITUTED.tsv maps each as-written hash to its
# tracked hash) and the READ AT stamp; every PASS/FAIL line is the same.
# usage: bash rerun_on_committed.sh
set -u
D="$(cd "$(dirname "$0")" && pwd)"
T=$(mktemp -d "${TMPDIR:-/tmp}/pause-rerun.XXXXXX")
mkdir -p "$T/r/ncn-o109-2026-11-30" "$T/r/ncnblk-chain" "$T/r/ncnblkb-chain"
cp "$D/NCN-block.tsv" "$D/NCN-block-c11on.tsv" "$D/NCN-block-c11on.MAP.tsv" "$T/r/ncn-o109-2026-11-30/"
cp "$D/ncnblk-CHAIN-END" "$T/r/ncnblk-chain/CHAIN-END"
cp "$D/ncnblk-chain.log" "$T/r/ncnblk-chain/chain.log"
cp "$D/PAUSE-REBOOT.txt" "$T/r/ncnblk-chain/PAUSE-REBOOT.txt"
cp "$D/ncnblkb-chain.log" "$T/r/ncnblkb-chain/chain.log"
echo "== pause_slice_check.sh on the committed copies"
bash "$D/pause_slice_check.sh" "$T/r"; c=$?
echo "== pause_slice_check_mutants.sh on the committed copies"
bash "$D/pause_slice_check_mutants.sh" "$D/pause_slice_check.sh" "$T/r" "$T/m"; m=$?
find "$T" -delete
echo "RERUN: checker rc $c (must be 0) · mutants rc $m (must be 0)"
[ "$c" = 0 ] && [ "$m" = 0 ]
