#!/usr/bin/env python3
"""neon_price.py: the price of the O109 Neon arm (48 fresh cells), printed from the argon column's measured walls.

The Neon arm (AMENDMENT-O109-neon-arm-agy-2026-11-30.md) runs blocks NCA's six problems and WCA's two on one model,
gemini-4-neon-high, every cell FRESH (phase 1 and phase 2 in one cell). No Neon wall has been measured, so this prices
each condition by the argon column of record on the same problem and arm: one cell's wall = its phase-1 wall + its
phase-2 wall, as `evidence/blockNCA-WCA-result-2026-11-24/cells.tsv` records them.

Usage:  neon_price.py --saltbench <clone> --ref <sha>      (reads the table at that ref with `git show`, never the tree)
        neon_price.py --selftest

Rules, each printed beside the figure it governs:
  - a cell enters only when BOTH walls are numeric (an UNREAD wall is not a zero);
  - a condition's per-cell price is the MEDIAN over its entering cells, times n = 3;
  - a discarded attempt (column `discarded` = 1) is counted as a launch, never as a wall.
"""
import argparse
import statistics
import subprocess
import sys

TABLE = "evidence/blockNCA-WCA-result-2026-11-24/cells.tsv"
BLOCKS = {"NCA-argon": "NCN", "WCA-argon": "WCN"}   # argon column -> the Neon block it prices
N = 3


def num(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def price(rows):
    """rows: list of dicts from cells.tsv. Returns (lines, totals) where totals = {block: seconds}."""
    cond = {}       # (neon block, problem, arm) -> [cell walls]
    seen = {}       # (neon block, problem, arm) -> rows of the argon column
    discards = {}   # argon block -> (discarded attempts, rows)
    for r in rows:
        b = r.get("block")
        if b not in BLOCKS:
            continue
        nb = BLOCKS[b]
        key = (nb, r["problem"], r["arm"])
        seen.setdefault(key, 0)
        seen[key] += 1
        d, t = discards.get(b, (0, 0))
        discards[b] = (d + (1 if r.get("discarded") == "1" else 0), t + 1)
        p1, p2 = num(r.get("p1_wall_seconds")), num(r.get("wall_seconds"))
        if p1 is None or p2 is None:
            continue
        cond.setdefault(key, []).append(p1 + p2)
    if not seen:
        raise SystemExit("neon_price: REFUSED: no argon row in the table (a wrong ref or a renamed block is not a zero)")
    lines, totals = [], {}
    for key in sorted(seen):
        nb, prob, arm = key
        walls = cond.get(key, [])
        if not walls:
            raise SystemExit(f"neon_price: REFUSED: {nb} {prob} {arm} has no cell with both walls read")
        med = statistics.median(walls)
        totals[nb] = totals.get(nb, 0.0) + med * N
        lines.append(f"  {nb} {prob} {arm}: argon cells read {len(walls)} of {seen[key]} · median p1+p2 {med:.0f} s · x{N} = {med * N:.0f} s")
    for b, (d, t) in sorted(discards.items()):
        lines.append(f"  {b} rows standing after a 503 discard (column discarded = 1, a launch with no wall here): {d} of {t} rows")
    return lines, totals


def report(lines, totals):
    out = ["O109 Neon arm price, in cell wall, from the argon column of record (no Neon wall is measured):"]
    out += lines
    for nb in sorted(totals):
        out.append(f"  {nb} total: {totals[nb]:.0f} s = {totals[nb] / 3600:.1f} h")
    allt = sum(totals.values())
    out.append(f"  ARM total: 48 launches floor · {allt:.0f} s = {allt / 3600:.1f} h of cell wall; agy pool points per cell UNMEASURED")
    return out


def selftest():
    hdr = ["block", "problem", "arm", "discarded", "p1_wall_seconds", "wall_seconds"]
    def row(*v):
        return dict(zip(hdr, v))
    ok = True
    # arm 1: the median (an asymmetric set, so a mean reads 1350, not 900), the sum, both blocks
    rows = [row("NCA-argon", "Luby", "plain", "0", "100", "50"), row("NCA-argon", "Luby", "plain", "0", "200", "100"),
            row("NCA-argon", "Luby", "plain", "0", "300", "600"), row("WCA-argon", "NTT", "plain", "0", "10", "20")]
    _, t = price(rows)
    ok &= (t == {"NCN": 900.0, "WCN": 90.0})
    print("arm 1 median x3 per block:", "PASS" if t == {"NCN": 900.0, "WCN": 90.0} else f"FAIL {t}")
    # arm 2: an UNREAD wall leaves the median, never enters as 0
    rows2 = rows[:2] + [row("NCA-argon", "Luby", "plain", "0", "UNREAD", "UNREAD")] + rows[3:]
    _, t2 = price(rows2)
    ok &= (t2["NCN"] == 675.0)
    print("arm 2 UNREAD excluded:", "PASS" if t2["NCN"] == 675.0 else f"FAIL {t2}")
    # arm 3: a table with no argon row refuses
    try:
        price([row("NCA-flash", "Luby", "plain", "0", "1", "1")])
        print("arm 3 no argon row refuses: FAIL (no refusal)"); ok = False
    except SystemExit:
        print("arm 3 no argon row refuses: PASS")
    # arm 4: a condition with no readable cell refuses
    try:
        price([row("NCA-argon", "Luby", "plain", "0", "UNREAD", "1")])
        print("arm 4 unreadable condition refuses: FAIL (no refusal)"); ok = False
    except SystemExit:
        print("arm 4 unreadable condition refuses: PASS")
    # arm 5: a discard is counted as a launch, not a wall
    lines, _ = price([row("NCA-argon", "Luby", "plain", "1", "1", "1")])
    good = any("rows standing after a 503 discard (column discarded = 1, a launch with no wall here): 1 of 1" in s for s in lines)
    ok &= good
    print("arm 5 discard counted:", "PASS" if good else "FAIL")
    print("SELFTEST", "PASS 5/5" if ok else "FAIL")
    return 0 if ok else 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--saltbench")
    ap.add_argument("--ref")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    if not (a.saltbench and a.ref):
        ap.error("--saltbench and --ref are required")
    raw = subprocess.run(["git", "-C", a.saltbench, "show", f"{a.ref}:{TABLE}"], capture_output=True, text=True)
    if raw.returncode != 0:
        raise SystemExit(f"neon_price: REFUSED: git show rc {raw.returncode}: {raw.stderr.strip()}")
    text = raw.stdout.splitlines()
    hdr = text[0].split("\t")
    rows = [dict(zip(hdr, ln.split("\t"))) for ln in text[1:] if ln.strip()]
    lines, totals = price(rows)
    print(f"table {TABLE} at {a.ref}: {len(rows)} rows")
    print("\n".join(report(lines, totals)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
