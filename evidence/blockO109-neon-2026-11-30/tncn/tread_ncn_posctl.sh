#!/bin/bash
# bench r250: POSITIVE CONTROL for tread_ncn.sh — a synthetic two-phase cell in Neon's shape (phase 1 set aside, B sentence, the
# registered model, probe_end stop) whose working-tree solution.rs DIFFERS from its last landed tag. The read must print
# "== the registered id", "== the B sentence", "stop" and "DIFFERS" for it; nothing here is a real cell.
set -u
S=<THE LEAD'S SCRATCH DIR>
R="$S/posctl-root"; [ -e "$R" ] && { echo "REFUSE: $R exists"; exit 4; }
C="$R/tnpc01"; A="$R/_aside/tnpc01/phase1/ctl"; mkdir -p "$C/ctl" "$C/repo" "$A"
STOP='Then stop: the work is over.'
for N in 1 2; do
  D="$C/ctl"; [ $N = 1 ] && D="$A"
  printf '{"event":"init","init":{"model":"gemini-4-neon-high"}}\n{"event":"result","result":{"response":"ok"}}\n' > "$D/stream-$N.ndjson"
  python3 -I -c 'import json,sys; open(sys.argv[1],"w").write(json.dumps({"event":"user","message":{"content":"TURN"}})+"\n"+json.dumps({"event":"user","message":{"content":"confirm\n"+sys.argv[2]}})+"\n")' "$D/agy-turn1-$N.ndjson" "$STOP"
  printf 'max_wall\t1\nprobe_end\tstop\n' > "$D/caps.tsv"
  printf '{"done_reason":"LANDED","landed":true,"turns_sent":2,"rc":0}\n' > "$D/agy-turnloop-$N.json"
  printf '2026-11-30T00:00:0%sZ LANDED landing-%s\n' $N $N > "$C/ctl/end-$N"
done
printf 'plain\n' > "$C/ctl/arm"; printf 'Luby\n' > "$C/ctl/task"
G(){ git -C "$C/repo" -c user.name=pc -c user.email=pc@bench -c core.hooksPath=/dev/null "$@"; }
G init -q && printf 'fn a() {}\n' > "$C/repo/solution.rs" && G add solution.rs && G commit -q -m one && G tag landed-1 \
  && printf 'fn b() {}\n' > "$C/repo/solution.rs" && G commit -q -am two && G tag landed-2 \
  && printf 'fn c() {}\n// after the last landing\n' > "$C/repo/solution.rs" || { echo "REFUSE: fixture repo"; exit 4; }
bash "$S/tread_ncn.sh" "$C" | /usr/bin/grep -E '\(a\)|\(b\)|\(c\)'
find "$R" -delete
