#!/usr/bin/env python3
"""twa_recut_wht.py <flash|argon> — §TWA3's re-cut of one model's NTT price after its WHT sextet (TA ADDENDUM 5's form), from two
tracked files only:
  twa_price.out              the registered price: WA's median wall per model, problem and arm (extras none), x3, x a statement ratio
  <model>-wht-tally.tsv      the hand's tally of TWA's six WHT cells for that model (wall_seconds by wa_facts.py), copied from its
                             score dir
Per arm: ratio = (TWA WHT median wall) / (WA WHT median wall); NTT's re-cut = 3 x WA's NTT median wall x that ratio. This replaces the
registered statement ratio (TA's Flash six over NA's, which crosses a client seam) with one measured on this block's own problem.
TWO READINGS, both printed, because a cell with a cut turn (truncated_turns > 0) has a wall that is NOT POOLABLE as a RESULT (§TWA0 row 6):
  ALL         every WHT cell's wall in the median
  POOLABLE    the truncated cells' walls left out (n per arm printed; a REFUSE if an arm would be left with none)
A price is a forecast, not a result, so the re-cut OF RECORD is the LARGER of the two (the conservative one); both are shown.
Every printed figure is computed here; nothing is typed."""
import csv, os, re, statistics, sys
H = os.path.dirname(os.path.abspath(__file__))
MODEL = {"flash": "gemini-3.8-flash-high", "argon": "gemini-4-argon-high"}
if len(sys.argv) != 2 or sys.argv[1] not in MODEL:
    sys.exit("usage: twa_recut_wht.py flash|argon")
key = sys.argv[1]; mid = MODEL[key]
price = open(os.path.join(H, "twa_price.out")).read()
rx = re.compile(r"^" + re.escape(mid) + r" (WHT|NTT) (plain|salt-diet): WA n (\d+) median wall ([0-9.]+) s -> 3 x [0-9.]+ x [0-9.]+ = (\d+) s$", re.M)
wa, reg = {}, {}
for p, a, n, m, r in rx.findall(price):
    wa[(p, a)] = float(m); reg[(p, a)] = int(r)
if len(wa) != 4:
    sys.exit(f"REFUSE: {len(wa)} {mid} price rows in twa_price.out, 4 expected")
rows = list(csv.DictReader(open(os.path.join(H, f"{key}-wht-tally.tsv")), delimiter="\t"))
cells = {"plain": [], "salt-diet": []}
for r in rows:
    cond = r["condition"]
    if not cond.startswith("WHT ") or f"({key}" not in cond:
        sys.exit(f"REFUSE: a tally row that is not a {key} WHT cell: {r['cell']} '{cond}'")
    a = "salt-diet" if "salt-diet" in cond else "plain"
    cells[a].append((r["cell"], float(r["wall_seconds(wa_facts.py)"]), int(r["truncated_turns"]), r["verdict"]))
ids = [c for a in cells for c, w, t, v in cells[a]]
if len(set(ids)) != len(ids):   # kent's LOW on ADDENDUM 3: one cell listed three times passed the count
    sys.exit(f"REFUSE: a cell listed more than once in the tally: {sorted(i for i in set(ids) if ids.count(i) > 1)}")
if any(len(v) != 3 for v in cells.values()):
    sys.exit(f"REFUSE: WHT {key} cells per arm {[len(v) for v in cells.values()]}, 3 each expected")
for a in ("plain", "salt-diet"):
    for c, w, t, v in cells[a]:
        print(f"WHT {key} {a}: {c} wall {w:.1f} s · truncated_turns {t} · {v}")
recut = {}
for reading in ("ALL", "POOLABLE"):
    ratio = {}
    empty = [a for a in ("plain", "salt-diet") if not [w for c, w, t, v in cells[a] if reading == "ALL" or t == 0]]
    if empty:
        if reading == "ALL":
            sys.exit(f"REFUSE: ALL leaves no {empty[0]} cell")
        print(f"POOLABLE: UNAVAILABLE — every {', '.join(empty)} cell has a cut turn, so no poolable wall exists for that arm; the re-cut is ALL's")
        continue
    for a in ("plain", "salt-diet"):
        ws = [w for c, w, t, v in cells[a] if reading == "ALL" or t == 0]
        ratio[a] = statistics.median(ws) / wa[("WHT", a)]
        print(f"{reading} {a}: TWA WHT median {statistics.median(ws):.1f} s over n {len(ws)} · WA WHT median {wa[('WHT', a)]:.1f} s · ratio {ratio[a]:.3f}")
    tot = 0.0
    for a in ("plain", "salt-diet"):
        c_ = 3 * wa[("NTT", a)] * ratio[a]; tot += c_
        print(f"{reading} NTT {a}: registered {reg[('NTT', a)]} s · re-cut 3 x {wa[('NTT', a)]:.1f} x {ratio[a]:.3f} = {c_:.0f} s")
    recut[reading] = tot
    print(f"{reading} NTT {key} six: registered {reg[('NTT', 'plain')] + reg[('NTT', 'salt-diet')]} s · re-cut {tot:.0f} s = {tot/3600:.2f} h")
spent = sum(w for a in cells for c, w, t, v in cells[a])
print(f"WHT {key} six spent {spent:.1f} s of cell wall (registered {reg[('WHT', 'plain')] + reg[('WHT', 'salt-diet')]} s)")
of_record = max(recut, key=recut.get)
print(f"RE-CUT OF RECORD ({of_record}, the larger): NTT {key} six {recut[of_record]:.0f} s = {recut[of_record]/3600:.2f} h")
