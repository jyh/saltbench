#!/bin/sh
# prove_pre_push.sh -- RED PROVEN BEFORE GREEN IS BELIEVED, for .githooks/pre-push.
#
# A guard that has only ever been seen to pass is indistinguishable from a guard
# that cannot fail. This prover drives BOTH arms of .githooks/pre-push against a
# real `git push` into a real (scratch, bare) remote:
#
#   GREEN arms  -- a clean push must SUCCEED **and print its receipt**. A silent
#                  success is not evidence: a hook that never ran passes too.
#   RED arms    -- a private-record path in a commit MESSAGE, the same path in a
#                  FILE the commit ADDS, and a session trailer in a message must
#                  each be REFUSED, and the remote ref must NOT have moved.
#   DELETE arm  -- deleting a ref pushes no objects and must be ALLOWED.
#   MUTATION    -- the same refused push must SUCCEED with `--no-verify`. Without
#     CONTROL      this arm, every red above is equally consistent with "the push
#                  would have failed anyway", and the prover would prove nothing.
#
# ⛔ THE FIXTURES ARE NOT RETYPED. The forbidden shapes are read OUT OF THE GATE
#    SCRIPTS THEMSELVES (check_private_paths._EMPLOYER and
#    check_commit_trailers._SESSION_KEY), assembled at run time. Two reasons, and
#    the second is not style: a retyped fixture drifts silently when the gate's
#    list changes, AND this prover is a TRACKED FILE that the gate's own tree
#    ratchet scans -- spelling a private path here would make the prover trip the
#    gate it exists to drive.
#
# ⛔ THE SANDBOX IS REACHED BY ABSOLUTE PATH AND `git -C`, NEVER BY `cd`. A
#    fixture that reaches its sandbox by changing directory can, on any early
#    failure, run its git commands against THE REPOSITORY UNDER TEST.
#
# usage:  sh .githooks/prove_pre_push.sh
set -u

HERE=$(cd "$(dirname "$0")" && pwd)
REPO=$(cd "$HERE/.." && pwd)
# PROVE_HOOK: drive a DIFFERENT hook file through the same arms -- the red-first form:
#   PROVE_HOOK=<old hook> sh .githooks/prove_pre_push.sh  must FAIL on the arm a change adds.
HOOK=${PROVE_HOOK:-$HERE/pre-push}
PATHS_GATE="$REPO/scripts/check_private_paths.py"
TRAILER_GATE="$REPO/scripts/check_commit_trailers.py"
SUBJECT_GATE="$REPO/scripts/check_pr_descriptions.py"
SUBJECT_BASELINE="$REPO/scripts/subject_debt_baseline.tsv"
INFRA_GATE="$REPO/scripts/check_infra_names.py"

fail=0
note() { printf '%s\n' "$*"; }
bad()  { printf 'FAIL %s\n' "$*"; fail=$((fail + 1)); }

[ -f "$HOOK" ]         || { note "FAIL: no $HOOK"; exit 2; }
[ -x "$HOOK" ]         || { note "FAIL: $HOOK is not executable -- it would be INERT on this platform"; exit 2; }
[ -f "$PATHS_GATE" ]   || { note "FAIL: no $PATHS_GATE"; exit 2; }
[ -f "$TRAILER_GATE" ] || { note "FAIL: no $TRAILER_GATE"; exit 2; }

PY=
for c in python3 python py; do
  if "$c" -c "" >/dev/null 2>&1; then PY="$c"; break; fi
done
[ -n "$PY" ] || { note "FAIL: no working python interpreter"; exit 2; }

# ---- fixtures, read out of the gates ---------------------------------------
# Loading a gate as a module runs no main(): both guard it behind __main__.
read_const() {
  "$PY" - "$1" "$2" <<'PYEOF'
import sys, types
src_path, expr = sys.argv[1], sys.argv[2]
mod = types.ModuleType("_gate_under_proof")
mod.__file__ = src_path
with open(src_path, encoding="utf-8") as fh:
    exec(compile(fh.read(), src_path, "exec"), mod.__dict__)
print(eval(expr, mod.__dict__))
PYEOF
}

# ---- this proof's own output is scanned before it is printed -----------------
# A CI log on a public repository is public. From 2026-10-15 ARM 22's receipt PRINTED the listed name it
# had proved absent, in every run, and the run was green. So the proof runs as a child, and what it says
# reaches the log only through the gate's own list: a listed name is printed as <name N>, N its index in
# FORBIDDEN, and is a FAILURE of the proof. If the output cannot be scanned it is withheld, exit 2.
# LIMIT: the infrastructure names only; the prover names no other gate's word in a receipt by convention.
show_scanned() { # <file> -> the file with every listed name as <name N>; 0 none, 1 some, 3 could not scan
  "$PY" - "$INFRA_GATE" "$1" <<'PYEOF'
import re, sys, types
try:
    mod = types.ModuleType("_gate_under_proof")
    mod.__file__ = sys.argv[1]
    with open(sys.argv[1], encoding="utf-8") as fh:
        exec(compile(fh.read(), sys.argv[1], "exec"), mod.__dict__)
    names = list(mod.FORBIDDEN)
    with open(sys.argv[2], encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    assert names and text
except Exception:
    sys.exit(3)
hits = 0
for i in sorted(range(len(names)), key=lambda k: -len(names[k])):
    text, n = re.subn(re.escape(names[i]), "<name %d>" % i, text, flags=re.I)
    hits += n
sys.stdout.buffer.write(text.encode("utf-8", "replace"))
sys.exit(1 if hits else 0)
PYEOF
}
if [ "${1:-}" != --scanned ]; then
  OWN=$(mktemp -d) || { note "FAIL: mktemp -d"; exit 2; }
  trap 'rm -rf -- "${OWN:?}"' EXIT
  # the scan can go red: a planted line carrying a listed name must come back by index, never in clear, and so must the same
  #   name UPPER-CASED on a second line and Title-cased on a third (the scan folds case: two spellings alone would pass a scan that
  #   matched just those two). The three spellings must be three, or the case lines prove nothing (a name with no letters).
  [ "$(read_const "$INFRA_GATE" 'len({FORBIDDEN[1], FORBIDDEN[1].upper(), FORBIDDEN[1].title()})')" = 3 ] || {
    note "FAIL: the planted name's three spellings are not three, so the case-folding lines would prove nothing"; exit 2; }
  read_const "$INFRA_GATE" '"planted: " + FORBIDDEN[1] + "\nPLANTED: " + FORBIDDEN[1].upper() + "\nPlanted: " + FORBIDDEN[1].title()' > "$OWN/plant"
  show_scanned "$OWN/plant" > "$OWN/plant.out"; prc=$?
  if [ "$prc" -ne 1 ] || [ "$(cat "$OWN/plant.out")" != "$(printf 'planted: <name 1>\nPLANTED: <name 1>\nPlanted: <name 1>')" ]; then
    note "FAIL: the scan of this proof's own output does not catch a planted name (exit $prc)"; exit 2
  fi
  # the child's stdout goes to the log as it is; its stderr goes through a pipe that prefixes each line with "2> ". The marker below
  #   must arrive WITH the prefix, so a marker written to stdout (its `>&2` dropped) does not pass as proof that stderr reaches the scan.
  #   The child's own exit is kept in a file, because a pipeline's status is its last stage's.
  { { sh "$0" --scanned 2>&1 1>&3 3>&-; echo "$?" > "$OWN/crc"; } | awk '{ print "2> " $0; fflush() }' 1>&3 3>&-; } 3> "$OWN/log"
  crc=$(cat "$OWN/crc")
  case "$crc" in ''|*[!0-9]*) note "FAIL: this proof's own exit could not be read, so its output is withheld"; exit 2 ;; esac
  show_scanned "$OWN/log" > "$OWN/log.out"; src=$?
  [ "$src" -eq 3 ] && { note "FAIL: this proof's own output could not be scanned, so it is withheld (the proof's exit was $crc)"; exit 2; }
  # the child's first line goes to STDERR, and it must be in what was scanned, tagged as stderr: stderr reaches the scan, never the
  #   log around it, and the line did not reach the scan by way of stdout
  if ! grep -qF "2> own output: the proof's stderr is captured and scanned" "$OWN/log"; then
    note "FAIL: this proof's stderr did not reach the scan of its own output (the proof's exit was $crc)"; exit 2
  fi
  cat "$OWN/log.out"
  if [ "$src" -ne 0 ]; then
    note "FAIL own-output: a listed infrastructure name reached this proof's own output (shown above as <name N>, its index in the gate's list)"
    [ "$crc" -ne 0 ] || crc=1
  else
    note "own output: scanned against the gate's list before printing, no listed name"
  fi
  exit "$crc"
fi
echo "own output: the proof's stderr is captured and scanned" >&2

PRIVATE_PATH=$(read_const "$PATHS_GATE" '_EMPLOYER[0] + "/notes/x.md"') || PRIVATE_PATH=
TRAILER_KEY=$(read_const "$TRAILER_GATE" '_SESSION_KEY') || TRAILER_KEY=
[ -n "$PRIVATE_PATH" ] || { note "FAIL: could not read the private-path fixture out of the gate"; exit 2; }
[ -n "$TRAILER_KEY" ]  || { note "FAIL: could not read the trailer key out of the gate"; exit 2; }

# THE SUBJECT GATE'S WORDS (desk QA), read out of it: the longest lane word
# and the first family word. Each must be exactly one finding in a subject, or
# its arm is vacuous. Neither word is ever spelled in this file.
[ -f "$SUBJECT_GATE" ] || { note "FAIL: no $SUBJECT_GATE"; exit 2; }
[ -f "$SUBJECT_BASELINE" ] || { note "FAIL: no $SUBJECT_BASELINE"; exit 2; }
[ -f "$INFRA_GATE" ] || { note "FAIL: no $INFRA_GATE"; exit 2; }
# The infra fixture is READ OUT OF THE GATE (it assembles its names and never spells them; so does this
# prover), and its own scan must find exactly ONE occurrence on the planted line or the arm proves nothing.
INFRA_NAME=$(read_const "$INFRA_GATE" 'FORBIDDEN[1]') || INFRA_NAME=
[ -n "$INFRA_NAME" ] || { note "FAIL: could not read an infrastructure name out of the infra gate"; exit 2; }
n=$(read_const "$INFRA_GATE" 'len(scan([("f", "the run box for tonight is " + FORBIDDEN[1] + ", per the roster")]))') || n=
[ "$n" = "1" ] || { note "FAIL: the infra-gate fixture is not exactly one finding (got '${n}') -- its arm would prove nothing"; exit 2; }
LANE_WORD=$(read_const "$SUBJECT_GATE" 'sorted(lane_words(), key=len)[-1]') || LANE_WORD=
KIN_WORD=$(read_const "$SUBJECT_GATE" '_KIN[0]') || KIN_WORD=
[ -n "$LANE_WORD" ] || { note "FAIL: could not read a lane word out of the subject gate"; exit 2; }
[ -n "$KIN_WORD" ]  || { note "FAIL: could not read a family word out of the subject gate"; exit 2; }
for w in "$LANE_WORD" "$KIN_WORD"; do
  n=$(MSG="tidy the $w notes" read_const "$SUBJECT_GATE" 'len(subject_scan([("s", __import__("os").environ["MSG"], "subject")]))') || n=
  [ "$n" = "1" ] || { note "FAIL: a subject-gate fixture is not exactly one finding (got '${n}') -- its arm would prove nothing"; exit 2; }
done

# The fixture must actually be forbidden, or every RED arm below is vacuous.
gate_selftest() { # <gate file>: 0 when its self-test passes; else 1, and why
  # Started in $REPO: it reads `git ls-files`, so from any other directory it died there. What it said is printed, because a red whose
  #   reason is thrown away cannot be answered: its FAIL lines, or its last lines when it named none (a crash). A line the gate itself
  #   would refuse is withheld, and all of it is when the gate cannot be loaded to ask: a CI log on a public repository is public.
  _said=$(mktemp) || { note "FAIL: mktemp"; return 1; }
  if (cd "$REPO" && "$PY" "$1" --self-test) > "$_said" 2>&1; then rm -f -- "${_said:?}"; return 0; fi
  note "FAIL: the private-paths gate's own self-test does not pass; nothing here is readable. What it said:"
  "$PY" - "$PATHS_GATE" "$_said" <<'PYEOF'
import sys, types
with open(sys.argv[2], encoding="utf-8", errors="replace") as fh:
    said = [l for l in fh.read().splitlines() if l.strip()]
picked = [l for l in said if "FAIL" in l][:20] or said[-5:]
try:
    mod = types.ModuleType("_gate_under_proof")
    mod.__file__ = sys.argv[1]
    with open(sys.argv[1], encoding="utf-8") as fh:
        exec(compile(fh.read(), sys.argv[1], "exec"), mod.__dict__)
    refused = [bool(mod.scan([("x", l)])) for l in picked]
except BaseException as e:
    print("  | (withheld: the gate cannot be loaded to scan these lines: %s)" % type(e).__name__)
    sys.exit(0)
for l, r in zip(picked, refused):
    print("  | " + ("(a line withheld: it carries a shape this gate refuses)" if r else l[:400]))
if not picked:
    print("  | (it printed nothing)")
PYEOF
  rm -f -- "${_said:?}"
  return 1
}
gate_selftest "$PATHS_GATE" || exit 2

# ---- sandbox ----------------------------------------------------------------
SBX=$(mktemp -d) || { note "FAIL: mktemp -d"; exit 2; }
cleanup() {
  case "${SBX:-}" in
    /*/*) [ -d "$SBX" ] && rm -rf -- "$SBX" ;;
    *) note "refusing to remove '${SBX:-<empty>}'" ;;
  esac
}
trap cleanup EXIT

# ---- the prover's git environment --------------------------------------------
# git hands a hook GIT_* variables: every commit hook gets GIT_INDEX_FILE (an
# absolute path under `git commit -a` and in a linked worktree), and in a linked
# worktree GIT_DIR as well; any caller can export either. `git -C <sandbox>`
# does not override them: every init, config, commit and push below would act
# on THAT repository or index. So every GIT_* variable but the identity ones is
# dropped before the first git call, and the drop is proven on a victim: a
# scratch repository is planted in GIT_DIR and GIT_INDEX_FILE, the drop runs
# again, and the victim must be byte-identical at the verdict. The FIRST drop,
# which guards the victim's own build, is proven the same way: an OUTER
# repository, written by hand (no git call, so no guard of its own), is exported
# in GIT_DIR and GIT_INDEX_FILE before it and must be byte-identical at the
# verdict too (GIT_INDEX_FILE is exported only to shadow the caller's index).
# (This block is the same text in both provers.)
drop_git_env() {
  for _gv in $(env | LC_ALL=C sed -n 's/^\(GIT_[A-Za-z0-9_]*\)=.*/\1/p'); do
    case "$_gv" in
      GIT_AUTHOR_NAME|GIT_AUTHOR_EMAIL|GIT_AUTHOR_DATE) ;;
      GIT_COMMITTER_NAME|GIT_COMMITTER_EMAIL|GIT_COMMITTER_DATE) ;;
      *) unset "$_gv" ;;
    esac
  done
}
victim_sum() {
  (cd "$VICTIM" && find . -type f | LC_ALL=C sort | while IFS= read -r _vf; do
     printf '%s ' "$_vf"; cksum < "$_vf"; done) | cksum
}
OUTER="$SBX/outer"
mkdir -p "$OUTER/.git/objects" "$OUTER/.git/refs/heads" && printf 'ref: refs/heads/main\n' > "$OUTER/.git/HEAD" \
  || { note "FAIL: the OUTER repository could not be written, so the first drop is unproven"; exit 2; }
outer_sum() {
  (cd "$OUTER" && find . | LC_ALL=C sort | while IFS= read -r _of; do
     printf '%s ' "$_of"; if [ -f "$_of" ]; then cksum < "$_of"; else echo; fi; done) | cksum
}
OUTER_BEFORE=$(outer_sum)
GIT_DIR="$OUTER/.git"; GIT_INDEX_FILE="$OUTER/.git/index"
GIT_A_BYTE=$(printf '\377')       # no UTF-8: in such a locale sed stops at it on macOS, and what stood behind it stayed set
export GIT_DIR GIT_INDEX_FILE GIT_A_BYTE
drop_git_env
[ -z "${GIT_A_BYTE+x}${GIT_DIR+x}${GIT_INDEX_FILE+x}" ] || { note "FAIL: a GIT_ variable outlived the drop"; exit 2; }
VICTIM="$SBX/victim"
# gc.auto / maintenance.auto OFF: a commit otherwise starts `git maintenance run --auto --detach`, whose
# objects/maintenance.lock can outlive the commit and be read by VICTIM_BEFORE (a false victim red, 2026-12-04).
git init -q "$VICTIM" \
  && git -C "$VICTIM" -c user.name=victim -c user.email=victim@example.invalid -c commit.gpgsign=false \
       -c gc.auto=0 -c maintenance.auto=false \
       commit -q --allow-empty -m "the victim's only commit" \
  || { note "FAIL: the victim repository could not be built, so the prover's git environment is unproven"; exit 2; }
VICTIM_BEFORE=$(victim_sum)
GIT_DIR="$VICTIM/.git"; GIT_INDEX_FILE="$VICTIM/.git/index"
export GIT_DIR GIT_INDEX_FILE
drop_git_env

REMOTE="$SBX/remote.git"
W="$SBX/work"
git init -q --bare "$REMOTE"
mkdir -p "$W/.githooks" "$W/scripts"
git init -q "$W"
git -C "$W" symbolic-ref HEAD refs/heads/main
git -C "$W" config user.email prover@example.invalid
git -C "$W" config user.name  "pre-push prover"
git -C "$W" config commit.gpgsign false
git -C "$W" config core.autocrlf false
git -C "$W" config advice.pushUpdateRejected false
git -C "$W" remote add origin "$REMOTE"

# ONLY pre-push is installed. Installing commit-msg too would make the RED arms
# unbuildable: that hook refuses the very trailer this prover must commit.
cp "$HOOK" "$W/.githooks/pre-push"
cp "$HERE/gate_scan.py" "$W/.githooks/gate_scan.py"
chmod +x "$W/.githooks/pre-push"
cp "$PATHS_GATE" "$W/scripts/check_private_paths.py"
cp "$TRAILER_GATE" "$W/scripts/check_commit_trailers.py"
cp "$SUBJECT_GATE" "$W/scripts/check_pr_descriptions.py"
cp "$SUBJECT_BASELINE" "$W/scripts/subject_debt_baseline.tsv"
cp "$INFRA_GATE" "$W/scripts/check_infra_names.py"
git -C "$W" config core.hooksPath .githooks

commit_file() { # <path> <content> <message>
  printf '%s\n' "$2" > "$W/$1"
  git -C "$W" add -- "$1"
  git -C "$W" commit -q --no-verify -F - <<EOF
$3
EOF
}

OUT="$SBX/out.txt"
run_push() { # <expected-exit> <label> <push args...>
  want=$1; label=$2; shift 2
  git -C "$W" push "$@" > "$OUT" 2>&1
  rc=$?
  if [ "$rc" -eq "$want" ]; then
    printf '  ok   %-22s exit=%s (expected %s)\n' "$label" "$rc" "$want"
    return 0
  fi
  printf '  FAIL %-22s exit=%s expected=%s\n' "$label" "$rc" "$want"
  sed 's/^/         | /' "$OUT"
  fail=$((fail + 1))
  return 1
}

expect_out() { # <label> <fixed string>
  if grep -qF -- "$2" "$OUT"; then
    printf '       +   %s: output carries "%s"\n' "$1" "$2"
  else
    bad "$1: output does NOT carry \"$2\""
    sed 's/^/         | /' "$OUT"
  fi
}

gate_selftest_as() { # <stand-in gate> <expected rc> <label>: gate_selftest, called from / with its output kept
  ( cd / && gate_selftest "$1" ) > "$OUT" 2>&1; rc=$?
  if [ "$rc" -eq "$2" ]; then printf '  ok   %-22s rc=%s (expected %s)\n' "$3" "$rc" "$2"
  else bad "$3: rc=$rc expected=$2"; fi
}

remote_tip() { git -C "$REMOTE" rev-parse --verify --quiet "refs/heads/$1" 2>/dev/null; }

note "prove_pre_push: every arm states its expected exit BEFORE it runs"
note "  sandbox: $SBX (never the repository under test)"
note ""

# ── ARM 1 ── first push of a new ref whose delta reaches the ROOT commit.
note "ARM 1  clean first push (new ref, root commit in the delta)   expect 0"
commit_file seed.txt "a role-worded line: the helm minuted it in its own brief" "seed: the clean base"
run_push 0 green-first-push origin main
expect_out green-first-push "pre-push OK"
expect_out green-first-push "MESSAGE ARM ONLY"
GOOD=$(git -C "$W" rev-parse HEAD)

# ── ARM 2 ── ordinary push onto an existing ref: a TWO-DOT range, so the gate's
# FILE arm runs. This is the positive control for ARM 5, which needs it.
note "ARM 2  clean push onto an existing ref (two-dot range)        expect 0"
commit_file clean2.txt "docs/QUEUE.md is a public path and stays" "clean: an added line the ruling permits"
run_push 0 green-two-dot origin main
expect_out green-two-dot "pre-push OK"
expect_out green-two-dot "delta against the remote tip"
expect_out green-two-dot "added lines scanned"
GOOD=$(git -C "$W" rev-parse HEAD)

# ── ARM 3 ── a NEW branch off an existing one: the merge-base arm.
note "ARM 3  clean push of a brand-new branch (merge-base arm)      expect 0"
git -C "$W" checkout -q -b feature
commit_file feat.txt "another seat's bank carries the superseded value" "feature: role-wording only"
run_push 0 green-new-branch origin feature
expect_out green-new-branch "merge-base with refs/remotes/origin/"
git -C "$W" checkout -q main

# ── ARM 3b ── row 292 (kent's F4 on saltbench #533, the class): a TAG NAMED origin/main on a new branch's FIRST commit. The hook's
#   default_remote_branch's fallback loop named the bare "origin/main", so the tag outranked refs/remotes/origin/main, the merge-base was
#   that first commit, and the commit, carrying a private path, was never scanned (3b-loop: exit 0 at the base hook, the branch landed).
#   3b-symref, with origin/HEAD set, passed at the base too: `symbolic-ref --short` disambiguates against the tag and hands back
#   "remotes/origin/main" (measured, git 2.48.1), so that arm is a REGRESSION PIN for the symref path, not a member of the defect.
for mode in loop symref; do
  note "ARM 3b-$mode  a tag named origin/main on a new branch's first commit  expect 1"
  [ "$mode" = symref ] && git -C "$W" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
  git -C "$W" checkout -q -b "decoy-$mode"
  commit_file "leak3b-$mode.txt" "the record is at $PRIVATE_PATH" "decoy-$mode: the first commit"
  git -C "$W" tag origin/main
  commit_file "clean3b-$mode.txt" "nothing wrong with this line" "decoy-$mode: a clean second commit"
  run_push 1 "red-decoy-$mode" origin "decoy-$mode"
  expect_out "red-decoy-$mode" "private-record path"
  if [ -z "$(remote_tip "decoy-$mode")" ]; then
    printf '       +   red-decoy-%s: the branch did NOT reach the remote\n' "$mode"
  else
    bad "red-decoy-$mode: THE BRANCH REACHED THE REMOTE"
  fi
  git -C "$W" tag -d origin/main >/dev/null
  git -C "$W" checkout -q main
  git -C "$W" branch -q -D "decoy-$mode"
  [ "$mode" = symref ] && git -C "$W" symbolic-ref --delete refs/remotes/origin/HEAD
done

# ── ARM 4 ── a private-record path in a COMMIT MESSAGE.
note "ARM 4  private path in a commit MESSAGE                       expect 1"
BEFORE_TIP=$(remote_tip main)
commit_file ok4.txt "nothing wrong with this line" "see $PRIVATE_PATH for the note"
BADSHA=$(git -C "$W" rev-parse HEAD)
run_push 1 red-message-path origin main
expect_out red-message-path "private-record path"
expect_out red-message-path "PUSH REFUSED by .githooks/pre-push"
if [ "$(remote_tip main)" = "$BEFORE_TIP" ]; then
  printf '       +   red-message-path: the remote ref did NOT move\n'
else
  bad "red-message-path: THE REMOTE REF MOVED -- the refusal did not stop the objects"
fi
git -C "$W" reset -q --hard "$GOOD"

# ── ARM 5 ── the same path in a FILE the commit ADDS (the arm a message-only
#             check is structurally blind to).
note "ARM 5  private path in an ADDED FILE LINE                     expect 1"
commit_file leak5.txt "the record is at $PRIVATE_PATH" "docs: a clean message over a dirty line"
run_push 1 red-file-path origin main
expect_out red-file-path "private-record path"
if [ "$(remote_tip main)" = "$BEFORE_TIP" ]; then
  printf '       +   red-file-path: the remote ref did NOT move\n'
else
  bad "red-file-path: THE REMOTE REF MOVED"
fi
git -C "$W" reset -q --hard "$GOOD"

# What a commit can CARRY past the hook, shape by shape (a root commit, a line removed again, a line `git diff` does not print,
#   the five shapes of the trailer), is driven by scripts/push_shapes_test.py; this file drives ranges, tags and stale clones.
# ── ARM 6 ── a session trailer in a commit message. Built from the gate's own
#             key so it cannot drift, and committed --no-verify because the
#             commit-msg hook is deliberately not installed in the sandbox.
note "ARM 6  session trailer in a commit message                    expect 1"
printf 'x\n' > "$W/t6.txt"
git -C "$W" add -- t6.txt
git -C "$W" commit -q --no-verify -F - <<EOF
docs: a commit whose message carries the forbidden trailer

Co-Authored-By: somebody <nobody@example.invalid>
${TRAILER_KEY}: 0123456789abcdef
EOF
TRAILER_SHA=$(git -C "$W" rev-parse HEAD | cut -c1-10)
run_push 1 red-session-trailer origin main
expect_out red-session-trailer "finding(s) in the commit message(s)"
expect_out red-session-trailer "$TRAILER_SHA"
if [ "$(remote_tip main)" = "$BEFORE_TIP" ]; then
  printf '       +   red-session-trailer: the remote ref did NOT move\n'
else
  bad "red-session-trailer: THE REMOTE REF MOVED"
fi
git -C "$W" reset -q --hard "$GOOD"

# ── ARM 7 ── deleting a ref sends no objects and must be allowed.
note "ARM 7  deleting a remote ref (local sha all zeros)            expect 0"
run_push 0 delete-allowed origin --delete feature
expect_out delete-allowed "is being DELETED"

# ── ARM 8 ── THE MUTATION CONTROL. Every RED above is only evidence if the same
#             push SUCCEEDS once the hook is out of the way.
note "ARM 8  mutation control: the refused push, with --no-verify   expect 0"
git -C "$W" checkout -q -b mutation-control "$BADSHA"
run_push 0 mutation-control origin --no-verify mutation-control
if [ -n "$(remote_tip mutation-control)" ]; then
  printf '       +   mutation-control: the SAME commit lands once the hook is bypassed\n'
  printf '           => every refusal above was the hook'"'"'s, not an accident of the fixture\n'
else
  bad "mutation-control: the bypassed push did not land -- the RED arms prove nothing"
fi
git -C "$W" checkout -q main

# ── ARMS 9-11 ── the subject gate (desk QA). Each commit touches only a clean
#                file; each CONTROL shows the paths and trailer gates passing the
#                same range, so a refusal is the new arm's. The word must never
#                appear in the output, and no check below prints it.
older_arms_pass() { # <range>
  ( cd "$W" && "$PY" scripts/check_private_paths.py --range "$1" ) >/dev/null 2>&1 \
  && ( cd "$W" && "$PY" scripts/check_commit_trailers.py --range "$1" ) >/dev/null 2>&1
}
subject_arm() { # <arm-no> <label> <message> <class-line>
  note "ARM $1 $2   expect 1"
  BEFORE_TIP=$(remote_tip main)
  commit_file "s$1.txt" "nothing wrong with this line" "$3"
  SUBJ_SHA=$(git -C "$W" rev-parse HEAD | cut -c1-12)
  if older_arms_pass "$GOOD..HEAD"; then
    printf '       +   subject-arm-%s: CONTROL -- the paths and trailer gates pass this range\n' "$1"
  else
    bad "subject-arm-$1: an older gate already refuses this range, so the arm tests nothing new"
  fi
  run_push 1 "red-subject-arm-$1" origin main
  expect_out "red-subject-arm-$1" "the subject gate RED"
  expect_out "red-subject-arm-$1" "commit $SUBJ_SHA"
  expect_out "red-subject-arm-$1" "$4"
  if grep -qF -- "Traceback" "$OUT"; then bad "red-subject-arm-$1: a Traceback"; fi
  if grep -qF -- "$LANE_WORD" "$OUT"; then
    bad "red-subject-arm-$1: the output ECHOES the lane word (output withheld)"
  else
    printf '       +   red-subject-arm-%s: output does not echo the lane word\n' "$1"
  fi
  if [ "$(remote_tip main)" = "$BEFORE_TIP" ]; then
    printf '       +   red-subject-arm-%s: the remote ref did NOT move\n' "$1"
  else
    bad "red-subject-arm-$1: THE REMOTE REF MOVED"
    git -C "$REMOTE" update-ref refs/heads/main "$BEFORE_TIP"
  fi
  git -C "$W" reset -q --hard "$GOOD"
}
subject_arm 9 "a lane name in a SUBJECT only      " "tidy the $LANE_WORD notes

a clean body" "SUBJECT: an employer-lane or private project name"
subject_arm 10 "a family reference in a SUBJECT only" "ratified: the $KIN_WORD agreed

a clean body" "SUBJECT: a family reference"
subject_arm 11 "a lane name in a BODY only         " "docs: a clean subject

see the $LANE_WORD notes" "BODY: an employer-lane or private project name"

# ── ARM 12 ── a family word in the pushed BRANCH NAME, with clean commits (the
#              family word, never a lane word: the push output prints the name).
note "ARM 12 a family reference in the pushed BRANCH NAME          expect 1"
git -C "$W" checkout -q -b "tidy-$KIN_WORD"
commit_file s12.txt "nothing wrong with this line" "docs: a clean subject"
run_push 1 red-ref-name origin "tidy-$KIN_WORD"
expect_out red-ref-name "the pushed ref name carries a refused word"
expect_out red-ref-name "the ref name: a family reference"
if [ -z "$(remote_tip "tidy-$KIN_WORD")" ]; then
  printf '       +   red-ref-name: the branch did NOT reach the remote\n'
else
  bad "red-ref-name: THE BRANCH REACHED THE REMOTE"
fi
git -C "$W" checkout -q main
git -C "$W" branch -q -D "tidy-$KIN_WORD"

# ── ARM 13 ── FAIL CLOSED: with the subject gate absent, a clean push is
#              refused rather than waved through on two of three arms.
note "ARM 13 the subject gate is missing: a clean push is refused   expect 1"
mv "$W/scripts/check_pr_descriptions.py" "$SBX/check_pr_descriptions.py.hidden"
commit_file clean13.txt "nothing wrong with this line" "clean: nothing forbidden here"
run_push 1 fail-closed-no-subject-gate origin main
expect_out fail-closed-no-subject-gate "check_pr_descriptions.py is not in this working tree"
mv "$SBX/check_pr_descriptions.py.hidden" "$W/scripts/check_pr_descriptions.py"
git -C "$W" reset -q --hard "$GOOD"

note "ARM 14 an infrastructure name in an ADDED FILE LINE          expect 1"
BEFORE_TIP=$(remote_tip main)
commit_file infra14.txt "the run box for tonight is $INFRA_NAME, per the roster" "docs: a clean message over a line naming a host"
if older_arms_pass "$GOOD..HEAD" \
   && ( cd "$W" && "$PY" scripts/check_pr_descriptions.py --range "$GOOD..HEAD" ) >/dev/null 2>&1; then
  printf '       +   red-infra-name: CONTROL -- the paths, trailer and subject gates all pass this range\n'
else
  bad "red-infra-name: an older gate already refuses this range, so the arm tests nothing new"
fi
run_push 1 red-infra-name origin main
expect_out red-infra-name "the infra-names gate RED"
expect_out red-infra-name "an infrastructure name (account or host)"
if grep -qF -- "$INFRA_NAME" "$OUT"; then
  bad "red-infra-name: the output ECHOES the infrastructure name (the gate withholds matched text; the hook must too)"
else
  printf '       +   red-infra-name: output does not echo the infrastructure name\n'
fi
if [ "$(remote_tip main)" = "$BEFORE_TIP" ]; then
  printf '       +   red-infra-name: the remote ref did NOT move\n'
else
  bad "red-infra-name: THE REMOTE REF MOVED"
  git -C "$REMOTE" update-ref refs/heads/main "$BEFORE_TIP"
fi
git -C "$W" reset -q --hard "$GOOD"

note "ARM 15 the infra gate is missing: a clean push is refused     expect 1"
mv "$W/scripts/check_infra_names.py" "$SBX/check_infra_names.py.hidden"
commit_file clean15.txt "nothing wrong with this line" "clean: nothing forbidden here"
run_push 1 fail-closed-no-infra-gate origin main
expect_out fail-closed-no-infra-gate "check_infra_names.py is not in this working tree"
mv "$SBX/check_infra_names.py.hidden" "$W/scripts/check_infra_names.py"
git -C "$W" reset -q --hard "$GOOD"

# ── helpers the tag arms use, defined here because this prover predates them ───
expect_no_out() { # <label> <fixed string> [<what to call it in the receipt: REQUIRED when the string is a listed name>]
  _what=${3:-"\"$2\""}
  if grep -qF -- "$2" "$OUT"; then
    bad "$1: output carries $_what"
    sed 's/^/         | /' "$OUT"
  else
    printf '       +   %s: output does not carry %s\n' "$1" "$_what"
  fi
}
# the clone fetches after it: a remote taken back under a clone that has not fetched is ARM 23g's case, and is refused (row 336)
restore_remote() { git -C "$REMOTE" update-ref refs/heads/main "$GOOD"; git -C "$W" fetch -q origin; }
TRAILER_HOST=$(read_const "$TRAILER_GATE" '_HOST.replace(chr(92), "")') || TRAILER_HOST=
[ -n "$TRAILER_HOST" ] || { note "FAIL: could not read the trailer host out of the gate"; exit 2; }
SHAPE_2="see https://${TRAILER_HOST}/code/session_0123456789abcdef"
n=$(MSG="$SHAPE_2" read_const "$TRAILER_GATE" 'len(scan([("m", __import__("os").environ["MSG"])]))') || n=
[ "$n" = "1" ] || { note "FAIL: the session-URL shape is not exactly one gate finding (got '${n}') -- ARM 18 would prove nothing"; exit 2; }

# ── ARMS 17-21 ── A TAG WHOSE COMMIT ORIGIN ALREADY HAS (the helm's ask, 2026-10-15).
# An annotated tag on a commit that is already public adds no commit, so every
# range arm listed zero commits and the hook refused it. ARM 17 is the arm that was
# RED on the hook as it stood; 18-18c are the tag-OBJECT arms (the message is the
# only new content, so it is the only place a leak can ride); 19 and 20 are the
# arms that keep the exception from widening.
git -C "$REMOTE" update-ref refs/heads/main "$GOOD"
git -C "$W" reset -q --hard "$GOOD"
remote_tag() { git -C "$REMOTE" rev-parse --verify --quiet "refs/tags/$1" 2>/dev/null; }
tag_not_landed() { # <label> <tag>
  if [ -z "$(remote_tag "$2")" ]; then
    printf '       +   %s: the tag did NOT reach the remote\n' "$1"
  else
    bad "$1: THE TAG REACHED THE REMOTE"
  fi
}

note "ARM 17 clean annotated tag on an ALREADY-PUBLIC commit         expect 0"
git -C "$W" tag -a tag-public-ok -m "a submission tag: the tree a paper cites" "$GOOD"
run_push 0 green-public-tag origin refs/tags/tag-public-ok
expect_out green-public-tag "pre-push OK"
expect_out green-public-tag "already an ancestor of"
expect_out green-public-tag "annotated tag object scanned"
if [ -n "$(remote_tag tag-public-ok)" ]; then
  printf '       +   green-public-tag: the tag reached the remote\n'
else
  bad "green-public-tag: the tag did NOT reach the remote"
fi

note "ARM 17b clean LIGHTWEIGHT tag on an already-public commit      expect 0"
git -C "$W" tag tag-public-light "$GOOD"
run_push 0 green-public-light-tag origin refs/tags/tag-public-light
expect_out green-public-light-tag "LIGHTWEIGHT tag"

note "ARM 18  tag MESSAGE carries a session URL                      expect 1"
git -C "$W" tag -a tag-red-url -m "cut for review: $SHAPE_2" "$GOOD"
run_push 1 red-tag-url origin refs/tags/tag-red-url
expect_out red-tag-url "carries a forbidden shape (named above)"
expect_out red-tag-url "PUSH REFUSED by .githooks/pre-push"
tag_not_landed red-tag-url tag-red-url

note "ARM 18b tag MESSAGE carries a private-record path              expect 1"
git -C "$W" tag -a tag-red-path -m "see $PRIVATE_PATH" "$GOOD"
run_push 1 red-tag-path origin refs/tags/tag-red-path
expect_out red-tag-path "carries a forbidden shape (named above)"
tag_not_landed red-tag-path tag-red-path

# Only a repository that HAS an infrastructure-name gate has this arm: a prover that
# skipped it silently would read as covered, so the skip is said.
if [ -n "${INFRA_NAME:-}" ]; then
  note "ARM 18c tag MESSAGE carries an infrastructure name             expect 1"
  git -C "$W" tag -a tag-red-infra -m "built on $INFRA_NAME" "$GOOD"
  run_push 1 red-tag-infra origin refs/tags/tag-red-infra
  expect_out red-tag-infra "carries a forbidden shape (named above)"
  if grep -qF -- "$INFRA_NAME" "$OUT"; then bad "red-tag-infra: the refusal LEAKS the name"; fi
  tag_not_landed red-tag-infra tag-red-infra
else
  note "ARM 18c SKIPPED: this repository has no infrastructure-name gate (not covered)"
fi

note "ARM 18d the tag NAME carries a refused word                    expect 1"
git -C "$W" tag -a "tidy-$KIN_WORD" -m "a clean message" "$GOOD"
run_push 1 red-tag-name origin "refs/tags/tidy-$KIN_WORD"
expect_out red-tag-name "the pushed tag name carries a refused word"
tag_not_landed red-tag-name "tidy-$KIN_WORD"

# ARM 19 -- the exception must not widen: a tag on an UNPUSHED commit still scans
# that commit. The commit's file line carries the private path; the tag message is clean.
note "ARM 19  tag on an UNPUSHED commit with a dirty line           expect 1"
commit_file leak19.txt "the record is at $PRIVATE_PATH" "docs: a clean message over a dirty line"
git -C "$W" tag -a tag-unpushed-red -m "a clean message" HEAD
run_push 1 red-tag-unpushed origin refs/tags/tag-unpushed-red
expect_out red-tag-unpushed "private-record path"
tag_not_landed red-tag-unpushed tag-unpushed-red
git -C "$W" reset -q --hard "$GOOD"

note "ARM 19b the same shape, CLEAN: still scanned, still passes    expect 0"
commit_file clean19.txt "nothing wrong with this line" "clean: a commit the tag adds"
git -C "$W" tag -a tag-unpushed-ok -m "a clean message" HEAD
run_push 0 green-tag-unpushed origin refs/tags/tag-unpushed-ok
expect_out green-tag-unpushed "commit(s) scanned"
expect_no_out green-tag-unpushed "already an ancestor of"
git -C "$W" reset -q --hard "$GOOD"; restore_remote

# ARM 22 -- THE TAGGER HEADER IS MEASURED BY WHAT IT ADDS (found at the first real
# push, 2026-10-15): the owner's identity is the author and committer of every public
# commit, so a listed word in it tripped the infra-name scan of the tag object and
# the arm refused EVERY tag he makes. ARM 17's fixture carried no listed word and so
# never drove the property the gate keys on. Here the identity IS a listed word.
if [ -n "${INFRA_NAME:-}" ]; then
  note "ARM 22  tagger carries a listed word the tagged commit ALSO carries   expect 0"
  printf '%s\n' "a line by the named identity" > "$W/ident22.txt"
  git -C "$W" add -- ident22.txt
  GIT_AUTHOR_NAME="$INFRA_NAME" GIT_AUTHOR_EMAIL="id@example.invalid" \
  GIT_COMMITTER_NAME="$INFRA_NAME" GIT_COMMITTER_EMAIL="id@example.invalid" \
    git -C "$W" commit -q --no-verify -m "docs: a clean subject by a named identity"
  IDC=$(git -C "$W" rev-parse HEAD)
  git -C "$W" push -q --no-verify origin main 2>/dev/null
  GIT_COMMITTER_NAME="$INFRA_NAME" GIT_COMMITTER_EMAIL="id@example.invalid" \
    git -C "$W" tag -a tag-ident-ok -m "a clean message" "$IDC"
  run_push 0 green-tag-same-identity origin refs/tags/tag-ident-ok
  expect_out green-tag-same-identity "NOT scanned (already public)"
  expect_no_out green-tag-same-identity "$INFRA_NAME" "the listed name (name 1)"

  note "ARM 22b tagger carries a listed word the tagged commit does NOT   expect 1"
  GIT_COMMITTER_NAME="$INFRA_NAME" GIT_COMMITTER_EMAIL="id@example.invalid" \
    git -C "$W" tag -a tag-ident-red -m "a clean message" "$GOOD"
  run_push 1 red-tag-other-identity origin refs/tags/tag-ident-red
  expect_out red-tag-other-identity "an infrastructure name"
  if grep -qF -- "$INFRA_NAME" "$OUT"; then bad "red-tag-other-identity: the refusal LEAKS the name"; fi
  tag_not_landed red-tag-other-identity tag-ident-red
  git -C "$W" reset -q --hard "$GOOD"; restore_remote
else
  note "ARM 22/22b SKIPPED: this repository has no infrastructure-name gate (not covered)"
fi

# ARM 20 -- an EMPTY branch range is UNCHANGED by the tag branch. Measured on the
# hook as it stood (origin/master 553252d): remote tip == local tip does NOT refuse,
# it exits 0 and prints "adds NO commit that origin does not already have; nothing
# to scan" -- the receipt that says nothing was read. This arm pins that behaviour
# so the tag branch cannot silently turn it into a different verdict. git sends no
# ref line for an up-to-date ref, so the hook is driven directly with the line
# git would send.
# The two verdicts are the two hook generations that exist across the public repos
# (measured 2026-10-15): the generation that carries the ancestry guard on the remote
# tip (desk ML finding #6, ARM 3b) prints the receipt and exits 0; the older one
# refuses "scanned ZERO commits". Which one this repository's hook is, is read from
# the hook; the tag branch must leave EITHER unchanged.
if grep -qF 'merge-base --is-ancestor "$remote_sha"' "$HOOK"; then
  note "ARM 20  empty BRANCH range (tip == tip): receipt, unchanged   expect 0"
  want20=0
else
  note "ARM 20  empty BRANCH range (tip == tip): refused, unchanged   expect 1"
  want20=1
fi
printf 'refs/heads/main %s refs/heads/main %s\n' "$GOOD" "$GOOD" > "$SBX/ref-line.txt"
( cd "$W" && sh .githooks/pre-push origin "$REMOTE" < "$SBX/ref-line.txt" ) > "$OUT" 2>&1
rc=$?
if [ "$rc" -eq "$want20" ]; then
  printf '  ok   %-22s exit=%s (expected %s)\n' empty-branch-range-unchanged "$rc" "$want20"
else
  printf '  FAIL %-22s exit=%s expected=%s\n' empty-branch-range-unchanged "$rc" "$want20"
  sed 's/^/         | /' "$OUT"
  fail=$((fail + 1))
fi
if [ "$want20" -eq 0 ]; then
  expect_out empty-branch-range-unchanged "adds NO commit that origin does not already have; nothing to scan"
else
  expect_out empty-branch-range-unchanged "scanned ZERO commits"
fi
expect_no_out empty-branch-range-unchanged "already an ancestor of"

# ARM 21 -- MUTATION CONTROL for the tag arms: the refused tag lands with --no-verify,
# so ARM 18's refusal is the hook's and not git's.
note "ARM 21  mutation control: the refused tag, --no-verify        expect 0"
run_push 0 mutation-tag --no-verify origin refs/tags/tag-red-url
if [ -n "$(remote_tag tag-red-url)" ]; then
  printf '       +   mutation-tag: the tag landed once the hook was bypassed\n'
else
  bad "mutation-tag: the bypassed push did not land the tag"
fi

# ── ARM 23 ── row 298 (the pre-push twin of Scrub's row 280): a push that MERGES the default branch into an older branch. The
#   first arm scanned remote..local, which then holds the mainline's own commits; a line the mainline carries as accepted residue
#   (here a private path that reached main past this hook, as residue predating a gate does) refused a clean branch push. What the
#   push adds is what the branch adds over the default branch. 23b is its control: the next ordinary push keeps the remote tip.
note "ARM 23  an old branch merges main in; main holds residue        expect 0"
git -C "$W" checkout -q main
git -C "$W" checkout -q -b old23
commit_file feat23.txt "nothing wrong with this line" "old23: the branch's first commit"
run_push 0 green-23-first origin old23
git -C "$W" checkout -q main
commit_file residue23.txt "the record is at $PRIVATE_PATH" "main: a line the mainline carries as residue"
git -C "$W" push -q --no-verify origin main 2>/dev/null || bad "ARM 23 fixture: main's residue commit did not reach the remote"
git -C "$W" fetch -q origin
git -C "$W" checkout -q old23
git -C "$W" merge -q --no-edit main
run_push 0 green-23-merge-in origin old23
expect_out green-23-merge-in "pre-push OK"
expect_out green-23-merge-in "brought"
# the same merge-in read through refs/remotes/origin/HEAD: the default branch's FULL name is what the receipt gives
git -C "$W" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
git -C "$W" push -q --no-verify origin +old23~1:refs/heads/old23 2>/dev/null || bad "ARM 23 fixture: old23 did not go back one commit"
run_push 0 green-23-symref origin old23
expect_out green-23-symref "brought refs/remotes/origin/main in"
git -C "$W" symbolic-ref --delete refs/remotes/origin/HEAD
note "ARM 23b the next ordinary push on that branch (control)        expect 0"
commit_file feat23b.txt "another clean line" "old23: one more commit"
run_push 0 green-23b-next origin old23
expect_out green-23b-next "delta against the remote tip"
git -C "$W" checkout -q main
# ARM 23c -- a branch FAST-FORWARDED along main: its new tip IS on main, so every commit it gains is public already and nothing is scanned.
#   (The remote tip stayed the range before; 23e is the case that made that wrong.)
note "ARM 23c a branch fast-forwarded along main                    expect 0"
commit_file main23c1.txt "a clean mainline line" "main: clean 1"
run_push 0 green-23c-main1 origin main
git -C "$W" branch ff23 main
run_push 0 green-23c-new origin ff23
git -C "$W" branch ff23e main
run_push 0 green-23e-new origin ff23e
commit_file main23c2.txt "another clean mainline line" "main: clean 2"
run_push 0 green-23c-main2 origin main
git -C "$W" fetch -q origin
git -C "$W" branch -f ff23 main
run_push 0 green-23c-ff origin ff23
expect_out green-23c-ff "adds NO commit that origin does not already have"
# ARM 23e -- the same fast-forward over a mainline commit that carries residue (a first reader of x86lean #290): remote..local held that commit and
#   refused a push that publishes nothing, while a NEW branch at the same commit passed.
note "ARM 23e a branch fast-forwarded over main's residue            expect 0"
commit_file residue23e.txt "the record is at $PRIVATE_PATH" "main: more residue"
git -C "$W" push -q --no-verify origin main 2>/dev/null || bad "ARM 23e fixture: main's residue commit did not reach the remote"
git -C "$W" fetch -q origin
git -C "$W" branch -f ff23e main
run_push 0 green-23e-ff origin ff23e
expect_out green-23e-ff "adds NO commit that origin does not already have"
[ "$(remote_tip ff23e)" = "$(git -C "$W" rev-parse main)" ] && printf '       +   green-23e-ff: the remote ref moved to main\n' || bad "green-23e-ff: the remote ref did not move"
# ARM 23f -- the same fast-forward with ONE commit of the branch's own on top, which leaks: read, and refused.
note "ARM 23f fast-forwarded over residue, then a leak of its own    expect 1"
git -C "$W" checkout -q ff23e
commit_file main23f.txt "a clean line of the branch's own" "ff23e: clean"
commit_file leak23f.txt "the record is at $PRIVATE_PATH" "ff23e: a leak of its own"
TIP23F=$(remote_tip ff23e)
run_push 1 red-23f-own-leak origin ff23e
expect_out red-23f-own-leak "leak23f.txt"
[ "$(remote_tip ff23e)" = "$TIP23F" ] && printf '       +   red-23f-own-leak: the remote ref did not move\n' || bad "red-23f-own-leak: THE REMOTE REF MOVED"
git -C "$W" checkout -q main
# ARM 23g -- the remote's DEFAULT branch was taken back past a leaking commit (a purge) and this clone has not fetched since: its
#   refs/remotes/origin/main still holds the commit. A push of main would publish it again. It was read until row 336; now origin is asked first.
note "ARM 23g the remote's main was rewound; a stale clone pushes it  expect 1"
MAIN23G=$(git -C "$W" rev-parse main)
git --git-dir="$REMOTE" update-ref refs/heads/main "$(git -C "$W" rev-parse main~1)"
[ "$(git -C "$W" rev-parse refs/remotes/origin/main)" = "$MAIN23G" ] || bad "ARM 23g fixture: the tracking ref is not stale"
run_push 1 red-23g-rewound origin main
expect_out red-23g-rewound "is not what this clone last fetched"
# ARM 23o -- the same stale clone fast-forwards ANOTHER branch onto the removed commit (a first reader of x86lean #290): "public already" was this
#   clone's stale copy speaking. Refused as 23g is.
note "ARM 23o the same clone fast-forwards another branch onto it      expect 1"
TIP23O=$(remote_tip ff23)
run_push 1 red-23o-stale-ff origin main:refs/heads/ff23
expect_out red-23o-stale-ff "is not what this clone last fetched"
[ "$(remote_tip ff23)" = "$TIP23O" ] || bad "red-23o-stale-ff: THE PURGED COMMIT IS BACK ON THE REMOTE"
# ARM 23y -- the plainest way in, no force and no other branch (a first reader of x86lean #290, on the port of #553): the remote's main was only taken
#   back, so a clean commit on this clone's main is a fast-forward of it, and the merge-in reading (ARM 23) took the removed commit for the mainline's own.
note "ARM 23y the same clone pushes main with one clean commit on it    expect 1"
commit_file clean23y.txt "nothing wrong with this line" "main: a clean commit over the purged one"
run_push 1 red-23y-plain-push origin main
expect_out red-23y-plain-push "is not what this clone last fetched"
[ "$(remote_tip main)" = "$(git -C "$W" rev-parse main~2)" ] || bad "red-23y-plain-push: THE PURGED COMMIT IS BACK ON THE REMOTE"
git -C "$W" reset -q --hard main~1
git --git-dir="$REMOTE" update-ref refs/heads/main "$MAIN23G"
# ARM 23j to 23n (a first reader of #553). A purge does not take the branch back, it REWRITES it: the remote's tip is then no ancestor of this
#   clone's main, and the push went the other way through the hook, where a stale refs/remotes/origin/main made the leak read as public (23j).
#   What such a push would bring back cannot be read before a fetch, so it is refused. After one it is read (23k), and a clean forced push
#   from a clone that has fetched is let through (23l). A default branch that is GONE from the remote is the same case (23m). Any other branch is
#   judged against the default branch, whatever its own remote tip is (23n).
note "ARM 23j the remote's main was REWRITTEN; a stale clone forces it   expect 1"
NEW23J=$(git --git-dir="$REMOTE" -c user.name=t -c user.email=t@example.invalid commit-tree "main~1^{tree}" -p main~1 -m "main: the residue commit rewritten") || NEW23J=
[ -n "$NEW23J" ] && git --git-dir="$REMOTE" update-ref refs/heads/main "$NEW23J" || bad "ARM 23j fixture: the remote's main was not rewritten"
if git -C "$W" cat-file -e "$NEW23J" 2>/dev/null || [ "$(git -C "$W" rev-parse refs/remotes/origin/main)" != "$MAIN23G" ]; then bad "ARM 23j fixture: the clone is not stale"; fi
run_push 1 red-23j-rewritten -f origin main
expect_out red-23j-rewritten "is not what this clone last fetched"
[ "$(remote_tip main)" = "$NEW23J" ] && printf '       +   red-23j-rewritten: the remote ref did not move\n' || bad "red-23j-rewritten: THE PURGED COMMIT IS BACK ON THE REMOTE"
# ARM 23p to 23t (row 336; a first reader of #553 named 23r and 23s, its own LIMIT 23p and 23q): the same stale clone, by every other way in.
#   Each case had its own exit through the hook, and each exit trusted this clone's copy of origin's refs. A deletion publishes nothing (23t).
note "ARM 23p the purged commit as a NEW branch                         expect 1"
run_push 1 red-23p-new-branch origin main:refs/heads/new23p
expect_out red-23p-new-branch "is not what this clone last fetched"
[ -z "$(remote_tip new23p)" ] || bad "red-23p-new-branch: THE PURGED COMMIT IS BACK ON THE REMOTE"
note "ARM 23q the purged commit under a tag, light and annotated        expect 1"
git -C "$W" tag light23q main; git -C "$W" tag -a -m "a clean note" note23q main
for t in light23q note23q; do
  run_push 1 "red-23q-$t" origin "refs/tags/$t"
  expect_out "red-23q-$t" "is not what this clone last fetched"
  git -C "$REMOTE" rev-parse --verify --quiet "refs/tags/$t" >/dev/null && bad "red-23q-$t: THE PURGED COMMIT IS BACK ON THE REMOTE"
  git -C "$W" tag -d "$t" >/dev/null
done
note "ARM 23r an old branch moved over it, one clean commit on top      expect 1"
git --git-dir="$REMOTE" update-ref refs/heads/old23r main~1
git -C "$W" checkout -q -b top23r main
commit_file top23r.txt "nothing wrong with this line" "top23r: a clean commit over the purged one"
run_push 1 red-23r-on-top origin top23r:refs/heads/old23r
expect_out red-23r-on-top "is not what this clone last fetched"
[ "$(remote_tip old23r)" = "$(git -C "$W" rev-parse main~1)" ] || bad "red-23r-on-top: THE PURGED COMMIT IS BACK ON THE REMOTE"
git -C "$W" checkout -q main
note "ARM 23s main forced to origin BY ITS URL                          expect 1"
run_push 1 red-23s-by-url -f "$REMOTE" main
expect_out red-23s-by-url "is not what this clone last fetched"
[ "$(remote_tip main)" = "$NEW23J" ] || bad "red-23s-by-url: THE PURGED COMMIT IS BACK ON THE REMOTE"
note "ARM 23t a DELETION from the same clone (control)                  expect 0"
run_push 0 green-23t-delete origin :refs/heads/old23r
[ -z "$(remote_tip old23r)" ] || bad "green-23t-delete: the branch is still there"
note "ARM 23k the same push after a fetch: it is read                   expect 1"
git -C "$W" fetch -q origin
run_push 1 red-23k-fetched -f origin main
expect_out red-23k-fetched "residue23e.txt"
note "ARM 23l a forced rewind of main from a clone that has fetched     expect 0"
run_push 0 green-23l-rewind -f origin "$NEW23J~1:refs/heads/main"
[ "$(remote_tip main)" = "$(git -C "$W" rev-parse "$NEW23J~1")" ] || bad "green-23l-rewind: the remote ref did not move"
git --git-dir="$REMOTE" update-ref refs/heads/main "$MAIN23G"
git -C "$W" fetch -q origin
note "ARM 23m main is GONE from the remote; a stale clone pushes it     expect 1"
git --git-dir="$REMOTE" update-ref -d refs/heads/main
[ "$(git -C "$W" rev-parse refs/remotes/origin/main)" = "$MAIN23G" ] || bad "ARM 23m fixture: the clone is not stale"
run_push 1 red-23m-gone origin main
expect_out red-23m-gone "is not what this clone last fetched"
[ -z "$(remote_tip main)" ] || bad "red-23m-gone: THE BRANCH IS BACK ON THE REMOTE"
git --git-dir="$REMOTE" update-ref refs/heads/main "$MAIN23G"
note "ARM 23n another branch, amended and forced (control)              expect 0"
git -C "$W" checkout -q -b amend23 main
commit_file feat23n.txt "nothing wrong with this line" "amend23: first wording"
git -C "$W" push -q --no-verify origin amend23 2>/dev/null || bad "ARM 23n fixture: amend23 did not reach the remote"
git -C "$W" commit -q --no-verify --amend -m "amend23: second wording"
run_push 0 green-23n-amended -f origin amend23
expect_out green-23n-amended "1 commit(s) scanned"
git -C "$W" checkout -q main
# ARM 23u -- somebody else pushed to main since this clone fetched: MOVED ON, not rewritten. A clean push goes through, and the look at origin leaves
#   no trace: refs/remotes/origin/main stays (a --force-with-lease means what it meant) and FETCH_HEAD is not written.
note "ARM 23u main moved on at origin, this clone has not fetched        expect 0"
ON23U=$(git --git-dir="$REMOTE" -c user.name=t -c user.email=t@example.invalid commit-tree "main^{tree}" -p main -m "main: somebody else's commit") || ON23U=
[ -n "$ON23U" ] && git --git-dir="$REMOTE" update-ref refs/heads/main "$ON23U" || bad "ARM 23u fixture: main did not move on"
git -C "$W" cat-file -e "$ON23U" 2>/dev/null && bad "ARM 23u fixture: the clone has the new commit already"
git -C "$W" checkout -q -b on23u main
commit_file on23u.txt "nothing wrong with this line" "on23u: a clean commit"
FH23U=$(git -C "$W" rev-parse --git-path FETCH_HEAD); FH23U=$(cd "$W" && cksum "$FH23U" 2>&1)
run_push 0 green-23u-moved-on origin on23u
expect_out green-23u-moved-on "1 commit(s) scanned"
[ "$(git -C "$W" rev-parse refs/remotes/origin/main)" = "$MAIN23G" ] || bad "green-23u-moved-on: the hook MOVED refs/remotes/origin/main"
[ "$(cd "$W" && cksum "$(git rev-parse --git-path FETCH_HEAD)" 2>&1)" = "$FH23U" ] || bad "green-23u-moved-on: the hook wrote FETCH_HEAD"
git -C "$W" checkout -q main
git --git-dir="$REMOTE" update-ref refs/heads/main "$MAIN23G"
# ARM 23v, 23w -- a leak was removed from ANOTHER branch of origin, and this clone still has the old copy of it: under a tag (23v), and on a line of
#   history that never met main (23w), "a branch of origin has it" was that copy speaking.
# 23vc is their control: a commit that ANOTHER branch of origin does have now is public, also when origin has a tip this clone has never seen.
note "ARM 23vc a tag on a commit that another branch of origin has (control) expect 0"
git --git-dir="$REMOTE" update-ref refs/heads/theirs23v "$ON23U"; git -C "$W" tag light23vc on23u
git --git-dir="$REMOTE" update-ref refs/heads/theirs23v "$(git --git-dir="$REMOTE" -c user.name=t -c user.email=t@example.invalid commit-tree "main^{tree}" -p "$ON23U" -m "theirs23v: never fetched here")"
git -C "$W" cat-file -e "$(remote_tip theirs23v)" 2>/dev/null && bad "ARM 23vc fixture: the clone has that commit"
run_push 0 green-23vc-tag origin refs/tags/light23vc
expect_out green-23vc-tag "is already on a branch of origin (public)"
note "ARM 23v a commit removed from another branch, under a tag          expect 1"
git -C "$W" checkout -q -b gone23v main
commit_file leak23v.txt "the record is at $PRIVATE_PATH" "gone23v: a leak"
git -C "$W" push -q --no-verify origin gone23v 2>/dev/null || bad "ARM 23v fixture: gone23v did not reach the remote"
git --git-dir="$REMOTE" update-ref refs/heads/gone23v main
[ "$(git -C "$W" rev-parse refs/remotes/origin/gone23v)" = "$(git -C "$W" rev-parse gone23v)" ] || bad "ARM 23v fixture: the tracking ref is not stale"
git -C "$W" tag light23v gone23v
run_push 1 red-23v-other-branch origin refs/tags/light23v
expect_out red-23v-other-branch "leak23v.txt"
note "ARM 23w the same on a history that never met main                  expect 1"
git -C "$W" checkout -q --orphan orph23w; git -C "$W" commit -q --no-verify -m "orph23w: a root"
commit_file leak23w.txt "the record is at $PRIVATE_PATH" "orph23w: a leak"
git -C "$W" push -q --no-verify origin orph23w 2>/dev/null || bad "ARM 23w fixture: orph23w did not reach the remote"
git --git-dir="$REMOTE" update-ref refs/heads/orph23w "$(git -C "$W" rev-parse orph23w~1)"
run_push 1 red-23w-orphan origin orph23w:refs/heads/orph23w-again
expect_out red-23w-orphan "leak23w.txt"
git -C "$W" checkout -q main
# ARM 23x -- origin cannot be asked. A push to ANOTHER remote goes on by this clone's copy, and its receipt says so.
note "ARM 23x origin is out of reach, the push goes elsewhere (control)  expect 0"
git init -q --bare "$SBX/second23x.git"; git -C "$W" remote set-url origin "$SBX/nowhere23x.git"
run_push 0 green-23x-elsewhere "$SBX/second23x.git" main
expect_out green-23x-elsewhere "origin could not be asked"
run_push 0 green-23x-tag "$SBX/second23x.git" refs/tags/light23vc
expect_out green-23x-tag "is already on a branch of origin (public)"
#   The push to origin itself is refused then. git asks the remote before it runs the hook, so the hook is driven directly here.
printf 'refs/heads/main %s refs/heads/main %s\n' "$(git -C "$W" rev-parse main)" "$(git -C "$W" rev-parse main~1)" > "$SBX/ref-line.txt"
( cd "$W" && sh .githooks/pre-push origin "$SBX/nowhere23x.git" < "$SBX/ref-line.txt" ) > "$OUT" 2>&1; rc=$?
[ "$rc" = 1 ] && printf '  ok   %-22s exit=1 (expected 1)\n' red-23x-origin || bad "red-23x-origin: exit=$rc expected=1"
expect_out red-23x-origin "origin could not be asked"
git -C "$W" remote set-url origin "$REMOTE"
# ARM 23h -- the fast-forward of a branch whose NAME carries a refused word: nothing is scanned, and the name is still asked.
note "ARM 23h a fast-forward under a refused branch name            expect 1"
git -C "$W" push -q --no-verify origin "main~2:refs/heads/ff-$KIN_WORD" 2>/dev/null || bad "ARM 23h fixture: the branch did not reach the remote"
TIP23H=$(remote_tip "ff-$KIN_WORD")
run_push 1 red-23h-refname origin "main:refs/heads/ff-$KIN_WORD"
expect_out red-23h-refname "the pushed ref name carries a refused word"
[ "$(remote_tip "ff-$KIN_WORD")" = "$TIP23H" ] || bad "red-23h-refname: THE REMOTE REF MOVED"
git --git-dir="$REMOTE" update-ref -d "refs/heads/ff-$KIN_WORD"
git -C "$W" fetch -q --prune origin
# ARM 23d -- a TAG NAMED origin/main on the push's first new commit, which carries a private path: the merge-in test reads the
#   default branch by its full name (default_remote_branch), so the tag cannot make the range start after the leak.
note "ARM 23d a tag named origin/main on a pushed commit that leaks  expect 1"
git -C "$W" checkout -q ff23
commit_file leak23d.txt "the record is at $PRIVATE_PATH" "ff23: the first new commit"
git -C "$W" tag origin/main
commit_file clean23d.txt "nothing wrong with this line" "ff23: a clean second commit"
TIP23D=$(remote_tip ff23)
run_push 1 red-23d-decoy origin ff23
expect_out red-23d-decoy "private-record path"
[ "$(remote_tip ff23)" = "$TIP23D" ] && printf '       +   red-23d-decoy: the remote ref did not move\n' || bad "red-23d-decoy: THE REMOTE REF MOVED"
git -C "$W" tag -d origin/main >/dev/null
git -C "$W" checkout -q main

# ── ARM 24 ── row 300 (kent's LOW on #534): the fallback loop's SECOND name, refs/remotes/origin/master, which no arm drove
#   (dropping it left every arm green). A remote whose default branch is master: the clone has no origin/HEAD and no
#   refs/remotes/origin/main, so default_remote_branch must reach refs/remotes/origin/master. Without it a new branch takes the
#   parent-of-oldest arm (24-new's log line) and a merge-in push scans the mainline's residue (24-merge-in refused).
#   ⛔ git 2.48's fetch CREATES refs/remotes/origin/HEAD once the remote's HEAD resolves (remote.<name>.followRemoteHEAD, default
#   "create"; this sandbox's bare remote's HEAD is master), and the hook then takes master by its symref arm and never reaches the loop:
#   the first build of this arm passed with master dropped from the loop (measured). So origin/HEAD is removed after every fetch
#   here and its absence asserted before each push, then put back as it was.
nohead24() {
  git -C "$W" symbolic-ref --delete refs/remotes/origin/HEAD 2>/dev/null
  git -C "$W" symbolic-ref -q refs/remotes/origin/HEAD >/dev/null 2>&1 && bad "ARM 24 fixture: origin/HEAD is still set, so the loop is not reached"
  return 0
}
note "ARM 23i  origin/HEAD names a branch that is gone: main is found  expect 0"
git -C "$W" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/gone
git -C "$W" checkout -q -b dangle23 main
commit_file feat23i.txt "nothing wrong with this line" "dangle23: the branch's first commit"
run_push 0 green-23i-dangling origin dangle23
expect_out green-23i-dangling "merge-base with refs/remotes/origin/main"
git -C "$W" symbolic-ref --delete refs/remotes/origin/HEAD
git -C "$W" checkout -q main

note "ARM 24  a master-default remote: a new branch, then a merge-in  expect 0"
SAVEDHEADMM=$(git -C "$W" symbolic-ref -q refs/remotes/origin/HEAD 2>/dev/null) || SAVEDHEADMM=
SAVEDMM=$(git -C "$W" rev-parse refs/remotes/origin/main)
git -C "$W" push -q --no-verify origin main:master 2>/dev/null || bad "ARM 24 fixture: master did not reach the remote"
git -C "$W" fetch -q origin master:refs/remotes/origin/master
git -C "$W" update-ref -d refs/remotes/origin/main
git -C "$W" checkout -q -b oldmm refs/remotes/origin/master
commit_file featmm.txt "nothing wrong with this line" "oldmm: the branch's first commit"
nohead24
run_push 0 green-24-new origin oldmm
expect_out green-24-new "merge-base with refs/remotes/origin/master"
git -C "$W" checkout -q -b mastermm refs/remotes/origin/master
commit_file residuemm.txt "the record is at $PRIVATE_PATH" "master: a line the mainline carries as residue"
git -C "$W" push -q --no-verify origin mastermm:master 2>/dev/null || bad "ARM 24 fixture: master's residue commit did not reach the remote"
git -C "$W" fetch -q origin master:refs/remotes/origin/master
git -C "$W" checkout -q oldmm
git -C "$W" merge -q --no-edit refs/remotes/origin/master
nohead24
run_push 0 green-24-merge-in origin oldmm
expect_out green-24-merge-in "brought refs/remotes/origin/master in"
git -C "$W" checkout -q main
git -C "$W" branch -q -D oldmm mastermm
git -C "$W" push -q --no-verify origin :master :oldmm 2>/dev/null
git -C "$W" update-ref -d refs/remotes/origin/master
git -C "$W" update-ref refs/remotes/origin/main "$SAVEDMM"
nohead24
[ -n "$SAVEDHEADMM" ] && git -C "$W" symbolic-ref refs/remotes/origin/HEAD "$SAVEDHEADMM"
[ -z "$(git -C "$W" for-each-ref refs/remotes/origin/master)" ] && [ "$(git -C "$W" rev-parse refs/remotes/origin/main)" = "$SAVEDMM" ] \
  || bad "ARM 24: the sandbox was not restored (refs/remotes/origin/main back, master gone)"

# ── ARM 25 ── #541: THE TAG OBJECT IS READ ON EVERY TAG PUSH. The scan ran only for a NEW tag whose commit was already public.
#   A tag moved along main was refused for scanning zero commits (25, kent's LOW), and a new tag on an unpushed commit had its commits
#   read and its own message not: a private path in that message was pushed with an OK (25c). 19b is 25c's clean control.
note "ARM 25  an annotated tag moved forward to a public commit      expect 0"
git -C "$W" tag -a tag-moved -m "a clean message" "$GOOD"
run_push 0 green-25-first origin refs/tags/tag-moved
git -C "$W" tag -f -a tag-moved -m "a clean message, moved" refs/remotes/origin/main >/dev/null
run_push 0 green-25-moved -f origin refs/tags/tag-moved
expect_out green-25-moved "annotated tag object scanned"
[ "$(remote_tag tag-moved)" = "$(git -C "$W" rev-parse refs/tags/tag-moved)" ] || bad "green-25-moved: the tag did NOT move on the remote"
note "ARM 25b the moved tag's MESSAGE carries a private-record path  expect 1"
TAG25=$(remote_tag tag-moved)
git -C "$W" tag -f -a tag-moved -m "see $PRIVATE_PATH" "$GOOD" >/dev/null
run_push 1 red-25b-moved -f origin refs/tags/tag-moved
expect_out red-25b-moved "carries a forbidden shape (named above)"
[ "$(remote_tag tag-moved)" = "$TAG25" ] || bad "red-25b-moved: THE TAG MOVED ON THE REMOTE"
note "ARM 25c a NEW tag on an UNPUSHED clean commit, dirty MESSAGE   expect 1"
git -C "$W" checkout -q -b b25c "$GOOD"
commit_file clean25c.txt "nothing wrong with this line" "b25c: a clean commit only the tag adds"
git -C "$W" tag -a tag-25c -m "see $PRIVATE_PATH" HEAD
run_push 1 red-25c-new origin refs/tags/tag-25c
expect_out red-25c-new "carries a forbidden shape (named above)"
tag_not_landed red-25c-new tag-25c
note "ARM 25d a tag on a BLOB: no arm can read it                    expect 1"
printf 'the record is at %s\n' "$PRIVATE_PATH" > "$SBX/blob25d.txt"
git -C "$W" tag tag-25d "$(git -C "$W" hash-object -w "$SBX/blob25d.txt")"
run_push 1 red-25d-blob origin refs/tags/tag-25d
expect_out red-25d-blob "does not lead to a commit"
tag_not_landed red-25d-blob tag-25d
note "ARM 25e the tag-object scan cannot run                         expect 1"
cp "$W/.githooks/gate_scan.py" "$SBX/gate_scan.kept"
printf 'import sys\nsys.exit(2)\n' > "$W/.githooks/gate_scan.py"
git -C "$W" tag -a tag-25e -m "a clean message" "$GOOD"
run_push 1 red-25e-noscan origin refs/tags/tag-25e
expect_out red-25e-noscan "the tag-object scan could NOT RUN"
tag_not_landed red-25e-noscan tag-25e
cp "$SBX/gate_scan.kept" "$W/.githooks/gate_scan.py"
git -C "$W" checkout -q main

# ARM 25f to 25h -- #541: WHAT DECIDES IS THE OBJECT, NOT ONLY THE REF'S NAME. The tag arm asked for a name under refs/tags/. A tag
#   object pushed to any other ref had its commits read and its message not (25f), a blob there read "nothing to scan" (25g), and a clean
#   tag object there on a public commit was refused for scanning zero commits (25h).
note "ARM 25f a tag OBJECT to a ref outside refs/tags/, dirty        expect 1"
git -C "$W" checkout -q -b b25f "$GOOD"
commit_file clean25f.txt "nothing wrong with this line" "b25f: a clean commit only the tag adds"
git -C "$W" tag -a tag-25f -m "see $PRIVATE_PATH" HEAD
run_push 1 red-25f-other origin refs/tags/tag-25f:refs/other/tag-25f
expect_out red-25f-other "carries a forbidden shape (named above)"
note "ARM 25g a BLOB to a ref outside refs/tags/                     expect 1"
run_push 1 red-25g-blob origin refs/tags/tag-25d:refs/other/blob-25g
expect_out red-25g-blob "does not lead to a commit"
note "ARM 25h a clean tag OBJECT there, on a public commit           expect 0"
git -C "$W" tag -a tag-25h -m "a clean message" "$GOOD"
run_push 0 green-25h-other origin refs/tags/tag-25h:refs/other/tag-25h
expect_out green-25h-other "annotated tag object scanned"
[ "$(git -C "$REMOTE" for-each-ref --format='%(refname)' refs/other)" = refs/other/tag-25h ] || bad "red-25f/g: a refused object reached refs/other on the remote"
git -C "$W" checkout -q main

# ARM 25i to 25m (a non-author's read of #541). The ref's NAME was asked only on the way to a scan, so a branch on a commit that main already has
#   was never asked (25j; 25i holds the same question for a tag). A tag re-annotated on a commit that a branch of origin holds was refused for scanning zero commits (25k).
#   A message line that starts with "object " was read as a second header (25l), and a byte that is not UTF-8 ended the scan in a traceback (25m).
git -C "$W" checkout -q -b side25 "$GOOD"
commit_file side25.txt "nothing wrong with this line" "side25: a commit origin holds on this branch only"
git -C "$W" push -q --no-verify origin side25 2>/dev/null || bad "ARM 25i fixture: side25 did not reach the remote"
git -C "$W" fetch -q origin
SIDE25=$(git -C "$W" rev-parse HEAD)
note "ARM 25i a refused word in the NAME of a tag that adds no commit  expect 1"
git -C "$W" tag -a "neat-$KIN_WORD" -m "a clean message" "$SIDE25"
run_push 1 red-25i-tagname origin "refs/tags/neat-$KIN_WORD"
expect_out red-25i-tagname "the pushed tag name carries a refused word"
tag_not_landed red-25i-tagname "neat-$KIN_WORD"
note "ARM 25j the same word in a BRANCH name, no new commit            expect 1"
run_push 1 red-25j-refname origin "$GOOD:refs/heads/neat-$KIN_WORD"
expect_out red-25j-refname "the pushed ref name carries a refused word"
[ -z "$(remote_tip "neat-$KIN_WORD")" ] || bad "red-25j-refname: THE BRANCH REACHED THE REMOTE"
note "ARM 25k a clean tag re-annotated on that commit                  expect 0"
git -C "$W" tag -a tag-25k -m "a clean message" "$SIDE25"
run_push 0 green-25k-first origin refs/tags/tag-25k
git -C "$W" tag -f -a tag-25k -m "a clean message, again" "$SIDE25" >/dev/null
run_push 0 green-25k-again -f origin refs/tags/tag-25k
expect_out green-25k-again "is already on a branch of origin (public)"
note "ARM 25l a clean message with a line that starts 'object '         expect 0"
git -C "$W" tag -a tag-25l -m "a clean message
object lessons, none of them a header" "$GOOD"
run_push 0 green-25l-object origin refs/tags/tag-25l
note "ARM 25m a byte that is not UTF-8: clean, then beside a path       expect 0, then 1"
printf 'caf\351, a clean message\n' > "$SBX/latin1.txt"
git -C "$W" tag -a tag-25m -F "$SBX/latin1.txt" "$GOOD"
run_push 0 green-25m-latin1 origin refs/tags/tag-25m
printf 'caf\351, see %s\n' "$PRIVATE_PATH" > "$SBX/latin1.txt"
git -C "$W" tag -f -a tag-25m -F "$SBX/latin1.txt" "$GOOD" >/dev/null
run_push 1 red-25m-latin1 -f origin refs/tags/tag-25m
expect_out red-25m-latin1 "private-record"
git -C "$W" checkout -q main

# ARM 25n to 25p (a first reader of #541). An annotated tag carries its name INSIDE the object as well, and only the ref's name was asked (25n). A tag
#   re-annotated on a commit that origin holds under that same tag alone was refused for scanning zero commits (25o). The infra gate's path was
#   split at a space, so no annotated tag could be pushed from a directory with one in its name (25p).
note "ARM 25n a refused word in the tag's own name, under a clean ref     expect 1"
git -C "$W" tag -a "tidy-$KIN_WORD" -m "a clean message" "$GOOD"
run_push 1 red-25n-inner origin "refs/tags/tidy-$KIN_WORD:refs/tags/tag-25n"
expect_out red-25n-inner "carries a forbidden shape (named above)"
tag_not_landed red-25n-inner tag-25n
note "ARM 25o a tag re-annotated on a commit only that tag holds          expect 0"
git -C "$W" checkout -q -b b25o "$GOOD"
commit_file clean25o.txt "nothing wrong with this line" "b25o: a clean commit only the tag adds"
git -C "$W" tag -a tag-25o -m "a clean message" HEAD
run_push 0 green-25o-first origin refs/tags/tag-25o
git -C "$W" tag -f -a tag-25o -m "a clean message, again" HEAD >/dev/null
run_push 0 green-25o-again -f origin refs/tags/tag-25o
expect_out green-25o-again "present target on origin"
[ "$(remote_tag tag-25o)" = "$(git -C "$W" rev-parse refs/tags/tag-25o)" ] || bad "green-25o-again: the tag did NOT move on the remote"
commit_file dirty25o.txt "see $PRIVATE_PATH" "b25o: a commit the moved tag would add"
git -C "$W" tag -f -a tag-25o -m "a clean message, moved on" HEAD >/dev/null
run_push 1 red-25o-moved -f origin refs/tags/tag-25o
git -C "$W" checkout -q main
note "ARM 25p an annotated tag from a directory with a space in its name  expect 0"
W25P=$W
mkdir -p "$SBX/a space" && cp -R "$W" "$SBX/a space/w" && W="$SBX/a space/w"
git -C "$W" tag -a tag-25p -m "a clean message" "$GOOD"
run_push 0 green-25p-space origin refs/tags/tag-25p
expect_out green-25p-space "annotated tag object scanned"
W=$W25P

# ── ARM 26 ── A PUSH TO ANOTHER REMOTE IS JUDGED BY ORIGIN's REFS, and its receipt says so. The first cut of #541 judged it by the other
#   remote's own refs, and a non-author's read found two new behaviours, which these arms hold out: a remote that shares no history put the
#   whole push on the message arm alone, so a private path in a file line landed (26); and a remote whose default branch is old put main's
#   accepted residue in the range and refused a clean push (26b). 26c is a remote this clone holds no refs for.
note "ARM 26  a remote with no shared history, private path in a file expect 1"
git init -q --bare "$SBX/second.git"
git -C "$W" checkout -q --orphan alien26 && git -C "$W" rm -rfq --cached . >/dev/null 2>&1
printf 'a project of its own\n' > "$W/README26.md"; git -C "$W" add README26.md
git -C "$W" commit -q --no-verify -m "alien26: a root of its own"
git -C "$W" remote add second "$SBX/second.git"
git -C "$W" push -q --no-verify second alien26:main 2>/dev/null || bad "ARM 26 fixture: the unrelated root did not reach the second remote"
git -C "$W" fetch -q second
git -C "$W" checkout -q -f -b b26 "$GOOD"
commit_file leak26.txt "the record is at $PRIVATE_PATH" "b26: a clean message over a dirty line"
run_push 1 red-26-alien second b26
expect_out red-26-alien "private-record path"
[ -z "$(git -C "$SBX/second.git" for-each-ref refs/heads/b26)" ] || bad "red-26-alien: THE BRANCH REACHED THE SECOND REMOTE"
note "ARM 26b a remote whose default branch is old                    expect 0"
git init -q --bare "$SBX/old.git"
git -C "$W" remote add old "$SBX/old.git"
git -C "$W" push -q --no-verify old "$GOOD:refs/heads/main" 2>/dev/null || bad "ARM 26b fixture: main did not reach the old remote"
git -C "$W" fetch -q old
[ -n "$(git -C "$W" log --format=%H -S"$PRIVATE_PATH" "$GOOD..refs/remotes/origin/main")" ] || bad "ARM 26b fixture: main holds no residue the old remote lacks, so nothing is tested"
git -C "$W" checkout -q -f -b b26b refs/remotes/origin/main
commit_file feat26b.txt "nothing wrong with this line" "b26b: one clean commit"
run_push 0 green-26b-old old b26b
expect_out green-26b-old "1 commit(s) scanned"
expect_out green-26b-old "judged by origin's refs"
note "ARM 26c a remote this clone holds no refs for                   expect 0"
git init -q --bare "$SBX/third.git"
run_push 0 green-26c-third "$SBX/third.git" b26b
expect_out green-26c-third "judged by origin's refs"
# ARM 26d -- a tag re-annotated on a commit that only that REMOTE holds, under this very ref: the receipt named origin, which has never had it
#   (a first reader of #541). Nothing new goes out, so the push is let through, and the receipt says which remote holds the commit.
note "ARM 26d a tag re-annotated on a commit the second remote holds   expect 0"
git -C "$W" checkout -q -b b26d "$GOOD"
commit_file clean26d.txt "nothing wrong with this line" "b26d: a clean commit for the second remote"
git -C "$W" tag -a tag-26d -m "a clean message" HEAD
run_push 0 green-26d-first second refs/tags/tag-26d
git -C "$W" tag -f -a tag-26d -m "a clean message, again" HEAD >/dev/null
run_push 0 green-26d-again -f second refs/tags/tag-26d
expect_out green-26d-again "present target on the remote pushed to"
expect_no_out green-26d-again "on origin (public)"
# ARM 26e -- another remote's main is not origin's: this clone's copy of ORIGIN's main says nothing about how fresh its view of that remote is,
#   so ARM 23j's refusal is not for it.
note "ARM 26e origin's default branch forced over another remote's own expect 0"
D26E=$(git -C "$W" symbolic-ref -q refs/remotes/origin/HEAD 2>/dev/null) || D26E=refs/remotes/origin/main
D26E=${D26E#refs/remotes/origin/}   # the arms above may have left another default branch than main
git -C "$W" push -q -f --no-verify second "alien26:refs/heads/$D26E" 2>/dev/null || bad "ARM 26e fixture: the second remote has no $D26E of its own"
run_push 0 green-26e-other -f second "refs/remotes/origin/$D26E:refs/heads/$D26E"
expect_out green-26e-other "judged by origin's refs"
git -C "$W" checkout -q main
git -C "$W" remote remove second
git -C "$W" remote remove old

# ── ARM 27 ── #541: WHEN THE GATE'S OWN SELF-TEST FAILS, THIS PROOF SAYS WHY. It threw the output away and printed one fixed line, so
#   a self-test started outside a repository, one that crashed and one with a real finding all read the same. Stand-in gates: one names a
#   reason and prints a private path (27), one crashes (27b), one passes only from inside this repository (27c), one says nothing
#   (27d), and in 27e the gate that should scan the lines cannot be loaded. The path is never repeated.
note "ARM 27  the gate's self-test fails: its reason is printed        expect the reason, never the path"
cat > "$SBX/says.py" <<'PYEOF'
import os, sys
print("SELF-TEST FAIL: a planted reason")
print("SELF-TEST FAIL: a line with " + os.environ["SAYS_PATH"])
print("a line that is not a failure")
sys.exit(1)
PYEOF
SAYS_PATH="see $PRIVATE_PATH"; WANT_CWD=$REPO; export SAYS_PATH WANT_CWD
gate_selftest_as "$SBX/says.py" 1 said-27
expect_out said-27 "a planted reason"
expect_out said-27 "withheld"
if grep -qF -- "$PRIVATE_PATH" "$OUT"; then bad "said-27: THE PRIVATE PATH WAS PRINTED"; fi
if grep -qF "a line that is not a failure" "$OUT"; then bad "said-27: a line that names no failure was printed beside two that do"; fi
note "ARM 27b it crashes: the last line of the crash is printed         expect the error's own words"
printf 'raise RuntimeError("a planted crash")\n' > "$SBX/crash.py"
gate_selftest_as "$SBX/crash.py" 1 said-27b
expect_out said-27b "RuntimeError: a planted crash"
note "ARM 27c it is started inside this repository, wherever we are     expect a pass from /"
cat > "$SBX/where.py" <<'PYEOF'
import os, sys
sys.exit(0 if os.path.realpath(os.getcwd()) == os.path.realpath(os.environ["WANT_CWD"]) else 1)
PYEOF
gate_selftest_as "$SBX/where.py" 0 said-27c
note "ARM 27d it fails and prints nothing                              expect that said"
printf 'raise SystemExit(1)\n' > "$SBX/mute.py"
gate_selftest_as "$SBX/mute.py" 1 said-27d
expect_out said-27d "(it printed nothing)"
note "ARM 27e the gate cannot be loaded to scan the lines              expect them withheld"
SAVEDGATE27=$PATHS_GATE; PATHS_GATE="$SBX/crash.py"
gate_selftest_as "$SBX/says.py" 1 said-27e
PATHS_GATE=$SAVEDGATE27; unset SAYS_PATH WANT_CWD
expect_out said-27e "withheld: the gate cannot be loaded"
if grep -qF "a planted reason" "$OUT"; then bad "said-27e: an unscanned line was printed"; fi

# ── ARM 29 to 31 ── ONE GIT CALL OF THE HOOK FAILS, or says a thing that is true and not enough (gemini's reads of x86lean #293). A `git` in front of the
#   real one answers 128 once and says nothing. `git push` puts git's own folder first in PATH, so for 29 and 30 the hook is run directly, as in ARM MIx.
#   A fixture of its own: one clean commit on main, here and at origin.
W="$SBX/w29"; REMOTE="$SBX/r29.git"; REALGIT=$(command -v git)
mkdir -p "$SBX/shim29" "$W"; cp -R "$SBX/work/.githooks" "$SBX/work/scripts" "$W/"
cat > "$SBX/shim29/git" <<'SHEOF'
#!/bin/sh
case "$*" in
  *"$FAULT29"*)
    echo x >> "$SEEN29"
    if [ "$(grep -c x "$SEEN29")" -eq "$NTH29" ]; then echo "$*" > "$SEEN29.fired"; exit 128; fi ;;
esac
exec "$REALGIT" "$@"
SHEOF
chmod +x "$SBX/shim29/git"
git init -q --bare "$REMOTE"; git init -q "$W"; git -C "$W" symbolic-ref HEAD refs/heads/main; git --git-dir="$REMOTE" symbolic-ref HEAD refs/heads/main
git -C "$W" config user.email prover@example.invalid; git -C "$W" config user.name "pre-push prover"; git -C "$W" config commit.gpgsign false
git -C "$W" config core.hooksPath .githooks; git -C "$W" remote add origin "$REMOTE"
git -C "$W" config remote.origin.followRemoteHEAD never   # a fetch of git 2.48 or later writes origin/HEAD, which answers before the names are asked
commit_file clean29.txt "nothing wrong with this line" "main: one clean commit"; H29=$(git -C "$W" rev-parse HEAD)
git -C "$W" push -q --no-verify origin main 2>/dev/null && git -C "$W" fetch -q origin || bad "ARM 29 fixture: main did not reach the remote"
Z29=0000000000000000000000000000000000000000
run_hook() { # <expected exit> <label> <words of the call that fails, or -> <which one of them> <ref line>; TO_NAME and TO_URL: the remote, if it is not origin
  want=$1; label=$2; SEEN29="$SBX/seen.$2"; : > "$SEEN29"
  printf '%s\n' "$5" > "$SBX/ref-line.txt"
  ( FAULT29=$3; NTH29=$4; [ "$3" = - ] && NTH29=0; PATH="$SBX/shim29:$PATH"; export FAULT29 NTH29 SEEN29 REALGIT PATH
    cd "$W" && sh .githooks/pre-push "${TO_NAME:-origin}" "${TO_URL:-$REMOTE}" < "$SBX/ref-line.txt" ) > "$OUT" 2>&1; rc=$?
  if [ "$rc" -eq "$want" ]; then printf '  ok   %-22s exit=%s (expected %s)\n' "$label" "$rc" "$want"; return 0; fi
  bad "$label: exit=$rc expected=$want"; sed 's/^/         | /' "$OUT"
}
fired() { # <label>: the call that was to fail was made, and failed
  if [ -s "$SBX/seen.$1.fired" ]; then note "       +   $1: this call failed: git $(cut -c1-60 "$SBX/seen.$1.fired")"; else bad "$1: THE FAULT NEVER FIRED, so the arm proves nothing"; fi
}
git -C "$W" tag -a clean29 -m "a clean message"; git -C "$W" tag -a leak29 -m "the record is at $PRIVATE_PATH"
C29=$(git -C "$W" rev-parse refs/tags/clean29); L29=$(git -C "$W" rev-parse refs/tags/leak29)
note "ARM 29  a tag whose message leaks, and no call fails (control)   expect 1, and 0 for a clean one"
run_hook 1 red-29-tag - 1 "refs/tags/leak29 $L29 refs/tags/leak29 $Z29"
expect_out red-29-tag "carries a forbidden shape (named above)"
run_hook 0 green-29-tag - 1 "refs/tags/clean29 $C29 refs/tags/clean29 $Z29"
note "ARM 29b git can not say what the pushed object is                expect 1"
run_hook 1 red-29b-first "cat-file -t $L29" 1 "refs/tags/leak29 $L29 refs/tags/leak29 $Z29"
fired red-29b-first
expect_out red-29b-first "carries a forbidden shape (named above)"
note "ARM 29c nor at a second asking, the hook's or its scan's         expect 1"
run_hook 1 red-29c-second "cat-file -t $L29" 2 "refs/tags/leak29 $L29 refs/tags/leak29 $Z29"
fired red-29c-second
expect_out red-29c-second "pre-push REFUSED: the tag"
note "ARM 29d a lightweight tag that it can not read is no tag object  expect 1"
run_hook 1 red-29d-light "cat-file -t $H29" 1 "refs/tags/light29 $H29 refs/tags/light29 $Z29"
fired red-29d-light
expect_out red-29d-light "could NOT RUN"

# ARM 30 -- a purge took origin's main back one commit, this clone has not fetched, and git can not say which branch of origin it holds. The hook then
#   had no default branch, so it never asked whether origin's still holds this clone's copy, and the purged commit (a clean one here) went out again.
commit_file purged30.txt "nothing wrong with this line" "main: a commit that a purge takes back"; P30=$(git -C "$W" rev-parse HEAD)
git -C "$W" push -q --no-verify origin main 2>/dev/null; git -C "$W" fetch -q origin; git --git-dir="$REMOTE" update-ref refs/heads/main "$H29"
no_head() { if git -C "$W" symbolic-ref -q refs/remotes/origin/HEAD >/dev/null; then bad "$1 fixture: this clone has an origin/HEAD, so the two names are never asked"; fi; }
no_head "ARM 30"
note "ARM 30  the purged commit again, and no call fails (control)     expect 1"
run_hook 1 red-30-purged - 1 "refs/heads/main $P30 refs/heads/main $H29"
expect_out red-30-purged "is not what this clone last fetched"
note "ARM 30b git can not list this clone's copies of main and master  expect 1"
run_hook 1 red-30b-no-list "refs/remotes/origin/mai[n]" 1 "refs/heads/main $P30 refs/heads/main $H29"
fired red-30b-no-list
expect_out red-30b-no-list "could not say which branch of origin it holds"
# The same commit again, sent to origin by its URL, and `ls-remote` fails (gemini's read of saltbench #652). The hook took any name but `origin` for another
#   place and believed this clone's copy of origin's refs, which still holds what the purge took back.
L30="refs/heads/main $P30 refs/heads/main $H29"
note "ARM 30d the purged commit by origin's URL, no call fails (control) expect 1"
TO_NAME=$REMOTE; run_hook 1 red-30d-url - 1 "$L30"
expect_out red-30d-url "is not what this clone last fetched"
note "ARM 30e and origin can not be asked                              expect 1"
run_hook 1 red-30e-url-deaf "ls-remote --heads origin" 1 "$L30"
fired red-30e-url-deaf
expect_out red-30e-url-deaf "origin could not be asked what it has now"
note "ARM 30f and origin's address, or the push's, is spelled another way  expect 1"
n30=0
while read -r own to; do
  n30=$((n30 + 1)); git -C "$W" config remote.origin.url "$own"; TO_NAME=second; TO_URL=$to
  run_hook 1 "red-30f-spelled-$n30" "ls-remote --heads origin" 1 "$L30"
  fired "red-30f-spelled-$n30"
  expect_out "red-30f-spelled-$n30" "origin could not be asked what it has now"
done <<EOF
$REMOTE file://$REMOTE/
git@forge.invalid:o/r.git https://forge.invalid/o/r
https://forge.invalid/o/r.git ssh://git@forge.invalid:22/o/r.git
https://forge.invalid/o/r git@Forge.invalid:o/r/
https://user@forge.invalid/o/r git@forge.invalid:/o/r.git
EOF
[ "$n30" -eq 5 ] || bad "ARM 30f: $n30 spellings were asked, not 5"
note "ARM 30g another place, and origin can not be asked (control)       expect 0"
TO_URL=https://forge.invalid/o/r2; run_hook 0 green-30g-elsewhere "ls-remote --heads origin" 1 "$L30"
fired green-30g-elsewhere
expect_out green-30g-elsewhere "this clone's copy of its refs was believed"
note "ARM 30h where git can not say what origin's address is             expect 1"
git -C "$W" config remote.origin.url "$SBX/gone29.git"   # no repository is there, so ls-remote fails by itself and the call that is made to fail is the other one
for h30 in "remote get-url --all origin" "remote get-url --push --all origin"; do
  run_hook 1 "red-30h-${#h30}" "$h30" 1 "$L30"
  fired "red-30h-${#h30}"
  expect_out "red-30h-${#h30}" "origin could not be asked what it has now"
done
git -C "$W" config remote.origin.url "$REMOTE"; TO_NAME=; TO_URL=
#   A clone that holds both: `main` is taken, one name and not two (`sh` is dash on the runner, and dash has no $'\n').
git -C "$W" fetch -q --prune origin; git -C "$W" update-ref refs/remotes/origin/master "$H29"; git --git-dir="$REMOTE" update-ref refs/heads/master "$H29"
git -C "$W" reset -q --hard "$H29"; commit_file both30.txt "nothing wrong with this line" "main: a clean commit"
no_head "ARM 30c"
note "ARM 30c a clone that holds a main and a master of origin         expect 0"
run_hook 0 green-30c-both - 1 "refs/heads/both30 $(git -C "$W" rev-parse HEAD) refs/heads/both30 $Z29"
expect_out green-30c-both "merge-base with refs/remotes/origin/main)"
git -C "$W" update-ref -d refs/remotes/origin/master; git --git-dir="$REMOTE" update-ref -d refs/heads/master; git -C "$W" reset -q --hard "$H29"
# The default branch is neither of the two names (gemini's read, LOW 2): origin has main and trunk, trunk is the default and a purge took it back. After a
#   failure of the question for origin/HEAD the two names were asked, main had not moved, and the purged commit went out.
git -C "$W" update-ref refs/remotes/origin/trunk "$P30"; git --git-dir="$REMOTE" update-ref refs/heads/trunk "$H29"; git -C "$W" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/trunk
T30="refs/heads/trunk $P30 refs/heads/trunk $H29"
note "ARM 30i a purged default branch of another name, no call fails (control)  expect 1"
run_hook 1 red-30i-trunk - 1 "$T30"
expect_out red-30i-trunk "refs/heads/trunk on origin is not what this clone last fetched"
note "ARM 30j git can not say what origin/HEAD names                     expect 1"
run_hook 1 red-30j-no-head "symbolic-ref --quiet refs/remotes/origin/HEAD" 1 "$T30"
fired red-30j-no-head
expect_out red-30j-no-head "could not say which branch of origin it holds"
note "ARM 30k nor whether this clone has that branch                     expect 1"
run_hook 1 red-30k-no-branch "rev-parse --verify --quiet refs/remotes/origin/trunk" 1 "$T30"
fired red-30k-no-branch
expect_out red-30k-no-branch "could not say which branch of origin it holds"
git -C "$W" symbolic-ref -d refs/remotes/origin/HEAD; git -C "$W" update-ref -d refs/remotes/origin/trunk; git --git-dir="$REMOTE" update-ref -d refs/heads/trunk
# A clone whose one remote is not called origin (gemini's read of 8a25d182): it holds no copy of a ref of origin, so nothing is believed and every commit is read.
#   The hook refused each of its pushes and advised a fetch of a remote that is not there.
git -C "$W" remote rename origin up30 2>/dev/null || bad "ARM 30l fixture: the remote was not renamed"
note "ARM 30l a clean branch from a clone with no remote called origin expect 0"
TO_NAME=up30; run_hook 0 green-30l-no-origin - 1 "refs/heads/up30 $H29 refs/heads/up30 $Z29"
expect_out green-30l-no-origin "this clone's copy of its refs was believed"
note "ARM 30m and a commit that leaks                                    expect 1"
K30=$(git -C "$W" commit-tree -p "$H29" -m "the record is at $PRIVATE_PATH" "$H29^{tree}")
run_hook 1 red-30m-no-origin - 1 "refs/heads/up30 $K30 refs/heads/up30 $Z29"
expect_out red-30m-no-origin "carries a forbidden shape"
note "ARM 30n and git can not say whether it holds a copy              expect 1"
run_hook 1 red-30n-no-say "for-each-ref --count=1 --format=%(refname) refs/remotes/origin/" 2 "refs/heads/up30 $H29 refs/heads/up30 $Z29"
fired red-30n-no-say
TO_NAME=; git -C "$W" remote rename up30 origin 2>/dev/null; git -C "$W" config remote.origin.followRemoteHEAD never

# ARM 30o to 30t -- A REMOTE NAMED `origin/sub` KEEPS ITS BRANCHES BELOW refs/remotes/origin/ TOO (row 561, by paris-gemini). Taken for origin's, they let a
#   leak that was fetched from it pass unread to a third remote (30o), also when that remote is gone and its refs are not (30t: git keeps them while
#   origin's own refspec covers them); and a clone whose one remote is `origin/sub` was refused a clean push (30p).
#   git 2.54 refuses `git remote add origin/sub` beside `origin` and 2.48 does not; both use such a remote where the config has it, so it is written there.
nested30() { git -C "$W" config "remote.$1.url" "$2" && git -C "$W" config "remote.$1.fetch" "+refs/heads/*:refs/remotes/$1/*"; }
R30SUB="$SBX/r30sub.git"; git init -q --bare "$R30SUB"
K30O=$(git -C "$W" commit-tree -m "the record is at $PRIVATE_PATH" "$H29^{tree}")
nested30 origin/sub "$R30SUB"
git -C "$W" push -q --no-verify origin/sub "$K30O:refs/heads/leak" 2>/dev/null && git -C "$W" fetch -q origin/sub || bad "ARM 30o fixture: origin/sub fetch failed"
TO_NAME=other30; TO_URL=https://forge.invalid/o/other30
note "ARM 30o origin can not be asked, a leak from origin/sub to a third  expect 1"
run_hook 1 red-30o-origin-sub "ls-remote --heads origin" 1 "refs/heads/leak $K30O refs/heads/leak $Z29"
fired red-30o-origin-sub
expect_out red-30o-origin-sub "carries a forbidden shape"
note "ARM 30p no origin, the one remote is origin/sub: clean, then a leak expect 0, 1"
git -C "$W" remote rename origin tmp30 2>/dev/null || bad "ARM 30p fixture: rename failed"
git -C "$W" fetch -q origin/sub || bad "ARM 30p fixture: fetch of origin/sub failed"
TO_NAME=origin/sub; TO_URL="$R30SUB"
run_hook 0 green-30p-sole-sub - 1 "refs/heads/clean $H29 refs/heads/clean $Z29"
expect_out green-30p-sole-sub "this clone's copy of its refs was believed"
run_hook 1 red-30q-sole-sub-leak - 1 "refs/heads/leak $K30O refs/heads/leak $Z29"
expect_out red-30q-sole-sub-leak "carries a forbidden shape"
git -C "$W" update-ref -d refs/remotes/origin/sub/leak        # tmp30 holds a copy of it, and git 2.54 renames over no ref that is there
git -C "$W" remote rename tmp30 origin 2>/dev/null || bad "ARM 30q fixture: rename back failed"
git -C "$W" config remote.origin.followRemoteHEAD never
note "ARM 30t the same leak when origin/sub is removed, its refs are not  expect 1"
git -C "$W" fetch -q origin/sub && git -C "$W" remote remove origin/sub 2>/dev/null
[ -z "$(git -C "$W" remote | grep sub)" ] && git -C "$W" rev-parse --verify --quiet refs/remotes/origin/sub/leak >/dev/null || bad "ARM 30t fixture: a remote that is gone, with its refs, was wanted"
TO_NAME=other30; TO_URL=https://forge.invalid/o/other30
run_hook 1 red-30t-removed-sub "ls-remote --heads origin" 1 "refs/heads/leak $K30O refs/heads/leak $Z29"
fired red-30t-removed-sub
expect_out red-30t-removed-sub "carries a forbidden shape"
git -C "$W" update-ref -d refs/remotes/origin/sub/leak
note "ARM 30s a remote named origin/main is not origin's default branch   expect 0"
M30=$(git -C "$W" rev-parse --verify --quiet refs/remotes/origin/main) || bad "ARM 30s fixture: this clone has no copy of origin's main"
R30MAIN="$SBX/r30main.git"; git init -q --bare "$R30MAIN"
git -C "$W" update-ref -d refs/remotes/origin/main
nested30 origin/main "$R30MAIN"
git -C "$W" push -q --no-verify origin/main "$H29:refs/heads/topic" 2>/dev/null && git -C "$W" fetch -q origin/main || bad "ARM 30s fixture: origin/main fetch failed"
TO_NAME=; TO_URL=
run_hook 0 green-30s-origin-main - 1 "refs/heads/main $H29 refs/heads/main $H29"
git -C "$W" remote remove origin/main 2>/dev/null
git -C "$W" update-ref -d refs/remotes/origin/main/topic && git -C "$W" update-ref refs/remotes/origin/main "$M30" || bad "ARM 30s: the clone's copy of origin's main was not put back"

# ARM 30u to 30y -- EVERY BRANCH OF ORIGIN THAT THIS CLONE HOLDS HAS A SLASH IN ITS NAME, as after `git clone --single-branch -b rel/one` (gemini's read of
#   saltbench #659). None stands one level below refs/remotes/origin/, so the clone was taken for one that holds no copy of a ref of origin, and a commit
#   that a purge took back could go out by origin's own URL while origin could not be asked. No repository is at that URL, so ls-remote fails by itself.
git -C "$W" update-ref refs/remotes/origin/rel/one "$H29" && git -C "$W" update-ref -d refs/remotes/origin/main || bad "ARM 30u fixture: the clone still holds origin's main"
git -C "$W" config remote.origin.url "$SBX/gone29.git"; TO_NAME=$SBX/gone29.git; TO_URL=$TO_NAME; L30U="refs/heads/new30 $H29 refs/heads/new30 $Z29"
note "ARM 30u origin's URL, and the clone holds only origin's rel/one   expect 1"
run_hook 1 red-30u-slash - 1 "$L30U"
expect_out red-30u-slash "origin could not be asked what it has now"
note "ARM 30v and git can not say whether it holds such a branch        expect 1"
run_hook 1 red-30v-no-names "for-each-ref --count=1 --format=%(refname) refs/remotes/origin/" 3 "$L30U"
fired red-30v-no-names
expect_out red-30v-no-names "origin could not be asked what it has now"
note "ARM 30w nor whether there is a remote called origin               expect 1"
run_hook 1 red-30w-no-config "config --get-regexp ^remote" 1 "$L30U"
fired red-30w-no-config
expect_out red-30w-no-config "origin could not be asked what it has now"
note "ARM 30x the same clone, to another place (control)                expect 0"
TO_NAME=other30; TO_URL=https://forge.invalid/o/other30; run_hook 0 green-30x-elsewhere - 1 "$L30U"
expect_out green-30x-elsewhere "this clone's copy of its refs was believed"
note "ARM 30y origin's URL, and nothing was ever fetched from it        expect 0"
git -C "$W" update-ref -d refs/remotes/origin/rel/one; TO_NAME=$SBX/gone29.git; TO_URL=$TO_NAME
run_hook 0 green-30y-never-fetched - 1 "$L30U"
expect_out green-30y-never-fetched "this clone's copy of its refs was believed"
git -C "$W" config remote.origin.url "$REMOTE"; TO_NAME=; TO_URL=
git -C "$W" update-ref refs/remotes/origin/main "$M30" || bad "ARM 30y: the clone's copy of origin's main was not put back"

# ARM 31 -- THE OLDEST COMMIT IS NOT THE ONE WITH THE OLDEST DATE. An orphan branch: P has the leak, A and B stand on P, M joins them. A takes the leak out
#   and is dated before P (a rebase or a wrong clock does that), so by date A was the last of the list, its parent P the base, and P was never read.
dated() { ( GIT_AUTHOR_DATE="2026-12-24T$1:00 -0800"; GIT_COMMITTER_DATE=$GIT_AUTHOR_DATE; export GIT_AUTHOR_DATE GIT_COMMITTER_DATE; shift; "$@" ); }
orphan31() { # <branch> <the hour of A>
  git -C "$W" checkout -q --orphan "$1" && git -C "$W" rm -q -r --cached . >/dev/null
  dated 12:00 commit_file "p-$1.txt" "the record is at $PRIVATE_PATH" "P: a clean message over a dirty line"; P31=$(git -C "$W" rev-parse HEAD)
  git -C "$W" rm -q "p-$1.txt"; dated "$2" commit_file "a-$1.txt" "a clean line" "A: the line is gone"
  git -C "$W" checkout -q --detach "$P31"; dated 13:00 commit_file "b-$1.txt" "a clean line" "B: the other side"; B31=$(git -C "$W" rev-parse HEAD)
  git -C "$W" checkout -q "$1"; dated 14:00 git -C "$W" merge -q --no-ff -m "M: both sides" "$B31" >/dev/null 2>&1
  [ "$(git -C "$W" rev-list --count "$1")" = 4 ] || bad "ARM 31 fixture: $1 has not its four commits"
}
note "ARM 31  an orphan branch, its dates in order (control)            expect 1"
orphan31 order31 12:30
run_push 1 red-31-in-order origin order31
expect_out red-31-in-order "p-order31.txt"
note "ARM 31b the same with a child that is dated before its parent     expect 1"
orphan31 skew31 10:00
run_push 1 red-31b-skewed origin skew31
expect_out red-31b-skewed "p-skew31.txt"
[ -z "$(remote_tip skew31)" ] && note "       +   red-31b-skewed: nothing arrived" || bad "red-31b-skewed: THE LEAK IS ON THE REMOTE"
git -C "$W" checkout -q -f main

# ── ARM 32 ── A GATE THAT COULD NOT LOOK refuses the push and gives no advice about a commit, because it judged none (salt #1084). Each gate had one
#   exit in this hook's eyes, so a sparse worktree without a list was told to reword a clean commit.
#   32: the subject gate's own list is not on disk, and is no file of git's here, so the gate itself has to say it. 32b: git tracks a list that is not on
#   disk: a gate would take it for an empty one, so the hook looks before it asks any gate. 32c: each gate ends with 2, and one with 3; the stand-in stops
#   only when the gate is RUN with a range, so whoever imports it, or asks it for a ref's name, still gets the real one. 32d: the control.
ADVICE32="Rewrite those commits|Fix them here|Reword the commit now|AMEND the commit"
no_advice() { ( IFS='|'; for a in $ADVICE32; do if grep -qF -- "$a" "$OUT"; then exit 1; fi; done ) \
  && note "       +   $1: no commit is called to blame" || { bad "$1: a commit is blamed, and none was judged"; sed 's/^/         | /' "$OUT"; }; }
git -C "$W" checkout -q -b b32 refs/remotes/origin/main; commit_file clean32.txt "nothing wrong with this line" "b32: nothing forbidden here"
note "ARM 32  the subject gate's list is not on disk                   expect 1"
mv "$W/scripts/subject_debt_baseline.tsv" "$SBX/subject32.hidden"
run_push 1 red-32-no-list origin b32
expect_out red-32-no-list "the subject gate could NOT RUN"; no_advice red-32-no-list
mv "$SBX/subject32.hidden" "$W/scripts/subject_debt_baseline.tsv"
note "ARM 32b a list that git tracks is not on disk, one of each gate  expect 1"
git -C "$W" checkout -q -b b32b
LISTS32="infra_names_baseline private_paths_history_baseline subject_debt_baseline"
for list in $LISTS32; do
  [ -f "$W/scripts/$list.tsv" ] || printf '# nothing is accepted here\n' > "$W/scripts/$list.tsv"
  git -C "$W" add -f "scripts/$list.tsv"
done
git -C "$W" commit -q --no-verify -m "b32b: three lists"; cp "$W/scripts/subject_debt_baseline.tsv" "$SBX/subject32.kept"
for list in $LISTS32; do
  mv "$W/scripts/$list.tsv" "$SBX/$list.32"
  run_push 1 "red-32b-$list" origin b32b
  expect_out "red-32b-$list" "a list of accepted findings is not on disk: scripts/$list.tsv"; no_advice "red-32b-$list"
  mv "$SBX/$list.32" "$W/scripts/$list.tsv"
done
note "ARM 32b the three lists are there (control)                      expect 0"
run_push 0 green-32b-lists origin b32b
git -C "$W" checkout -q -f b32; cp "$SBX/subject32.kept" "$W/scripts/subject_debt_baseline.tsv"      # the branch tracked it, so leaving the branch took it away
stops_with() { # <script in $W> <exit code>
  cp "$W/$1" "$SBX/stand-in.kept"
  "$PY" - "$W/$1" "$2" <<'PYEOF'
import sys
t = open(sys.argv[1], encoding="utf-8").read()
k = t.index("\nimport ")
stop = '\nif __name__ == "__main__":\n    import sys\n    if "--range" in sys.argv or "push" in sys.argv: sys.exit(%s)\n' % sys.argv[2]
open(sys.argv[1], "w", encoding="utf-8").write(t[:k] + stop + t[k:])
PYEOF
}
for one in "scripts/check_pr_descriptions.py|the subject gate|2" "scripts/check_infra_names.py|the infra-names gate|2" "scripts/check_infra_names.py|the infra-names gate|3" \
           "scripts/check_private_paths.py|the private-paths gate|2" ".githooks/gate_scan.py|the per-commit scan|2"; do
  file=${one%%|*}; rest=${one#*|}; said=${rest%|*}; code=${rest##*|}; tag=$(basename "$file" .py)-$code
  note "ARM 32c $said ends with $code, on a clean push    expect 1"
  stops_with "$file" "$code"
  run_push 1 "red-32c-$tag" origin b32
  expect_out "red-32c-$tag" "$said could NOT RUN"; no_advice "red-32c-$tag"
  cp "$SBX/stand-in.kept" "$W/$file"
done
note "ARM 32d the same push with the real gates (control)              expect 0"
run_push 0 green-32d-real origin b32
commit_file again32.txt "nothing wrong with this line" "b32: a second clean commit"; R32="refs/heads/b32 $(git -C "$W" rev-parse HEAD) refs/heads/b32 $(remote_tip b32)"
note "ARM 32e git can not read the range for the real paths gate        expect 1"
run_hook 1 red-32e-no-range "--unified=0 --no-color" 1 "$R32"
fired red-32e-no-range
expect_out red-32e-no-range "the private-paths gate could NOT RUN"; no_advice red-32e-no-range
note "ARM 32f a clean push from a shallow clone                         expect 1"
git -C "$W" rev-parse refs/remotes/origin/main > "$W/.git/shallow"
run_hook 1 red-32f-shallow - 1 "$R32"
expect_out red-32f-shallow "the private-paths gate could NOT RUN"; no_advice red-32f-shallow
mv "$W/.git/shallow" "$SBX/shallow32"
run_hook 0 green-32f-whole - 1 "$R32"
git -C "$W" checkout -q -f main

# The victim planted beside the sandbox must be untouched (see "the prover's git environment").
[ "$(victim_sum)" = "$VICTIM_BEFORE" ] \
  || bad "the prover WROTE to the repository GIT_DIR named (the planted victim changed): a git call inherited the caller's GIT_* variables"
[ "$(outer_sum)" = "$OUTER_BEFORE" ] \
  || bad "the prover WROTE to the OUTER repository planted before the first drop: a git call before the victim's export inherited GIT_*"

note ""
if [ "$fail" -eq 0 ]; then
  note "prove_pre_push: PASS -- 3 clean pushes each SUCCEED and print a receipt"
  note "  naming the range; 3 distinct leak shapes (message path, added-line path,"
  note "  session trailer) and the subject gate's 3 (a lane name or family"
  note "  reference in a subject, a lane name in a body) are each REFUSED with the"
  note "  remote ref unmoved, and so is a branch whose name carries a refused word;"
  note "  an infrastructure name in an added line is REFUSED without being echoed;"
  note "  a missing subject gate or infra gate refuses a clean push; a delete is"
  note "  allowed; and the mutation control lands the same commit with the hook"
  note "  bypassed, so the refusals are attributable to the hook."
  exit 0
fi
note "prove_pre_push: FAILED ($fail arm(s))"
exit 1
