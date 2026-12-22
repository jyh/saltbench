#!/bin/bash
# selftest_gt_refusal.sh — stage A's two ground-truth refusals in episode_s2.sh (and, since r300, section 1's link refusal under the
# shared project's root), DRIVEN FOR REAL: the episode itself runs (--dry, no client) in a scratch root, against a copy of the
# harness under test with its own pins, a fake shared Lean project (its three files pinned in the scratch HASHES only), and a
# planted layout per arm. No Lean, no network, any box. (bench r288, row 185;
# kent's MED 2 on the v6 read, routed by the helm: `find "$BENCH" "$VIEWS"` with no -H or -L did not look through a
# symlinked views root, 0 hits where -H gives 1.)
#   usage: bash selftest_gt_refusal.sh <harness dir to test>     one PASS/FAIL line per arm, then a summary; rc 0 iff all PASS.
# Each arm names the refusal it must reach. A refusal LATER than the gt= and pc= scans ("frozenA.json sha ... != pinned") proves both ran
# and found nothing; reaching it is the expectation for the clean arms.
#   G0 clean views (A.lean + frozenA.json only)                                -> passes both scans (the later frozenA refusal)
#   G1 VIEWS is a SYMLINK to a tree holding a frozen.json                       -> ground truth on the host
#   G2 VIEWS is real; one problem dir is a symlink to a tree holding frozen.json -> ground truth on the host
#   G3 clean views; BENCH holds a `.lake` DIRECTORY LINK to a tree with a C.lean (the shared build's shape) -> passes (pruned)
#   G4 VIEWS is real and holds a C.lean (control)                               -> ground truth on the host
#   G5 clean views; VIEWS/.pristine-cache is a SYMLINK to a tree with B/canonical.lean -> B/C pristine cache
#   G6 clean views; .pristine-cache is real and one entry links to a tree with C/canonical.lean -> B/C pristine cache
#   G7 VIEWS is real and holds a REAL .lake dir with a frozen.json inside      -> ground truth on the host (today's scan sees it)
#   G8 clean views; a REAL .lake dir inside the pristine cache holds B/canonical.lean -> B/C pristine cache (today's scan sees it)
#   G9 clean views; the pristine cache holds a `.lake` LINK to a tree with B/canonical.lean (the build's shape) -> passes (pruned)
#   G10 clean views; BENCH holds a dir LINK (not named .lake) to a tree with a C.lean -> ground truth on the host (the -L pass's BENCH)
#   G11 clean views; BENCH holds a REAL .lake dir with a C.lean inside          -> ground truth on the host (the first pass's BENCH)
#   G12 VIEWS is real; one problem dir is a LINK to a tree holding ONLY a C.lean -> ground truth on the host (a C.lean through a link)
#   G13 clean views; BENCH's kept-copy dir holds a DAG of dir links, no loop (dag(): d<i>/a, d<i>/b -> d<i+1>, depth 19: 2^19 paths
#       under -L; unbounded, 50 s on a loaded dev box, 12-08), run with GT_SCAN_SECS=2 -> the scan did not finish (r297: kent's read
#       of #509, LOW 2; the bound)
#   G14 clean views, GT_SCAN_SECS=2s (not whole seconds)                       -> refused before any scan
#   (G15-G19, r298: kent's read of #511 at f46c597.)
#   G15 a C.lean in VIEWS, GT_SCAN_SECS=08 (a leading 0)                        -> ground truth on the host (HIGH: 08 was a bad octal,
#       and bash dropped the whole stage-A block and ran on)
#   G16 a C.lean in VIEWS, EPROOT not writable (no episode dir)                 -> ground truth on the host (MED: the scan file was
#       not created, die() could not stop, and the scans recorded nothing)
#   G17 G13's DAG, the episode in its own process group: SIGINT to the group while pass 2 (find -L) walks -> that find gone within
#       3 s (LOW 2: a `&` job ignores SIGINT; the shell watching it died and it walked on, unwatched)
#   G18 the same, GT_SCAN_SECS=3: SIGTERM to the episode's pid only -> that find gone within 6 s (LOW 2: the watch died with the shell)
#   G19 G13's time: it ends within GT_SCAN_SECS + 3 s of G0's, and an unbounded walk of its DAG is still walking then (the control:
#       else this arm cannot fail on the box) (LOW 1: G13 read only the message, so a scan that ran to its end and then refused passed)
#   (G20-G22, r300: kent's read of #511 at 765c3cc, its LOW and NOTES 1 and 4. G13's needle now names the deadline ("in 2 s"), so a
#   refusal that names one cause for both is caught by G13 or by G20-G22.)
#   G20 G13's DAG + G10's linked C.lean under BENCH: SIGINT to the $( ) subshell running scan() while pass 2 walks -> the scan did not
#       finish, stopped by a signal (LOW: with the trap's exit 130 as exit 0 the planted C.lean passed, 20 of 20 arms green)
#   G21 the same with SIGTERM
#   G22 G6's linked C/canonical.lean + a depth-16 DAG in the pristine cache: SIGTERM to the pristine-cache group's subshell while its
#       pass 2 walks -> the pristine-cache scan did not finish (NOTE 1: that group's refusal replaced by `:` was 20 of 20)
#   (G23-G35, r300: row 190, kent's read of #511 NOTE 2 and the names. Each find's rc is read and its stderr kept; the names match
#   without case and with exact-base decorations. Each name arm reaches one pass where the two passes differ.)
#   G23 G20's plant: SIGTERM to the walking find ALONE (pass 2)                -> the scan stopped by a signal (NOTE 2: base passed it)
#   G24 clean views; an unreadable (mode 000) dir under BENCH                  -> find failed (rc 1), and find's own message is output
#   G25 c.lean · G26 Frozen.Json · G28 C.lean.orig · G29 frozen.json.bak · G30 .frozen.json.x1Y2z3 in VIEWS, G27 .C.lean.Ab12Cd
#       (an rsync temp) under BENCH                                            -> ground truth on the host
#   G31 B/Canonical.lean in a REAL .lake in the pristine cache (pass 1 only) · G33 C/Canonical.lean through a link there (pass 2
#       only)                                                                  -> B/C pristine cache
#   G32 near-misses in VIEWS and BENCH (Basic.lean ABC.lean C.olean C.ilean Clean.lean frozen.jsonl myfrozen.json frozenA.json.bak)
#                                                                              -> passes both scans (never `*c.lean*`)
#   G34 c.lean in a REAL .lake dir in VIEWS (pass 1 only) · G35 c.lean through a dir link under BENCH (pass 2 only) -> ground truth
#   G36 a link under LS_ROOT (the shared project's parent), named notes.lean, to a problem_3.lean elsewhere -> a symlink under LS_ROOT
#       (row 191: section 1's solution scan is find -P, which does not look through it)
#   G37 a link inside the shared project's .lake/packages                    -> passes (the later frozenA refusal)
#   (G38-G42, r301: kent's read of #512. Section 1's two LS_ROOT scans are one walk, its rc read, pruning only the project's own
#   .lake/packages.)
#   G38 G36's link in the shared project's .lake/build (LOW: an exemption widened to all of .lake read 38 of 38) -> a symlink under
#   G39 G36's link in ANOTHER dir's .lake/packages under LS_ROOT (NOTE 2)       -> a symlink under
#   G40 an unreadable (mode 000) dir under LS_ROOT (NOTE 2)                     -> the scan of LS_ROOT: find failed, find's message out
#   G41 a problem_3.lean (a real file) under LS_ROOT, outside the project      -> solution-bearing file (the name branch)
#   G42 an unreadable dir inside a REAL .lake under BENCH: pass 1 alone sees it (pass 2 prunes .lake) (NOTE 1: line `&&` as `;`
#       read 38 of 38)                                                         -> the BENCH/VIEWS scan: find failed
#   (G43-G50, r302: kent's read L373 of round 4. The prune takes a directory only, and its pattern escapes find's glob characters.)
#   G43 the shared project's .lake/packages is ITSELF a link (LOW)              -> a symlink under
#   G44-G47 a project path holding * ? [ or \ (p* p? p[z] p\z) beside a dir pz whose .lake/packages holds G36's link (NOTE 1: the
#       unescaped pattern matches pz's packages and prunes them)               -> a symlink under
#   G48 a real human_eval/ dir under LS_ROOT · G49 a real sample_examples/ (NOTE 2's M1) -> solution-bearing file
#   G50 G36's link in the project's .lake/packages_old, a sibling of the pruned dir (NOTE 2's M2) -> a symlink under
#   (G51, r303: kent's read of #512 round 5, NOTE 2: sed without g escaped only the first glob character, and no arm's name held two.)
#   G51 a project named p** beside p*qz, whose .lake/packages holds G36's link   -> a symlink under
#   (G52-G56, r304: kent's read of #514, its LOW and NOTE 1: G51's two glob characters are adjacent, so an escape of the first RUN
#   only read 52 of 52; and no arm planted a link in a glob-named project's OWN .lake/packages.)
#   G52 p*q* beside p*qz · G53 p?q? beside p?qz, the sibling's .lake/packages holding G36's link (the first run escaped only)
#                                                                              -> a symlink under
#   G54-G56 a project named p* p? p[z] with G37's link in its OWN .lake/packages (an escape that no longer matches the project's own
#       path refuses: the safe direction, unasserted before) -> passes (the later frozenA refusal). G58 is their p\z.
#   (G57, r305: kent's read of #515, its LOW and NOTE 1: every arm's glob character sat in the project's OWN name, so an escape of
#   the basename and below, the ancestors raw, read 57 of 57; and gl()'s arms name the refusal, not the link, exact only while each
#   plant holds one link: a plant with two must name its link, as G57 does.)
#   G57 an ancestor named a57* (LS_ROOT) holding the project and another project whose .lake/packages holds G36's link
#                                                                              -> a symlink under, naming that link
#   G58 a project named p\z with G37's link in its OWN .lake/packages (r348). Until then such a path refused at the lakefile pin whatever
#       the walk did: shasum prefixes \ to its line when the NAME it is given holds one (or a newline), and sha() took that for the digest
#                                                                              -> passes (the later frozenA refusal)
#   (G59-G61, r349: paris's read of #569, LOW-1. The old sha() refused a path with a newline by accident; $( ) drops one at the end, so the
#   walk then pruned, or read, a SIBLING's folder.)
#   G59 a project named p<newline> beside p, whose .lake/packages holds G36's link · G60 a project in a folder named q<newline>, G41's file
#       beside it (dirname's own $( ) drops it) · G61 a link without a newline that leads to G59's project   -> a newline in the path
#   The scratch root is its PHYSICAL path: under /var a link hop of dag() cost two resolutions and find -L stopped at 32 with ELOOP,
#   so before r300 "2^19 paths" was a walk cut short at depth ~16, and with find's rc read it refuses as a failure.
#   (G10-G12, r289: kent's read of #509, MED 1 and LOW 1: before them no arm planted ground truth under BENCH, and none reached a
#   C.lean through a link, so dropping "$BENCH" or C.lean from a pass read 10 of 10.)
set -u
SRC="${1:?harness dir to test}"
[ -f "$SRC/s2lean/episode_s2.sh" ] || { echo "FATAL: $SRC/s2lean/episode_s2.sh missing"; exit 2; }
R=$(mktemp -d "${TMPDIR:-/tmp}/s2gt.XXXXXX") || exit 2   # an explicit template: this box's mktemp -d ignores TMPDIR without one
R=$(cd "$R" && pwd -P) || exit 2   # its PHYSICAL path: under /var (a link) each absolute hop of dag() costs two link resolutions, and
                                   # find -L stops at 32 with ELOOP and rc 1 (measured, r300), which the episode now reads as a failure
trap 'chmod -R u+rwx "${R:?}" 2>/dev/null; rm -rf "${R:?}"' EXIT   # G24 leaves a mode-000 dir if this dies inside it
rsync -a --exclude='s2lean/views/' --exclude='__pycache__/' "$SRC/" "$R/harness/" || exit 2
H="$R/harness"; LP="$R/lean-shared/clever"
mkdir -p "$LP/.lake/build/lib/lean/Imports" "$R/cfg" "$R/work" || exit 2
printf '%s\n' '-- the selftest fake' > "$LP/lakefile.lean"; printf '{}\n' > "$LP/lake-manifest.json"
printf 'leanprover/lean4:v4.27.0\n' > "$LP/lean-toolchain"; : > "$LP/.lake/build/lib/lean/Imports/AllImports.olean"
for pair in lakefile:lakefile.lean manifest:lake-manifest.json toolchain:lean-toolchain; do
  k=${pair%%:*}; f=${pair#*:}; s=$(shasum -a 256 "$LP/$f" | cut -d' ' -f1)
  grep -q "^leanproj-$k " "$H/HASHES.txt" || { echo "FATAL: the harness under test pins no leanproj-$k"; exit 2; }
  sed -i '' "s|^leanproj-$k .*|leanproj-$k $s|" "$H/HASHES.txt" || exit 2
done
cp "$H/settings.s2.json" "$R/cfg/settings.json" || exit 2
clean() {   # clean <views dir>: one problem with an A view and a frozenA, nothing else
  mkdir -p "$1/problem_31"; printf 'theorem t : True := trivial\n' > "$1/problem_31/A.lean"; printf '{"t": 1}\n' > "$1/problem_31/frozenA.json"; }
ms() { perl -MTime::HiRes=time -e 'printf "%d\n", time * 1000'; }
dag() {   # dag <dir> [depth, 19]: d0..d<depth> under <dir>; d<i>/a and d<i>/b link to d<i+1>: no loop, 2^depth paths under find -L
  local i d="${2:-19}"; for i in $(seq 0 "$d"); do mkdir -p "$1/d$i"; done
  for i in $(seq 0 $((d - 1))); do ln -s "$1/d$((i + 1))" "$1/d$i/a"; ln -s "$1/d$((i + 1))" "$1/d$i/b"; done; }
run() {   # run <id> <BENCH> <VIEWS> <expected needle> <what>; the episode's wall time in ms is left in $el
  local out t0
  mkdir -p "$2"; t0=$(ms)
  out=$(printf 'a0\n' | env BENCH="$2" H="$H" CFG="$R/cfg" EPROOT="${EPR:-$R/work}" LEANPROJ="${LPX:-$LP}" VIEWS="$3" CLAUDE_BIN=/usr/bin/true GT_SCAN_SECS="${GTS:-}" \
        bash "$H/s2lean/episode_s2.sh" 31 A --dry 2>&1 | grep '^REFUSE' | head -1)
  el=$(( $(ms) - t0 ))
  if printf '%s' "$out" | grep -q -F "$4"; then pass=$((pass + 1)); printf 'PASS %s  %s -> %s\n' "$1" "$5" "$out"
  else fail=$((fail + 1)); printf 'FAIL %s  %s: wanted a refusal containing [%s], got [%s]\n' "$1" "$5" "$4" "${out:-no refusal}"; fi
}
pass=0; fail=0
GT='ground truth on the host during stage A'; PC='B/C pristine cache'; LATER='frozenA.json sha'
clean "$R/g0/views"; run G0 "$R/g0/bench" "$R/g0/views" "$LATER" 'clean views'; el0=$el
clean "$R/g1/real"; mkdir -p "$R/g1/real/problem_7"; : > "$R/g1/real/problem_7/frozen.json"; ln -s "$R/g1/real" "$R/g1/views"
run G1 "$R/g1/bench" "$R/g1/views" "$GT" 'a symlinked views root'
clean "$R/g2/views"; mkdir -p "$R/g2/elsewhere/problem_7"; : > "$R/g2/elsewhere/problem_7/frozen.json"; ln -s "$R/g2/elsewhere/problem_7" "$R/g2/views/problem_7"
run G2 "$R/g2/bench" "$R/g2/views" "$GT" 'a symlink inside the views root'
clean "$R/g3/views"; mkdir -p "$R/g3/mathlib/Foo" "$R/g3/bench/state/ep-0"; : > "$R/g3/mathlib/Foo/C.lean"; ln -s "$R/g3/mathlib" "$R/g3/bench/state/ep-0/.lake"
run G3 "$R/g3/bench" "$R/g3/views" "$LATER" 'a .lake link to a build tree holding a C.lean'
clean "$R/g4/views"; mkdir -p "$R/g4/views/problem_7"; : > "$R/g4/views/problem_7/C.lean"
run G4 "$R/g4/bench" "$R/g4/views" "$GT" 'a C.lean in a real views dir (control)'
clean "$R/g5/views"; mkdir -p "$R/g5/cache/problem_7/B"; : > "$R/g5/cache/problem_7/B/canonical.lean"; ln -s "$R/g5/cache" "$R/g5/views/.pristine-cache"
run G5 "$R/g5/bench" "$R/g5/views" "$PC" 'a symlinked pristine cache'
clean "$R/g6/views"; mkdir -p "$R/g6/views/.pristine-cache" "$R/g6/far/C"; : > "$R/g6/far/C/canonical.lean"; ln -s "$R/g6/far" "$R/g6/views/.pristine-cache/problem_7"
run G6 "$R/g6/bench" "$R/g6/views" "$PC" 'a link inside the pristine cache'
clean "$R/g7/views"; mkdir -p "$R/g7/views/problem_31/.lake/x"; : > "$R/g7/views/problem_31/.lake/x/frozen.json"
run G7 "$R/g7/bench" "$R/g7/views" "$GT" 'a frozen.json inside a REAL .lake dir'
clean "$R/g8/views"; mkdir -p "$R/g8/views/.pristine-cache/problem_7/.lake/B"; : > "$R/g8/views/.pristine-cache/problem_7/.lake/B/canonical.lean"
run G8 "$R/g8/bench" "$R/g8/views" "$PC" 'a B/canonical.lean inside a REAL .lake in the pristine cache'
clean "$R/g9/views"; mkdir -p "$R/g9/views/.pristine-cache/problem_7" "$R/g9/build/B"; : > "$R/g9/build/B/canonical.lean"; ln -s "$R/g9/build" "$R/g9/views/.pristine-cache/problem_7/.lake"
run G9 "$R/g9/bench" "$R/g9/views" "$LATER" 'a .lake link in the pristine cache'
clean "$R/g10/views"; mkdir -p "$R/g10/bench/state/ep-1/eptree" "$R/g10/outside/lib"; : > "$R/g10/outside/lib/C.lean"; ln -s "$R/g10/outside" "$R/g10/bench/state/ep-1/eptree/lib"
run G10 "$R/g10/bench" "$R/g10/views" "$GT" 'a dir link under BENCH to a tree with a C.lean'
clean "$R/g11/views"; mkdir -p "$R/g11/bench/state/ep-1/.lake/x"; : > "$R/g11/bench/state/ep-1/.lake/x/C.lean"
run G11 "$R/g11/bench" "$R/g11/views" "$GT" 'a C.lean inside a REAL .lake dir under BENCH'
clean "$R/g12/views"; mkdir -p "$R/g12/elsewhere/problem_7"; : > "$R/g12/elsewhere/problem_7/C.lean"; ln -s "$R/g12/elsewhere/problem_7" "$R/g12/views/problem_7"
run G12 "$R/g12/bench" "$R/g12/views" "$GT" 'a views dir linked to a tree holding only a C.lean'
clean "$R/g13/views"; D="$R/g13/bench/state/ep-1/eptree"; dag "$D"
GTS=2 run G13 "$R/g13/bench" "$R/g13/views" 'scan of BENCH and VIEWS did not finish in 2 s' 'a DAG of dir links under BENCH, the scan bounded at 2 s'; el13=$el
clean "$R/g14/views"; GTS=2s run G14 "$R/g14/bench" "$R/g14/views" 'whole seconds' 'GT_SCAN_SECS that is not a number of seconds'
clean "$R/g15/views"; mkdir -p "$R/g15/views/problem_7"; : > "$R/g15/views/problem_7/C.lean"
GTS=08 run G15 "$R/g15/bench" "$R/g15/views" "$GT" 'GT_SCAN_SECS=08 (a leading 0), a C.lean in VIEWS'
clean "$R/g16/views"; mkdir -p "$R/g16/views/problem_7" "$R/g16/work"; : > "$R/g16/views/problem_7/C.lean"; chmod 555 "$R/g16/work"
EPR="$R/g16/work" run G16 "$R/g16/bench" "$R/g16/views" "$GT" 'EPROOT not writable (no episode dir), a C.lean in VIEWS'
chmod 755 "$R/g16/work"
walker() { ps -axww -o pid=,command= | awk -v n="$1" 'index($0, n) && $2 == "find" { print $1; exit }'; }   # walker <command prefix>
sig() {   # sig <id> <signal> <group|pid> <GTS> <window s> <what>: G13's DAG under BENCH; the episode in its own process group with
          # SIGINT at its default (perl: a `&` job from this script would ignore it); <signal> once pass 2 (find -L) is seen walking;
          # PASS iff that find is gone within <window> s. A find still walking is killed here, by its pid.
  local B="$R/$1/bench" V="$R/$1/views" e f k gone=""
  clean "$V"; dag "$B/state/ep-1/eptree"
  printf 'a0\n' | env BENCH="$B" H="$H" CFG="$R/cfg" EPROOT="$R/work" LEANPROJ="$LP" VIEWS="$V" CLAUDE_BIN=/usr/bin/true GT_SCAN_SECS="$4" \
    perl -e '$SIG{INT} = "DEFAULT"; setpgrp(0, 0); exec @ARGV' bash "$H/s2lean/episode_s2.sh" 31 A --dry > "$R/$1.out" 2>&1 & e=$!
  f=""; for k in $(seq 1 100); do f=$(walker "find -L $B "); [ -n "$f" ] && break; sleep 0.2; done
  if [ -z "$f" ]; then fail=$((fail + 1)); printf 'FAIL %s  %s: pass 2 (find -L) never seen walking in 20 s\n' "$1" "$6"
    kill "$e" 2>/dev/null; wait "$e" 2>/dev/null; return; fi
  if [ "$3" = group ]; then kill -"$2" -- -"$e"; else kill -"$2" "$e"; fi
  for k in $(seq 1 $(( $5 * 5 ))); do kill -0 "$f" 2>/dev/null || { gone=1; break; }; sleep 0.2; done
  if [ -n "$gone" ]; then pass=$((pass + 1)); printf 'PASS %s  %s -> the find (pid %s) gone within %s s of SIG%s to the %s\n' "$1" "$6" "$f" "$5" "$2" "$3"
  else fail=$((fail + 1)); printf 'FAIL %s  %s: the find (pid %s) still walking %s s after SIG%s to the %s\n' "$1" "$6" "$f" "$5" "$2" "$3"; kill "$f" 2>/dev/null; fi
  kill "$e" 2>/dev/null; wait "$e" 2>/dev/null
}
sig G17 INT group 30 3 'SIGINT to the process group while pass 2 walks'
sig G18 TERM pid 3 6 'SIGTERM to the episode pid while pass 2 walks, GT_SCAN_SECS=3'
sub() {   # sub <id> <signal> <bench|pc> <parent|find> <needle> <what>: the episode in its own process group (SIGINT at its default),
          # GT_SCAN_SECS=60 so
          # no deadline can refuse in the window. bench: G13's DAG and G10's linked C.lean under BENCH. pc: G6's linked C/canonical.lean
          # and a depth-16 DAG in the pristine cache, which the BENCH/VIEWS group walks first and must finish (one deadline covers both
          # groups, so a DAG there with GT_SCAN_SECS=2 refuses in the FIRST group). Once the group's pass 2 (find -L) is seen walking,
          # <signal> goes to the find's PARENT (parent), which must be a child of the episode (the $( ) subshell that runs scan(),
          # not the episode), or to the walking find itself (find); PASS iff the episode then refuses with <needle> within 15 s. Under the trap's `exit 130` as `exit 0` (kent's read
          # of #511, LOW), the killed find's buffered hit is lost and the planted file passes to the later frozenA refusal.
  local B="$R/$1/bench" V="$R/$1/views" e f s k n out
  clean "$V"; mkdir -p "$B" "$R/$1/far/C"
  if [ "$3" = bench ]; then mkdir -p "$B/state/ep-1/eptree" "$R/$1/outside/lib"; : > "$R/$1/outside/lib/C.lean"
    ln -s "$R/$1/outside" "$B/state/ep-1/eptree/lib"; dag "$B/state/ep-1/eptree"; n="find -L $B "
  else : > "$R/$1/far/C/canonical.lean"; dag "$V/.pristine-cache" 16; ln -s "$R/$1/far" "$V/.pristine-cache/problem_7"; n="find -L $V/.pristine-cache "; fi
  printf 'a0\n' | env BENCH="$B" H="$H" CFG="$R/cfg" EPROOT="$R/work" LEANPROJ="$LP" VIEWS="$V" CLAUDE_BIN=/usr/bin/true GT_SCAN_SECS=60 \
    perl -e '$SIG{INT} = "DEFAULT"; setpgrp(0, 0); exec @ARGV' bash "$H/s2lean/episode_s2.sh" 31 A --dry > "$R/$1.out" 2>&1 & e=$!
  f=""; for k in $(seq 1 300); do f=$(walker "$n"); [ -n "$f" ] && break; kill -0 "$e" 2>/dev/null || break; sleep 0.2; done
  s=$( [ -n "$f" ] && ps -o ppid= -p "$f" | tr -d ' ')
  if [ -z "$f" ] || [ -z "$s" ] || [ "$(ps -o ppid= -p "$s" | tr -d ' ')" != "$e" ]; then fail=$((fail + 1))
    printf 'FAIL %s  %s: no walking [%s...] whose parent is a child of the episode (find %s, parent %s, episode %s)\n' "$1" "$6" "$n" "${f:-none}" "${s:-none}" "$e"
    [ -n "$f" ] && kill "$f" 2>/dev/null; kill -- -"$e" 2>/dev/null; wait "$e" 2>/dev/null; return; fi
  if [ "$4" = find ]; then kill -"$2" "$f"; else kill -"$2" "$s"; fi
  for k in $(seq 1 75); do kill -0 "$e" 2>/dev/null || break; sleep 0.2; done
  kill -0 "$f" 2>/dev/null && kill "$f" 2>/dev/null; kill -- -"$e" 2>/dev/null; wait "$e" 2>/dev/null
  out=$(grep '^REFUSE' "$R/$1.out" | head -1)
  if printf '%s' "$out" | grep -q -F "$5"; then pass=$((pass + 1)); printf 'PASS %s  %s -> %s\n' "$1" "$6" "$out"
  else fail=$((fail + 1)); printf 'FAIL %s  %s: wanted a refusal containing [%s], got [%s]\n' "$1" "$6" "$5" "${out:-no refusal}"; fi
}
SIGNALLED='scan of BENCH and VIEWS did not finish: stopped by a signal'
sub G20 INT bench parent "$SIGNALLED" 'SIGINT to the $( ) subshell of the BENCH/VIEWS scan while pass 2 walks, a linked C.lean under BENCH'
sub G21 TERM bench parent "$SIGNALLED" 'SIGTERM to the $( ) subshell of the BENCH/VIEWS scan while pass 2 walks, a linked C.lean under BENCH'
sub G22 TERM pc parent 'pristine-cache scan did not finish: stopped by a signal' 'SIGTERM to the $( ) subshell of the pristine-cache scan while its pass 2 walks'
sub G23 TERM bench find "$SIGNALLED" 'SIGTERM to the walking find alone (pass 2), a linked C.lean under BENCH'
clean "$R/g24/views"; mkdir -p "$R/g24/bench/state/ep-1/locked"; chmod 000 "$R/g24/bench/state/ep-1/locked"
all=$(printf 'a0\n' | env BENCH="$R/g24/bench" H="$H" CFG="$R/cfg" EPROOT="$R/work" LEANPROJ="$LP" VIEWS="$R/g24/views" CLAUDE_BIN=/usr/bin/true \
      bash "$H/s2lean/episode_s2.sh" 31 A --dry 2>&1); out=$(printf '%s\n' "$all" | grep '^REFUSE' | head -1)
chmod 755 "$R/g24/bench/state/ep-1/locked"
if printf '%s' "$out" | grep -q -F 'scan of BENCH and VIEWS did not finish: find failed' && printf '%s' "$all" | grep -q -F 'locked: Permission denied'
then pass=$((pass + 1)); printf 'PASS G24  an unreadable dir under BENCH -> %s, and find'"'"'s own message reached the output\n' "$out"
else fail=$((fail + 1)); printf 'FAIL G24  an unreadable dir under BENCH: wanted a find-failed refusal and find'"'"'s Permission denied, got [%s], stderr %s\n' \
  "${out:-no refusal}" "$(printf '%s' "$all" | grep -c -F 'Permission denied')"; fi
named() {   # named <id> <path under the arm's root: views/... or bench/...> <needle> <what>: one planted file beside clean views
  clean "$R/$1/views"; mkdir -p "$(dirname "$R/$1/$2")"; : > "$R/$1/$2"; run "$1" "$R/$1/bench" "$R/$1/views" "$3" "$4"; }
named G25 views/problem_7/c.lean "$GT" 'a c.lean (lower case) in VIEWS'
named G26 views/problem_7/Frozen.Json "$GT" 'a Frozen.Json in VIEWS'
named G27 bench/state/ep-1/eptree/.C.lean.Ab12Cd "$GT" 'an rsync temp .C.lean.Ab12Cd under BENCH'
named G28 views/problem_7/C.lean.orig "$GT" 'a C.lean.orig in VIEWS'
named G29 views/problem_7/frozen.json.bak "$GT" 'a frozen.json.bak in VIEWS'
named G30 views/problem_7/.frozen.json.x1Y2z3 "$GT" 'an rsync temp .frozen.json.x1Y2z3 in VIEWS'
named G31 views/.pristine-cache/problem_7/.lake/B/Canonical.lean "$PC" 'a B/Canonical.lean in a REAL .lake in the pristine cache (pass 1 only)'
clean "$R/g32/views"; mkdir -p "$R/g32/bench/state/ep-1/eptree"
for n in Basic.lean ABC.lean C.olean C.ilean Clean.lean frozen.jsonl myfrozen.json frozenA.json.bak; do : > "$R/g32/views/problem_31/$n"; : > "$R/g32/bench/state/ep-1/eptree/$n"; done
run G32 "$R/g32/bench" "$R/g32/views" "$LATER" 'near-miss names (Basic.lean ABC.lean C.olean C.ilean Clean.lean frozen.jsonl myfrozen.json frozenA.json.bak)'
clean "$R/g33/views"; mkdir -p "$R/g33/views/.pristine-cache" "$R/g33/far/C"; : > "$R/g33/far/C/Canonical.lean"; ln -s "$R/g33/far" "$R/g33/views/.pristine-cache/problem_7"
run G33 "$R/g33/bench" "$R/g33/views" "$PC" 'a C/Canonical.lean through a link in the pristine cache (pass 2 only)'
named G34 views/problem_31/.lake/x/c.lean "$GT" 'a c.lean in a REAL .lake dir in VIEWS (pass 1 only)'
clean "$R/g35/views"; mkdir -p "$R/g35/bench/state/ep-1/eptree" "$R/g35/outside/lib"; : > "$R/g35/outside/lib/c.lean"; ln -s "$R/g35/outside" "$R/g35/bench/state/ep-1/eptree/lib"
run G35 "$R/g35/bench" "$R/g35/views" "$GT" 'a c.lean through a dir link under BENCH (pass 2 only)'
mkdir -p "$R/ls36" "$R/far36"; cp -R "$LP" "$R/ls36/clever"; : > "$R/far36/problem_3.lean"; ln -s "$R/far36/problem_3.lean" "$R/ls36/notes.lean"
clean "$R/g36/views"; LPX="$R/ls36/clever" run G36 "$R/g36/bench" "$R/g36/views" 'a symlink under' 'a link under LS_ROOT (named notes.lean) to a problem_3.lean (row 191)'
mkdir -p "$R/ls37"; cp -R "$LP" "$R/ls37/clever"; mkdir -p "$R/ls37/clever/.lake/packages/foo"; ln -s "$R/far36" "$R/ls37/clever/.lake/packages/foo/lnk"
clean "$R/g37/views"; LPX="$R/ls37/clever" run G37 "$R/g37/bench" "$R/g37/views" "$LATER" 'a link inside .lake/packages (allowed: the packages carry their own)'
locked() {   # locked <id> <dir to make mode 000> <needle> <what> [LEANPROJ]: PASS iff the episode refuses with <needle> and find's
             # own "Permission denied" naming that dir reaches the output (G24's shape); BENCH and VIEWS under $R/<id, lower case>
  local all out d; d=$(printf '%s' "$1" | tr 'A-Z' 'a-z'); mkdir -p "$2" "$R/$d/bench"; clean "$R/$d/views"; chmod 000 "$2"
  all=$(printf 'a0\n' | env BENCH="$R/$d/bench" H="$H" CFG="$R/cfg" EPROOT="$R/work" LEANPROJ="${5:-$LP}" VIEWS="$R/$d/views" CLAUDE_BIN=/usr/bin/true \
        bash "$H/s2lean/episode_s2.sh" 31 A --dry 2>&1); out=$(printf '%s\n' "$all" | grep '^REFUSE' | head -1)
  chmod 755 "$2"
  if printf '%s' "$out" | grep -q -F "$3" && printf '%s' "$all" | grep -q -F "$(basename "$2"): Permission denied"
  then pass=$((pass + 1)); printf 'PASS %s  %s -> %s, and find'"'"'s own message reached the output\n' "$1" "$4" "$out"
  else fail=$((fail + 1)); printf 'FAIL %s  %s: wanted a refusal containing [%s] and find'"'"'s Permission denied, got [%s]\n' "$1" "$4" "$3" "${out:-no refusal}"; fi
}
mkdir -p "$R/ls38"; cp -R "$LP" "$R/ls38/clever"; ln -s "$R/far36/problem_3.lean" "$R/ls38/clever/.lake/build/notes.lean"
clean "$R/g38/views"; LPX="$R/ls38/clever" run G38 "$R/g38/bench" "$R/g38/views" 'a symlink under' 'a link in the shared project'"'"'s .lake/build to a problem_3.lean (LOW)'
mkdir -p "$R/ls39/x/.lake/packages"; cp -R "$LP" "$R/ls39/clever"; ln -s "$R/far36/problem_3.lean" "$R/ls39/x/.lake/packages/notes.lean"
clean "$R/g39/views"; LPX="$R/ls39/clever" run G39 "$R/g39/bench" "$R/g39/views" 'a symlink under' 'a link in ANOTHER dir'"'"'s .lake/packages under LS_ROOT (NOTE 2)'
mkdir -p "$R/ls40"; cp -R "$LP" "$R/ls40/clever"
locked G40 "$R/ls40/locked" 'scan of '"$R"'/ls40 did not finish: find failed' 'an unreadable dir under LS_ROOT (NOTE 2)' "$R/ls40/clever"
mkdir -p "$R/ls41/x"; cp -R "$LP" "$R/ls41/clever"; : > "$R/ls41/x/problem_3.lean"
clean "$R/g41/views"; LPX="$R/ls41/clever" run G41 "$R/g41/bench" "$R/g41/views" 'solution-bearing file under' 'a problem_3.lean (a real file) under LS_ROOT, outside the project'
locked G42 "$R/g42/bench/state/ep-1/.lake/locked" 'scan of BENCH and VIEWS did not finish: find failed' 'an unreadable dir inside a REAL .lake under BENCH (pass 1 alone; NOTE 1)'
mkdir -p "$R/far43/human_eval" "$R/ls43"; : > "$R/far43/problem_3.lean"; cp -R "$LP" "$R/ls43/clever"; ln -s "$R/far43" "$R/ls43/clever/.lake/packages"
clean "$R/g43/views"; LPX="$R/ls43/clever" run G43 "$R/g43/bench" "$R/g43/views" 'a symlink under' 'the project'"'"'s .lake/packages is itself a link (LOW)'
gl() {   # gl <id> <project dir name> [sibling, default pz] [note]: a project whose path holds a glob character, beside a sibling
         # whose .lake/packages holds G36's link
  local n=${1#G} s=${3:-pz}; mkdir -p "$R/ls$n/$s/.lake/packages"; cp -R "$LP" "$R/ls$n/$2"; ln -s "$R/far36/problem_3.lean" "$R/ls$n/$s/.lake/packages/notes.lean"
  clean "$R/g$n/views"; LPX="$R/ls$n/$2" run "$1" "$R/g$n/bench" "$R/g$n/views" 'a symlink under' "a project named $2 beside $s, whose .lake/packages holds a link (${4:-NOTE 1})"; }
gl G44 'p*'; gl G45 'p?'; gl G46 'p[z]'; gl G47 'p\z'
gl G51 'p**' 'p*qz' 'sed without g escapes the first * only'
gl G52 'p*q*' 'p*qz' 'an escape of the first glob run only'; gl G53 'p?q?' 'p?qz' 'an escape of the first glob run only'
glo() {   # glo <id> <project dir name>: a project whose path holds a glob character, with G37's link in its OWN .lake/packages
  local n=${1#G}; mkdir -p "$R/ls$n"; cp -R "$LP" "$R/ls$n/$2"; mkdir -p "$R/ls$n/$2/.lake/packages/foo"; ln -s "$R/far36" "$R/ls$n/$2/.lake/packages/foo/lnk"
  clean "$R/g$n/views"; LPX="$R/ls$n/$2" run "$1" "$R/g$n/bench" "$R/g$n/views" "$LATER" "a project named $2 with a link in its OWN .lake/packages (allowed; kent's read of #514, NOTE 1)"; }
glo G54 'p*'; glo G55 'p?'; glo G56 'p[z]'; glo G58 'p\z'
NL=$'\n'; NLW='holds a newline'
mkdir -p "$R/ls59/p/.lake/packages" "$R/ls60/q$NL" "$R/ls60/q"; ln -s "$R/far36/problem_3.lean" "$R/ls59/p/.lake/packages/notes.lean"; : > "$R/ls60/q$NL/problem_3.lean"
cp -R "$LP" "$R/ls59/p$NL"; cp -R "$LP" "$R/ls60/q$NL/clever"; cp -R "$LP" "$R/ls60/q/clever"; ln -s "$R/ls59/p$NL" "$R/ls59-link"
clean "$R/g59/views"; LPX="$R/ls59/p$NL" run G59 "$R/g59/bench" "$R/g59/views" "$NLW" 'a project named p<newline> beside p, whose .lake/packages holds a link'
clean "$R/g60/views"; LPX="$R/ls60/q$NL/clever" run G60 "$R/g60/bench" "$R/g60/views" "$NLW" 'a project in a folder named q<newline> that holds a problem_3.lean, beside q'
clean "$R/g61/views"; LPX="$R/ls59-link" run G61 "$R/g61/bench" "$R/g61/views" "$NLW" 'a link that leads to the project named p<newline>'
mkdir -p "$R/a57*/other/clever/.lake/packages"; cp -R "$LP" "$R/a57*/clever"; ln -s "$R/far36/problem_3.lean" "$R/a57*/other/clever/.lake/packages/notes.lean"
clean "$R/g57/views"; LPX="$R/a57*/clever" run G57 "$R/g57/bench" "$R/g57/views" '/a57*/other/clever/.lake/packages/notes.lean -> ' \
  'an ancestor named a57* holding the project and another project'"'"'s .lake/packages with a link (kent'"'"'s read of #515, LOW)'
mkdir -p "$R/ls48/human_eval"; cp -R "$LP" "$R/ls48/clever"
clean "$R/g48/views"; LPX="$R/ls48/clever" run G48 "$R/g48/bench" "$R/g48/views" 'solution-bearing file under' 'a real human_eval/ dir under LS_ROOT (M1)'
mkdir -p "$R/ls49/sample_examples"; cp -R "$LP" "$R/ls49/clever"
clean "$R/g49/views"; LPX="$R/ls49/clever" run G49 "$R/g49/bench" "$R/g49/views" 'solution-bearing file under' 'a real sample_examples/ dir under LS_ROOT (M1)'
mkdir -p "$R/ls50"; cp -R "$LP" "$R/ls50/clever"; mkdir -p "$R/ls50/clever/.lake/packages_old"; ln -s "$R/far36/problem_3.lean" "$R/ls50/clever/.lake/packages_old/notes.lean"
clean "$R/g50/views"; LPX="$R/ls50/clever" run G50 "$R/g50/bench" "$R/g50/views" 'a symlink under' 'a link in the project'"'"'s .lake/packages_old, a sibling of the pruned dir (M2)'
find -L "$D" -name .lake -prune -o -name C.lean -print > /dev/null 2>&1 & c=$!; sleep 5
kill -0 "$c" 2>/dev/null && ctl=walking || ctl=ended; kill "$c" 2>/dev/null; wait "$c" 2>/dev/null
if [ "$ctl" = walking ] && [ "$el13" -le $(( el0 + 5000 )) ]; then pass=$((pass + 1)); printf 'PASS G19  G13 bounded: %s ms against G0 %s ms + 5000; an unbounded walk of its DAG still walking at 5 s\n' "$el13" "$el0"
else fail=$((fail + 1)); printf 'FAIL G19  G13 took %s ms against G0 %s ms + 5000; the control walk (unbounded) %s at 5 s\n' "$el13" "$el0" "$ctl"; fi
echo "selftest_gt_refusal: $pass of $((pass + fail)) PASS, $fail FAIL"
[ "$fail" = 0 ]
