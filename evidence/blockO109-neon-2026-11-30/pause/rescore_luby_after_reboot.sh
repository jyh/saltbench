#!/bin/bash
# rescore_luby_after_reboot.sh — does the driver box's OS update (27.2 -> 27.2.1) move a score of record?
# The withheld suite runs ON THE DRIVER BOX (score_wave_v3.sh scp's solution.rs from the run box and runs B/run_tests.sh locally),
# so the driver box's OS is an input to every block score. Luby's six cells were scored BEFORE the reboot (T-NCN 2026-12-01 02:06Z,
# the Luby harvest 08:32Z). This re-scores them now, with the SAME scorer tree, the SAME invocation as ncn-harvest.sh, into a scratch
# output dir, and compares each score file's verdict lines to the pre-reboot file. Read-only on the run box (every ssh/scp in the
# scorer is a read; measured from its source). Zero model calls.
# usage: bash rescore_luby_after_reboot.sh <out-dir>
set -u
OUT="${1:?out-dir}"; mkdir -p "$OUT"
REL=4e76cc3a2c68515abe340741e6f17534227fb3a9
WT=<THE HAND'S CLEAN RELEASE WORKTREE>-${REL:0:8}; W=$WT/harness/systems-v3
R=$HOME/.fleet/executors/gemini.runs
[ "$(git -C "$WT" rev-parse HEAD)" = "$REL" ] || { echo "REFUSE scorer tree not at $REL"; exit 5; }
[ -z "$(git -C "$WT" status --porcelain)" ] || { echo "REFUSE scorer tree not clean"; exit 5; }
echo "READ AT $(date -u +%FT%TZ)"
echo "driver box: $(sw_vers -productVersion) $(sw_vers -buildVersion) · boottime $(sysctl -n kern.boottime | sed -E 's/^\{ sec = ([0-9]+),.*/\1/')"
echo "scorer tree at $(git -C "$WT" rev-parse --short=12 HEAD) clean; score_wave_v3.sh blob $(git -C "$WT" hash-object "$W/score_wave_v3.sh" | cut -c1-12)"
( set -a; . "$HOME/cells/toolchain.env"; set +a
  echo "toolchain.env sha256/16 $(shasum -a 256 "$HOME/cells/toolchain.env" | cut -c1-16)"
  echo "rustc (pin $RUST_TOOLCHAIN_PIN): $("$RUSTUP_ROOT/toolchains/$RUST_TOOLCHAIN_PIN/bin/rustc" -V 2>&1)"
  echo "cargo (pin): $("$RUSTUP_ROOT/toolchains/$RUST_TOOLCHAIN_PIN/bin/cargo" -V 2>&1)" )
echo "cc: $(cc --version 2>&1 | head -1)"
echo "ld: $(ld -v 2>&1 | head -1)"
echo "sdk: $(xcrun --show-sdk-version 2>&1)"
echo "CLT pkg: $(pkgutil --pkg-info=com.apple.pkg.CLTools_Executables 2>&1 | tr '\n' ' ')"
same=0; diff=0; miss=0
while IFS=$'\t' read -r root task arm ids; do
  pre=""
  for d in ncnluby-harvest tncn-harvest; do [ -f "$R/$d/$root.p2.score.txt" ] && pre="$R/$d/$root.p2.score.txt"; done
  [ -n "$pre" ] || { echo "NO PRE-REBOOT score file for $root"; miss=$((miss+1)); continue; }
  WAVE_FAULT_ROWS=8,9,10 WAVE_PHASE=2 WAVE_CELLS="$ids" WAVE_TASK="$task" WAVE_HOST=<the run box> WAVE_ROOT="$HOME/$root" \
    bash "$W/score_wave_v3.sh" > "$OUT/$root.p2.score.txt" 2>&1; rc=$?
  # verdict lines: the cell's row(s) and the suite counts; a temp path or a stamp is not a verdict
  norm() { command grep -E '^[a-z0-9]+ +(SCORED|EXCLUDED|UNMEASURED|NOT|FAULT)|TESTS [0-9]+/[0-9]+|REGRESSIONS|CLAUSE_TESTS' "$1" | sed -E 's#/(tmp|private|var)/[^ ]*#<tmp>#g' | tr -s ' '; }
  if [ "$(norm "$pre")" = "$(norm "$OUT/$root.p2.score.txt")" ] && [ -n "$(norm "$pre")" ]; then
    echo "SAME  $root ($ids) rc=$rc :: $(norm "$OUT/$root.p2.score.txt" | head -1)"; same=$((same+1))
  else
    echo "DIFF  $root ($ids) rc=$rc"; diff "$pre" "$OUT/$root.p2.score.txt" | sed 's/^/    /' | head -20; diff=$((diff+1))
  fi
  if cmp -s "$pre" "$OUT/$root.p2.score.txt"; then echo "      whole file: BYTE-EQUAL"; else echo "      whole file: differs (lines $(diff "$pre" "$OUT/$root.p2.score.txt" | command grep -c '^[<>]'))"; fi
done < <(cat "$R/tncn-harvest.score-manifest.tsv" "$R/ncnluby-harvest.score-manifest.tsv")
echo "VERDICT same=$same diff=$diff missing=$miss of 6"
[ "$same" = 6 ] && exit 0 || exit 1
