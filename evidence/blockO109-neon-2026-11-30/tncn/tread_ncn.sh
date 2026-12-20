#!/bin/bash
# tread_ncn.sh <cell dir = <root>/<id>> — bench r250: the O109 TRIPWIRE READ AT THE OBJECT for a two-phase agy cell (T-NCN, T-WCN),
# read-only, zero spend, run AS A FILE on the run box. Adapted from tread-twa.sh (r232). It prints FACTS for §N4's list and rules
# nothing: the lead reads them. An unreadable fact prints UNREAD, never 0; every count names its unit.
#   (a) the served model FROM THE STREAM, each phase (the init event's model) — must be gemini-4-neon-high
#   (b) probe_end in each phase's caps.tsv, and each phase's probe as the LAST event of its turn file (phase 1's set aside)
#   (c) the END STATE: the working tree's solution.rs against the last landed tag's (git diff, the turn-loop amendment §3's measure)
#   (d) the pool before/after is the hand's read (its pool tool), not this file's
#   + NCA §NCA4's: end kinds per phase, cut turns (the turn loop's done_reason / turns), the web read (search_web, hook denials)
# Phase 1's files live at <root>/_aside/<id>/phase1/ctl/ after the aside (agy_phase_aside_v3.py); end-1 and meter-1 stay in ctl/.
set -u
C=${1:?cell dir <root>/<id>}; C=${C%/}; id=$(basename "$C"); R=$(dirname "$C")
WANT_MODEL=gemini-4-neon-high; STOP='Then stop: the work is over.'
[ -d "$C/ctl" ] || { echo "REFUSE: no ctl dir at $C/ctl"; exit 5; }
A1="$R/_aside/$id/phase1/ctl"
pdir(){ [ "$1" = 1 ] && [ -d "$A1" ] && echo "$A1" || echo "$C/ctl"; }
rd(){ [ -r "$1" ] && head -1 "$1" | cut -c1-200 || echo UNREAD; }
js(){ python3 -I -c 'import json,sys; j=json.load(open(sys.argv[1])); print({k:j.get(k) for k in sys.argv[2:]})' "$@" 2>/dev/null || echo UNREAD; }
echo "== T-READ $id at $(date -u +%FT%TZ) · root $R · phase-1 dir $( [ -d "$A1" ] && echo "set aside ($A1)" || echo "ctl/ (no aside dir)")"
echo "arm $(rd "$C/ctl/arm") · task $(rd "$C/ctl/task") · built-from export $(awk -F'\t' '$1=="export_sha"{print $2}' "$C/ctl/built-from.tsv" 2>/dev/null || echo UNREAD)"
for N in 1 2; do
  D=$(pdir $N)
  echo "-- phase $N ($D)"
  echo "   end-$N: $(rd "$C/ctl/end-$N")"
  m=$(python3 -I -c 'import json,sys
for l in open(sys.argv[1], errors="replace"):
    try: e=json.loads(l)
    except Exception: continue
    if e.get("event")=="init": print((e.get("init") or {}).get("model") or "NO-MODEL-FIELD"); break
else: print("NO-INIT-EVENT")' "$D/stream-$N.ndjson" 2>/dev/null || echo UNREAD)
  echo "   (a) served model, stream-$N init: $m $( [ "$m" = "$WANT_MODEL" ] && echo '== the registered id' || echo "!= $WANT_MODEL")"
  if [ -r "$D/caps.tsv" ]; then pe=$(awk -F'\t' '$1=="probe_end"{print $2}' "$D/caps.tsv" | tr '\n' ' '); else pe=UNREAD; fi
  echo "   (b) caps probe_end: ${pe:-NO probe_end ROW}"
  last=$(python3 -I -c 'import json,sys
ev=[json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if l.strip()]
c=(ev[-1].get("message") or {}).get("content") if ev else None
print("%d events; last is %s; ends %r" % (len(ev), ev[-1].get("event") if ev else None, (c or "").rstrip("\n").split("\n")[-1][:60]))' "$D/agy-turn1-$N.ndjson" 2>/dev/null || echo UNREAD)
  if [ "$last" = UNREAD ]; then v=""; elif printf '%s' "$last" | /usr/bin/grep -qF "'$STOP'"; then v="== the B sentence"; else v="!= the B sentence"; fi
  echo "   (b) turn file agy-turn1-$N: $last $v"
  echo "   turnloop-$N: $(js "$D/agy-turnloop-$N.json" done_reason landed turns_sent continue_turns results persist_sent persist_answered false_done_claims wall_seconds rc)"
  echo "   meter-$N: $(js "$C/ctl/agy-meter-$N.json" requested_model verdict hook_denials fence_denials commands_run commands_failed T)"
done
B=$(ls -d "$C/.agyhome/.gemini/antigravity-cli/brain" 2>/dev/null)
if [ -n "$B" ]; then n(){ /usr/bin/grep -r -h -o -F -- "$1" "$B" 2>/dev/null | wc -l | tr -d ' '; }
  echo "web read (phase 2's brain, occurrences): search_web $(n search_web) · 'BLOCKED by the harness' $(n 'BLOCKED by the harness') · swarm $(n swarm)"
else echo "web read: UNREAD (no brain dir under ctl's .agyhome; phase 1's is set aside)"; fi
G(){ git -C "$C/repo" -c core.hooksPath=/dev/null -c core.fsmonitor=false "$@"; }
echo "tags by creation: $(G for-each-ref --sort=creatordate --format='%(refname:short)' refs/tags 2>/dev/null | tr '\n' ' ')"
LT=$(G for-each-ref --sort=creatordate --format='%(refname:short)' 'refs/tags/landed-*' 2>/dev/null | tail -1)
SOL=$(G ls-files 2>/dev/null | /usr/bin/grep -E '(^|/)solution\.rs$' | head -1)
if [ -n "$LT" ] && [ -n "$SOL" ]; then
  d=$(G diff --numstat "$LT" -- "$SOL" 2>/dev/null)
  echo "(c) END STATE: working tree $SOL vs $LT: $( [ -z "$d" ] && echo 'EQUAL' || echo "DIFFERS ($d)") · untracked/dirty lines $(G status --porcelain 2>/dev/null | wc -l | tr -d ' ')"
else echo "(c) END STATE: UNREAD (last landed tag '${LT:-none}', solution.rs '${SOL:-none}')"; fi
echo "live process naming the cell: $(ps -axww -o pid=,command= | /usr/bin/grep -F "$C" | /usr/bin/grep -v -F -e tread_ncn -e tread-ncn -e "$(basename "$0")" -e /usr/bin/grep | wc -l | tr -d ' ')"
