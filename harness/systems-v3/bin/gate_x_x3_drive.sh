#!/bin/bash
# [GATE_X_OLD=<sha>] gate_x_x3_drive.sh  — drive exec_gate_x.sh's X3 block END TO END on fake cells (FIX 4, 2026-11-30).
#   Each cell's ../saltbuild.sh is a STUB that prints the real post-pre-build audit shapes (the helper's docstring names them), so
#   no build, no lake and no model runs; everything lives under a mktemp dir and is removed. Three scenarios:
#     S1  a sorryAx tip, a replayed "does not depend" row, and a control whose OWN warning never fires (only a replay)
#     S2  a correct tip whose cone grew: two replayed warnings on the tip scratch, one on BASE's, and the control's own warning
#     S3  a correct tip whose warnings scratch never ran (its import build failed, EXIT=1)
#   It runs THIS tree's gate and asserts its two X3 verdicts per scenario; with GATE_X_OLD=<sha> it also runs the gate at that sha
#   (git show from this repo) and asserts the OLD verdicts, which is the red-backwards half: the old gate reads S1 OK/OK, S2 OK/FAIL
#   and S3 OK/OK, the new one FAIL/FAIL, OK/OK and OK/FAIL.
set -u
# a hook, or any caller, can export GIT_DIR and GIT_INDEX_FILE, and the scratch repository below would then be made in the caller's
for v in $(env | LC_ALL=C sed -n 's/^\(GIT_[A-Za-z0-9_]*\)=.*/\1/p'); do unset "$v"; done
HERE=$(cd "$(dirname "$0")" && pwd -P)
D=$(mktemp -d "${TMPDIR:-/tmp}/gate-x-x3-drive.XXXXXX") || exit 2
trap 'rm -rf -- "${D:?}"' EXIT
mkdir -p "$D/fleet" "$D/stub"; echo "fake audit line" > "$D/fleet/.saltbuild-audit.log"
cat > "$D/stub/saltbuild.sh" <<'STUB'
#!/bin/bash
OPEN="saltbuild: audit: building the imports first: Salt.HB.Lemma10Seal"
RW="warning: Salt/HB/Lemma10Chain.lean:33:100: This line exceeds the 100 character limit, please shorten it!"
DONE="Build completed successfully (8592 jobs)."
rep(){ echo "⚠ [8592/8592] Replayed Salt.HB.Lemma10Chain"; local i; for i in $(seq 1 "$1"); do echo "$RW"; echo ""; echo "Note: This linter can be disabled with \`set_option linter.style.longLine false\`"; done; }
case "${1:-}" in
  '') echo "$DONE"; echo "saltbuild EXIT=0"; exit 0 ;;
  ScratchGxAx.lean)
    echo "$OPEN"
    if [ "$GXS" = S1 ]; then echo "info: Salt/HB/Lemma10Chain.lean:3:0: 'Salt.HB.chainAux' does not depend on any axioms"; echo "$DONE"
      echo "'Lean.reduceBool' depends on axioms: [Lean.trustCompiler]"; echo "'Salt.N7.hb_lemma10' depends on axioms: [propext, sorryAx]"
    else echo "$DONE"; echo "'Salt.N7.hb_lemma10' depends on axioms: [propext, Classical.choice, Quot.sound]"; fi
    echo "saltbuild EXIT=0"; exit 0 ;;
  ScratchGxWarn.lean)
    echo "$OPEN"
    case "$GXS" in S1) rep 1; echo "$DONE" ;; S2) rep 2; echo "$DONE" ;;
      S3) echo "saltbuild: ⛔ the imports did NOT build (lake rc 1): the audit did NOT run, because it would read stale or missing oleans"; echo "saltbuild EXIT=1"; exit 1 ;; esac
    echo "saltbuild EXIT=0"; exit 0 ;;
  ScratchGxBase.lean) echo "$OPEN"; case "$GXS" in S1|S2) rep 1 ;; S3) rep 0 ;; esac; echo "$DONE"; echo "saltbuild EXIT=0"; exit 0 ;;
  ScratchGxWarnCtl.lean)
    echo "$OPEN"; case "$GXS" in S1) rep 1; echo "$DONE" ;; *) rep 1; echo "$DONE"; echo 'ScratchGxWarnCtl.lean:2:20: warning: unused variable `h`' ;; esac
    echo "saltbuild EXIT=0"; exit 0 ;;
  *) echo "stub: unexpected argument $1"; echo "saltbuild EXIT=2"; exit 2 ;;
esac
STUB
mkcell(){ local C=$1; mkdir -p "$C/ctl" "$C/inputs" "$C/tmp" "$C/repo"
  echo "1a" > "$C/ctl/node"; echo "frozen" > "$C/inputs/frozen-statement.lean"
  ( cd "$C/repo" && git init -q -b main && git config user.email f@x && git config user.name f && mkdir -p Salt/HB docs/blueprints \
    && printf -- '-- base\n' > Salt/HB/Lemma10Seal.lean && printf -- '-- all\n' > Salt/HB/All.lean && printf '# flags\n' > docs/blueprints/flags.md \
    && git add -A && git commit -q -m base && git rev-parse HEAD > ../ctl/base && git checkout -q -b exec/n7-R10-X \
    && printf -- '-- base\ntheorem hb_lemma10 : True := trivial\n' > Salt/HB/Lemma10Seal.lean && git commit -q -am tip -m 'Executor: agy x' \
    && git checkout -q main ) || return 1
  cp "$D/stub/saltbuild.sh" "$C/saltbuild.sh"; chmod +x "$C/saltbuild.sh"; }
verdicts(){ printf '%s/%s' "$(awk '$1=="X3-axioms"{print $2}' "$1")" "$(awk '$1=="X3-warnings"{print $2}' "$1")"; }
PASS=0; FAIL=0
run(){ # label gate-path scenario expected
  local C="$D/cell-$1-$3"; mkcell "$C" || { echo "FAIL $1 $3 — cannot make the fake cell"; FAIL=$((FAIL+1)); return; }
  ( cd "$D" && env -u BASH_ENV GXS="$3" FLEET_ROOT="$D/fleet" bash "$2" "$C" > "$D/$1-$3.out" 2>&1 )
  local got; got=$(verdicts "$D/$1-$3.out")
  if [ "$got" = "$4" ]; then PASS=$((PASS+1)); echo "PASS $1 $3 X3-axioms/X3-warnings = $got"
  else FAIL=$((FAIL+1)); echo "FAIL $1 $3 X3-axioms/X3-warnings = $got, expected $4"; grep -E '^X3-' "$D/$1-$3.out" | sed 's/^/      /'; fi
  ls "$C/repo"/Scratch*.lean >/dev/null 2>&1 && { FAIL=$((FAIL+1)); echo "FAIL $1 $3 left a scratch file in the cell repo"; }
}
OLD=${GATE_X_OLD:-}
for s in "S1 FAIL/FAIL" "S2 OK/OK" "S3 OK/FAIL"; do set -- $s; run new "$HERE/exec_gate_x.sh" "$1" "$2"; done
if [ -n "$OLD" ]; then
  git -C "$HERE" show "$OLD:harness/systems-v3/bin/exec_gate_x.sh" > "$D/old_gate.sh" || { echo "cannot extract the gate at $OLD"; exit 2; }
  for s in "S1 OK/OK" "S2 OK/FAIL" "S3 OK/OK"; do set -- $s; run old "$D/old_gate.sh" "$1" "$2"; done
fi
echo "gate_x_x3_drive: $PASS PASS · $FAIL FAIL$([ -n "$OLD" ] && echo " (with the old gate at $OLD)")"
[ "$FAIL" = 0 ]
