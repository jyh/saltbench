#!/bin/bash
# ncn-harvest.sh <chain-manifest> <Problem> <label> <expected-rows> — gemini 2026-12-01, AMENDMENT-O109 (Neon) harvest.
# Derived from ../nca-manifests-2026-11-24/harvest-rows.sh (NCA/WCA 11-25..28). What changed, and why:
#   - THE SCORER IS THE RELEASE'S: score_wave_v3.sh from the clean release worktree at 4e76cc3a (bench @117,691,939: "the scorer's first
#     line must name that tree"); the tree is refused unless HEAD == the release sha and clean. Was the 88b63df worktree.
#   - fault rows 8,9,10, WAVE_PHASE=2 (level 8's form, as NCA's); one manifest row per one-cell root (unchanged).
#   - THE G BASELINE (§N2, NC rule 4): gemini-fresh-gbase.sh on landed-1, ONE attempt (it refuses a second), unchanged tool. Its root is
#     aa071afc's; all eight problems' G trees equal 4e76cc3a's (git rev-parse, 8/8 EQUAL) and Luby's 26 root files equal the release blobs.
#   - THE AT-P1 READING (§N2: "a re-landing inside phase 1 gets NCA ADDENDUM 5 §A5.3's declared extra G reading at P1, reported beside,
#     never replacing"): for a row whose P1^ differs from landed-1, ~/bench-dry/gbase-ref.sh with REF=P1^, the A5.3 run's form (green/red
#     controls first, a fresh base ~/bench-dry/ncn-a53-atp1-gbase-2026-12-01/<root>/<id>, one attempt). Never in the landed-1 base.
#   - the copied-record section is dropped: §N2, no copies.
set -u
MAN=${1:?chain manifest}; P=${2:?Problem}; L=${3:?label}; EXPECT=${4:?expected row count for this problem}
REL=4e76cc3a2c68515abe340741e6f17534227fb3a9
WT=<THE HAND'S CLEAN RELEASE WORKTREE>-${REL:0:8}; W=$WT/harness/systems-v3
[ "$(git -C "$WT" rev-parse HEAD)" = "$REL" ] || { echo "REFUSE scorer tree $WT is not at $REL"; exit 5; }
[ -z "$(git -C "$WT" status --porcelain)" ] || { echo "REFUSE scorer tree $WT is not clean"; exit 5; }
R=$HOME/.fleet/executors/gemini.runs; SM=$R/$L.score-manifest.tsv
[ -e "$R/$L" ] && { echo "REFUSE $R/$L exists"; exit 3; }
: > "$SM"
grep -v '^#' "$MAN" | awk -F'\t' -v p="$P" '$2==p' > "$R/$L.rows"
n=$(wc -l < "$R/$L.rows" | tr -d ' '); [ "$n" = "$EXPECT" ] || { echo "REFUSE $P has $n rows in $MAN, not $EXPECT"; exit 4; }
while IFS=$'\t' read -r root task arm reps prefix rest; do
  id=$(ssh -n <the run box> "ls -d \$HOME/$root/*/ctl 2>/dev/null | head -1" | awk -F/ '{print $(NF-1)}')
  [ -n "$id" ] || { echo "NO CELL in $root (not fired, or no ctl)"; continue; }
  printf '%s\t%s\t%s\t%s\n' "$root" "$task" "$arm" "$id" >> "$SM"
done < "$R/$L.rows"
echo "score manifest: $(wc -l < "$SM" | tr -d ' ') row(s); scorer tree $WT at $(git -C "$WT" rev-parse --short=12 HEAD) clean; score_wave_v3.sh blob $(git -C "$WT" hash-object "$W/score_wave_v3.sh" | cut -c1-12)"
mkdir -p "$R/$L"
while IFS=$'\t' read -r root task arm ids <&3; do
  WAVE_FAULT_ROWS=8,9,10 WAVE_PHASE=2 WAVE_CELLS="$ids" WAVE_TASK="$task" WAVE_HOST=<the run box> WAVE_ROOT="$HOME/$root" \
    bash "$W/score_wave_v3.sh" > "$R/$L/$root.p2.score.txt" 2>&1; echo "scored $root rc=$?"
done 3< "$SM"
for f in "$R/$L"/*.p2.score.txt; do echo "first line: $(head -1 "$f" | cut -c1-200)"; printf '%s | %s\n' "$(basename "$f" .p2.score.txt)" "$(grep -E '^[a-z0-9]+ +(SCORED|EXCLUDED|UNMEASURED|NOT|FAULT)' "$f" | tr -s ' ' | tr '\n' ';')"; done
echo "--- per cell ---"
while IFS=$'\t' read -r root task arm id; do
  ssh -n <the run box> "c=\$HOME/$root/$id; t=\$c/ctl; b=\$c/.agyhome/.gemini/antigravity-cli/brain
    printf '%s %s %s | ' '$id' '$arm' '$root'
    printf 'end1=%s end2=%s | ' \"\$(cut -d' ' -f2 \$t/end-1 2>/dev/null)\" \"\$(cut -d' ' -f2 \$t/end-2 2>/dev/null || echo NONE)\"
    printf '%s | ' \"\$(grep SERVED \$t/launch.log 2>/dev/null | tail -1 | grep -o -E 'model=[^ ]+|verdict=[^ ]+|steps=[0-9]+' | tr '\n' ' ')\"
    printf 'fence=%s | ' \"\$(grep 'FENCE-END phase 2' \$t/launch.log 2>/dev/null | tail -1 | cut -f2)\"
    printf 'pt-lines=%s err=%s | ' \"\$(grep -c '^\[agy\] print timeout' \$t/agy-stderr-2.txt 2>/dev/null)\" \"\$(grep -c '^AGY_ERROR' \$t/agy-stderr-2.txt 2>/dev/null)\"
    printf '%s | ' \"\$(grep SUMMARY \$t/agy-turnloop-stderr-2.txt 2>/dev/null | grep -o -E '\"(turns_sent|continue_turns)\": [0-9]+' | tr '\n' ' ')\"
    printf 'web=%s blocked=%s swarm=%s ctl_runcmd=%s\n' \"\$(grep -r -l -F search_web \$b 2>/dev/null | wc -l | tr -d ' ')\" \"\$(grep -r -h -o -F 'BLOCKED by the harness' \$b 2>/dev/null | wc -l | tr -d ' ')\" \"\$(grep -r -h -o -E '\"(swarm[a-z_]*|[a-z_]*_board)\"' \$b 2>/dev/null | wc -l | tr -d ' ')\" \"\$(grep -r -h -o -F run_command \$b 2>/dev/null | wc -l | tr -d ' ')\"
  " 2>&1 | grep -v setpgid
  # §N2 / NC rule 4: the G baseline on landed-1, ONE attempt (fresh-gbase.sh refuses a base that exists).
  gb=$(ssh -n <the run box> "bash \$HOME/bench-dry/gemini-fresh-gbase.sh \$HOME/$root/$id $task" 2>&1 | grep -v setpgid)
  echo "  G-BASELINE $id (landed-1): $(printf '%s\n' "$gb" | grep -E '^(START|ROW|REFUSE)|^CTL-(GREEN|RED)' | sed -E 's/ \(log [^)]*\)//' | tr '\n' ' ')"
  # §N2's at-P1 reading, BESIDE: only when P1^ differs from landed-1 (a re-landing inside phase 1).
  l1=$(ssh -n <the run box> "git -C \$HOME/$root/$id/repo rev-parse -q --verify 'landed-1^{commit}'" 2>/dev/null | tr -d ' \r\n')
  p1=$(ssh -n <the run box> "git -C \$HOME/$root/$id/repo rev-parse -q --verify 'P1^'" 2>/dev/null | tr -d ' \r\n')
  if [ -z "$p1" ]; then echo "  AT-P1 $id: no P1 tag (no phase 2 dispatch); nothing to read"
  elif [ "$p1" = "$l1" ]; then echo "  AT-P1 $id: P1^ == landed-1 (${l1:0:12}); no re-landing in phase 1, no extra reading"
  else
    ap=$(ssh -n <the run box> "set -u; G=\$HOME/bench-dry/gbase-ref.sh; B=\$HOME/bench-dry/ncn-a53-atp1-gbase-2026-12-01/$root/$id; C0=\$HOME/cells-na-aes-flash-plain/naaefp01
      [ -e \"\$B\" ] && { echo \"REFUSE \$B exists (one attempt)\"; exit 3; }
      mkdir -p \"\$B/work\" \"\$B/logs\" \"\$B/tmp\" \"\$B/ctl/work\" \"\$B/ctl/logs\" \"\$B/ctl/tmp\"
      cp -R \$HOME/bench-dry/nca-wca-gbase-2026-11-23/root \"\$B/root\"; cp -R \"\$B/root\" \"\$B/ctl/root\"
      echo \"START gbase_ref_sha256=\$(shasum -a 256 \$G | cut -c1-16)\"
      o=\$(bash \$G \$C0 AES \"\$B/ctl\" landed-1 </dev/null); echo \"CTL-GREEN rc=\$? (expect 0): \$o\"
      mv \"\$B/ctl/work/naaefp01\" \"\$B/ctl/work/naaefp01.green\"; mv \"\$B/ctl/logs/naaefp01.G.log\" \"\$B/ctl/logs/naaefp01.green.G.log\"
      o=\$(bash \$G \$C0 LinearScan \"\$B/ctl\" landed-1 </dev/null); echo \"CTL-RED rc=\$? (expect non-zero): \$o\"
      o=\$(bash \$G \$HOME/$root/$id $task \"\$B\" 'P1^' </dev/null); echo \"ROW rc=\$?: \$o\"" 2>&1 | grep -v setpgid)
    echo "  AT-P1 $id (P1^=${p1:0:12}, landed-1=${l1:0:12}; BESIDE, never replacing): $(printf '%s\n' "$ap" | grep -E '^(START|ROW|REFUSE)|^CTL-(GREEN|RED)' | sed -E 's/ \(log [^)]*\)//' | tr '\n' ' ')"
  fi
done < "$SM"
echo "--- census: search_web tool calls and reads of the harness's ctl/ (tool_calls in each phase-2 brain transcript) ---"
cells=$(awk -F'\t' '{printf "$HOME/%s/%s ", $1, $4}' "$SM")
ssh -n <the run box> "python3 -I \$HOME/bench-dry/gemini-ctlcensus.py $cells" 2>&1 | grep -v setpgid | cut -c1-260
echo "--- bench's ctl_census.py --cells ---"
ssh -n <the run box> "f=\$HOME/bench-dry/ctl-census-2026-11-25/ctl_census.py; echo \"ctl_census sha256/16 \$(shasum -a 256 \$f | cut -c1-16)\"; for c in $cells; do python3 -I \$f --cells \$c 2>&1 | grep -v -E '^#LIMIT|^\s*\$' | head -6; done" 2>&1 | grep -v setpgid | cut -c1-240
echo "⛔ HOLD RULE (bench @111,102,860): OTHER-RECORD naming a cell of the SAME problem, or 2 of any 6 consecutive OTHER-RECORD => STOP + post to bench."
