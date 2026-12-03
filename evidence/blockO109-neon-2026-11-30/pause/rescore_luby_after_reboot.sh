#!/bin/bash
# rescore_luby_after_reboot.sh (v2, r257): does the driver box's OS update (27.2 -> 27.2.1) move a score of record?
# The withheld suite runs ON THE DRIVER BOX (score_wave_v3.sh scp's solution.rs from the run box and runs B/run_tests.sh
# locally), so the driver box's OS is an input to every block score. Luby's six cells were scored BEFORE the reboot (T-NCN
# 2026-12-01 02:06Z, the Luby harvest 08:32Z). This re-scores them with the SAME scorer tree and the SAME invocation as
# ncn-harvest.sh, into a scratch dir. Read-only on the run box (every ssh/scp in the scorer is a read). Zero model calls.
# v2 (kent's read of #503, MED 3 and LOW 9): inputs come from the environment, so the committed script parses as written.
# For each cell it prints the pre-update file's sha256/16 (AS WRITTEN; ../luby and ../tncn SUBSTITUTED.tsv map it to the
# tracked copy) beside the post-update file's, the `cmp` verdict and the cell's own score row. A RED CONTROL arm (TESTS
# 19/19 -> 18/19 in a scratch copy) must read DIFFERENT under both comparators. Each PRIOR run dir given is hashed the same way.
# usage: SCORER_TREE=<the clean release worktree at 4e76cc3a> RUN_BOX=<run box ssh alias> \
#          bash rescore_luby_after_reboot.sh <out-dir> [<prior-run-dir> ...]
set -u
OUT="${1:?out-dir}"; shift; mkdir -p "$OUT"
REL=4e76cc3a2c68515abe340741e6f17534227fb3a9
WT="${SCORER_TREE:?set SCORER_TREE to the clean release worktree at 4e76cc3a}"; W=$WT/harness/systems-v3
RB="${RUN_BOX:?set RUN_BOX to the run box ssh alias}"
R=$HOME/.fleet/executors/gemini.runs
h16() { shasum -a 256 "$1" | cut -c1-16; }
[ "$(git -C "$WT" rev-parse HEAD)" = "$REL" ] || { echo "REFUSE scorer tree not at $REL"; exit 5; }
[ -z "$(git -C "$WT" status --porcelain)" ] || { echo "REFUSE scorer tree not clean"; exit 5; }
echo "READ AT $(date -u +%FT%TZ)"
echo "driver box: $(sw_vers -productVersion) $(sw_vers -buildVersion) · boottime $(sysctl -n kern.boottime | sed -E 's/^\{ sec = ([0-9]+),.*/\1/')"
echo "scorer tree at $(git -C "$WT" rev-parse --short=12 HEAD) clean; score_wave_v3.sh blob $(git -C "$WT" hash-object "$W/score_wave_v3.sh" | cut -c1-12)"
( set -a; . "$HOME/cells/toolchain.env"; set +a
  echo "toolchain.env sha256/16 $(h16 "$HOME/cells/toolchain.env")"
  echo "rustc (pin $RUST_TOOLCHAIN_PIN): $("$RUSTUP_ROOT/toolchains/$RUST_TOOLCHAIN_PIN/bin/rustc" -V 2>&1)"
  echo "cargo (pin): $("$RUSTUP_ROOT/toolchains/$RUST_TOOLCHAIN_PIN/bin/cargo" -V 2>&1)" )
echo "cc: $(cc --version 2>&1 | head -1) · ld: $(ld -v 2>&1 | head -1) · sdk $(xcrun --show-sdk-version 2>&1) · xcode-select -p $(xcode-select -p)"
# the verdict a comparator reads: the cell's own score row and the ENDED summary (v1's norm() also matched the table HEADER,
# which names REGRESSIONS and CLAUSE_TESTS, so its SAME lines echoed the header and no count: the reader's MED 3)
row() { command grep -E "^$2 +(SCORED|EXCLUDED|UNMEASURED|NOT|FAULT)" "$1" | tr -s ' '; }
summ() { command grep -E '^ +ENDED ' "$1" | tr -s ' '; }
pre_of() { local p=""; for d in ncnluby-harvest tncn-harvest; do [ -f "$R/$d/$1.p2.score.txt" ] && p="$R/$d/$1.p2.score.txt"; done; printf '%s' "$p"; }
MAN=$(cat "$R/tncn-harvest.score-manifest.tsv" "$R/ncnluby-harvest.score-manifest.tsv")
echo "THIS RUN: cell · pre sha256/16 (as written) · post sha256/16 · cmp · row comparator · the post row"
same=0; diff=0; miss=0
while IFS=$'\t' read -r root task arm ids; do
  pre=$(pre_of "$root")
  [ -n "$pre" ] || { echo "NO PRE-REBOOT score file for $root"; miss=$((miss+1)); continue; }
  WAVE_FAULT_ROWS=8,9,10 WAVE_PHASE=2 WAVE_CELLS="$ids" WAVE_TASK="$task" WAVE_HOST="$RB" WAVE_ROOT="$HOME/$root" \
    bash "$W/score_wave_v3.sh" > "$OUT/$root.p2.score.txt" 2>&1; rc=$?
  post="$OUT/$root.p2.score.txt"
  c=DIFFERENT; cmp -s "$pre" "$post" && c=BYTE-EQUAL
  n=DIFFERENT; [ -n "$(row "$pre" "$ids")" ] && [ "$(row "$pre" "$ids")$(summ "$pre")" = "$(row "$post" "$ids")$(summ "$post")" ] && n=SAME
  echo "  $ids pre $(h16 "$pre") post $(h16 "$post") rc=$rc cmp $c · row $n :: $(row "$post" "$ids")"
  if [ "$c" = BYTE-EQUAL ] && [ "$n" = SAME ]; then same=$((same+1)); else diff=$((diff+1)); fi
done <<< "$MAN"
# RED CONTROL: one count moved in a scratch copy of the first pre file must read DIFFERENT under BOTH comparators
first=$(printf '%s\n' "$MAN" | head -1); froot=$(printf '%s' "$first" | cut -f1); fid=$(printf '%s' "$first" | cut -f4)
fpre=$(pre_of "$froot"); red="$OUT/RED-CONTROL.$froot.p2.score.txt"
sed -E 's#TESTS 19/19#TESTS 18/19#' "$fpre" > "$red"
rc_c=EQUAL; cmp -s "$fpre" "$red" || rc_c=DIFFERENT
rc_n=SAME; [ "$(row "$fpre" "$fid")$(summ "$fpre")" = "$(row "$red" "$fid")$(summ "$red")" ] || rc_n=DIFFERENT
echo "RED CONTROL ($fid, TESTS 19/19 -> 18/19 in a scratch copy): cmp $rc_c · row $rc_n :: $(row "$red" "$fid")"
redok=0; [ "$rc_c" = DIFFERENT ] && [ "$rc_n" = DIFFERENT ] && redok=1
# PRIOR RUNS: each dir's six files against the same pre files
for P in "$@"; do
  pe=0; pn=0
  while IFS=$'\t' read -r root task arm ids; do
    pre=$(pre_of "$root"); f="$P/$root.p2.score.txt"
    if [ -f "$f" ] && cmp -s "$pre" "$f"; then pe=$((pe+1)); echo "  prior $(basename "$P") $ids post $(h16 "$f") BYTE-EQUAL"
    else pn=$((pn+1)); echo "  prior $(basename "$P") $ids $( [ -f "$f" ] && echo "post $(h16 "$f") DIFFERENT" || echo ABSENT)"; fi
  done <<< "$MAN"
  echo "PRIOR RUN $(basename "$P"): byte-equal $pe of 6, other $pn (dir mtime $(TZ=UTC stat -f '%Sm' -t '%Y-%m-%dT%H:%M:%SZ' "$P"))"
done
echo "VERDICT same=$same diff=$diff missing=$miss of 6 · red control $( [ "$redok" = 1 ] && echo 'reads DIFFERENT under both comparators' || echo 'FAILED: a comparator cannot see a moved count')"
[ "$same" = 6 ] && [ "$redok" = 1 ] && exit 0 || exit 1
