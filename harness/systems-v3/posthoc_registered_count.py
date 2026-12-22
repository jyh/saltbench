#!/usr/bin/env python3
"""posthoc_registered_count.py: the measure that PRESPEC-posthoc-correctness-matrix1-2026-09-09.md section 4 fixed.

Per problem, the NUMBER of cells of class PASS in plain-bare and in salt-diet-bare, then a sign test on the
per-problem difference, for reading A (all 43 cells) and reading B (the 40 without the three smoke cells: section 2).
The class is section 3's: a cell whose ctl kind is CAP-COST or FAILED-BOOTS has that class, whatever its suite said.
A problem with equal counts is left out of the test. The line `+capped passes` is counts only: section 4 allows no second analysis,
so it carries no test. Input: the verdicts table beside this file; a table that is not the 43 cells of record is refused. No model call.

usage: posthoc_registered_count.py              print the block
       posthoc_registered_count.py --check F    exit 0 only if file F holds exactly the block printed now
"""
import collections, csv, math, os, sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "RESULT-posthoc-correctness-verdicts-2026-09-09.tsv")
PROBLEMS = ["Crc32", "FreeList", "LRU", "LZW", "Paxos"]
ARMS = ["plain", "salt-diet"]
SMOKE = "smoke-SS12"


def load():
    rows = [r for r in csv.DictReader(open(TSV), delimiter="\t") if r["arm"]]
    for r in rows:
        r["reg"] = {"CAP-COST": "CAP-COST", "FAILED-BOOTS": "FAILED-BOOT"}.get(r["kind"], r["class"])
    seen = lambda k: collections.Counter(r[k] for r in rows)
    want = {"root": {"matrix-root": 37, "top-up": 3, SMOKE: 3}, "extras": {"none": 37, "statement": 6}, "class": {"PASS": 38, "FAIL": 5},
            "kind": {"LANDED": 36, "CAP-COST": 3, "FAILED-BOOTS": 4}}
    bad = [k for k, w in want.items() if seen(k) != w] + [k for k, w in (("task", PROBLEMS), ("arm", ARMS)) if set(seen(k)) != set(w)]
    if bad:
        sys.exit("REFUSED: %s is not the table of the 43 cells: %s" % (os.path.basename(TSV), ", ".join("%s %s" % (k, dict(seen(k))) for k in bad)))
    return rows


def tail(k, n):
    return Fraction(sum(math.comb(n, i) for i in range(k, n + 1)), 2 ** n)


def count(rows, want):
    return {(p, a): sum(1 for r in rows if r["task"] == p and r["arm"] == a and want(r)) for p in PROBLEMS for a in ARMS}


def cells(c):
    return "".join("%-10s" % ("%d / %d" % (c[p, "plain"], c[p, "salt-diet"])) for p in PROBLEMS)


def line(name, c):
    d = [c[p, "plain"] - c[p, "salt-diet"] for p in PROBLEMS]
    up, down = sum(x > 0 for x in d), sum(x < 0 for x in d)
    n = up + down
    one = tail(up, n) if n else Fraction(1)
    two = min(Fraction(1), 2 * tail(max(up, down), n)) if n else Fraction(1)
    return "%-18s%s%d plain, %d salt-diet   %.4f     %.4f" % (name, cells(c), up, down, one, two)


def block():
    rows = load()
    bare = [r for r in rows if r["extras"] == "none"]
    out = ["PASS cells, plain / salt-diet, bare arms       from %s" % os.path.basename(TSV),
           "%-18s%s%-23s%-11s%s" % ("", "".join("%-10s" % p for p in PROBLEMS), "ahead on", "one-sided", "two-sided")]
    for name, smoke in (("A", True), ("B", False)):
        everyone = [r for r in rows if smoke or r["root"] != SMOKE]
        rs = [r for r in bare if smoke or r["root"] != SMOKE]
        landed = count(rs, lambda r: r["reg"] in ("PASS", "FAIL"))
        out.append("READING %s: %d cells, %d of them on the bare arms" % (name, len(everyone), len(rs)))
        out.append(line("  REGISTERED", count(rs, lambda r: r["reg"] == "PASS")))
        out.append("%-18s%s" % ("  +capped passes", cells(count(rs, lambda r: r["reg"] == "PASS" or (r["reg"] == "CAP-COST" and r["class"] == "PASS")))))
        out.append("%-18s%s" % ("  landed cells", cells(landed)))
        for k in ("CAP-COST", "FAILED-BOOT"):
            t = {a: sum(1 for r in rs if r["arm"] == a and r["reg"] == k) for a in ARMS}
            out.append("  %-16splain %d, salt-diet %d" % (k, t["plain"], t["salt-diet"]))
    return "\n".join(s.rstrip() for s in out)


if __name__ == "__main__":
    b = block()
    if len(sys.argv) == 3 and sys.argv[1] == "--check":
        n = open(sys.argv[2], encoding="utf-8").read().count("```\n" + b + "\n```\n")
        print("CHECK %s: the block stands %d time(s) in %s" % ("OK" if n == 1 else "FAILED", n, os.path.basename(sys.argv[2])))
        sys.exit(0 if n == 1 else 1)
    if len(sys.argv) != 1:
        sys.exit(__doc__)
    print(b)
