#!/bin/bash
# two-faults.sh HARNESS VIEWS VERUS LYNETTE SCRATCH: two faults that only the real toolchain shows, each on its own copy of HARNESS, side by side.
#  1  a file of the checker (rustspan.py) changes three seconds after the kit has started: no record may be left, the old one included
#  2  a checker whose layer 4b counts nothing: the kit makes a record, and the gate has to refuse it, naming the arms
set -u
H="${1:?harness}"; VIEWS="${2:?views}"; VERUS="${3:?verus}"; LYN="${4:?lynette}"; S="${5:?an empty scratch folder}"
export PYTHONDONTWRITEBYTECODE=1
for d in t1 t2; do cp -R "$H" "$S/$d"; echo '{"controls_pass": true}' > "$S/$d.json"; done
cat > "$S/plant.py" <<'P'
import re, sys
q = sys.argv[1]; c = open(q, encoding="utf-8").read(); m = re.search(r"(?m)^def trust\(verus, src, rlimit, seed, timeout, fenced=True\):\n", c); assert m
open(q, "w", encoding="utf-8").write(c[:m.end()] + '    return {k: 0 for k in count_trust("(Function :name (Fun :path \\"task!d.\\") :owning_module \\"task!.\\" :is_external_body false)") or {}}\n' + c[m.end():])
P
python3 "$S/plant.py" "$S/t2/s2rust/check_verus.py" || exit 2
kit() { python3 -B "$S/$1/s2rust/selftest_check_verus.py" "$VIEWS" "$VERUS" "$LYN" --record="$S/$1.json" > "$S/$1.out" 2>&1; echo "rc=$?" >> "$S/$1.out"; }
kit t1 & a=$!; ( sleep 3; printf '\n# changed while the kit runs\n' >> "$S/t1/s2rust/rustspan.py" ) & kit t2 & b=$!
wait $a $b
echo "== 1 changed while it ran"; tail -3 "$S/t1.out"; [ -e "$S/t1.json" ] && echo "a record is there" || echo "no record"
echo "== 2 layer 4b counts nothing"; tail -3 "$S/t2.out" | sed "s|$S|SCRATCH|"; python3 -B "$S/t2/s2rust/controls_gate_verus.py" "$S/t2.json" "$S/t2/s2rust" --quiet
