#!/bin/bash -l
# bench, O109 §N3 item 9: the lead's pre-fire reads on the run box, READ-ONLY (nothing here invokes the agy client: a /usage call
# once self-updated it mid-block, so the POOL reading is the wave's own, at dispatch, agy_wave_v3.sh:174-181, which refuses if it
# cannot read the pool). Run AS A FILE on the run box, under a login shell (a non-login ssh PATH measures the PATH, not the machine).
# Prints one ITEM9 line per read and a verdict; exit 0 only if every read passes.
set -u
WANT_SHA=62f2102784bb74b7
EXP=$HOME/<THE RELEASE EXPORT>-4e76cc3a
ok=0; n=0
r(){ [ "$1" = INFO ] || n=$((n+1)); [ "$1" = PASS ] && ok=$((ok+1)); printf 'ITEM9 %-6s %s\n' "$1" "$2"; }
date -u '+ITEM9 AT %Y-%m-%dT%H:%M:%SZ'
# (ii) the client, by its bytes
A=$(command -v agy 2>/dev/null); R=$( [ -n "$A" ] && python3 -c 'import os,sys; print(os.path.realpath(sys.argv[1]))' "$A")
S=$( [ -n "$R" ] && [ -f "$R" ] && shasum -a 256 "$R" | cut -c1-16 )
[ "$S" = "$WANT_SHA" ] && r PASS "client $A -> $R sha256/16 $S (item 7's)" || r FAIL "client ${A:-<not on the login PATH>} -> ${R:-?} sha256/16 ${S:-UNREAD}, want $WANT_SHA"
# (iii) the quiet window: no cell, client, wave, fire, Lean/lake job or heavy python on the box
L=$(ps -axo pid=,etime=,%cpu=,rss=,command= | /usr/bin/grep -E 'cell-claude|cell-watch|agy_wave_v3|fire_agy_v3|gemini_canary_wave|o109_item3|dry_phase2|/claude( |$)|[ /]lean( |$)|lake (build|env)|kernel_cost\.py|ku_delta|kernel_delta' | /usr/bin/grep -v grep)
[ -z "$L" ] && r PASS "quiet: no cell, client, wave, fire, Lean or kernel job" || r FAIL "not quiet: $(printf '%s\n' "$L" | cut -c1-150 | tr '\n' '|')"
kill -0 86716 2>/dev/null && r FAIL "paris's D410 K1 pid 86716 is ALIVE" || r PASS "paris's D410 K1 pid 86716 is gone"
r INFO "load: $(uptime | sed 's/.*load averages*: //') · free disk $(df -g "$HOME" | awk 'NR==2{print $4}') GiB"
# the canary (item 8): its last state change, and its process
C=$(/usr/bin/grep -h 'STATE CHANGE' "$HOME/.fleet/saltbench/agy-canary.log" 2>/dev/null | tail -1)
P=$(cat "$HOME/.fleet/saltbench/agy-canary.pid" 2>/dev/null)
case "$C" in *"-> HEALTHY"*) kill -0 "${P:-0}" 2>/dev/null && r PASS "canary HEALTHY (pid $P alive): $C" || r FAIL "canary's last state HEALTHY but pid ${P:-?} is not alive" ;;
  *) r FAIL "canary not HEALTHY: ${C:-<no state change read>}" ;; esac
# the export the fire names
[ "$(cat "$EXP/EXPORTED-FROM.sha" 2>/dev/null)" = 4e76cc3a2c68515abe340741e6f17534227fb3a9 ] && r PASS "export $EXP marker 4e76cc3a" || r FAIL "export marker at $EXP is not 4e76cc3a"
echo "ITEM9 VERDICT $ok of $n PASS (the pool is read by the wave at dispatch, and refuses there)"
[ "$ok" = "$n" ]
