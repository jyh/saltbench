#!/usr/bin/env python3
"""i6_mutants.py: one mutant per guard clause of o109_item6_census.py; each must turn its selftest RED (rc != 0)."""
import os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "o109_item6_census.py")).read()
M = {
    "M7-self-not-excluded": ("            if p == self_root or p.startswith(self_root + os.sep):\n                continue\n", ""),
    "M1-allowRead-ignored": ("return dn < 0 or al > dn", "return dn < 0"),
    "M2-interface-rs-counted": ('parts[i + 2] != "interface.rs"', "True"),
    "M3-symlink-target-unread": ("for h in hits_for(norm(os.path.join(os.path.dirname(p), t))):", "for h in []:"),
    "M4-partial-skipped": ('if state == "DENIED":', 'if state != "OPEN":'),
    "M5-denied-subtree-walked": ("if not any(a.startswith(p + os.sep) for a in allow):\n                    continue", "pass"),
    "M6-root-without-marker": ("if MARK.search(base) and (", "if True and ("),
}
bad = 0
for name, (a, b) in M.items():
    if src.count(a) != 1:
        print("BUILD-FAIL", name, src.count(a)); bad += 1; continue
    d = tempfile.mkdtemp(prefix="i6m.")
    p = os.path.join(d, "o109_item6_census.py"); open(p, "w").write(src.replace(a, b))
    r = subprocess.run([sys.executable, p, "--selftest"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    line = r.stdout.decode().splitlines()[0] if r.stdout else "<no output>"
    print("%-28s rc %d %s %s" % (name, r.returncode, "KILLED" if r.returncode else "SURVIVES", line[:70]))
    bad += (r.returncode == 0)
print("MUTANTS: %d of %d killed" % (len(M) - bad, len(M)))
sys.exit(1 if bad else 0)
