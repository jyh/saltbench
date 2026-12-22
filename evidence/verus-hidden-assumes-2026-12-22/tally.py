#!/usr/bin/env python3
"""tally.py [--check]: the README's tables, re-derived from cells.tsv and others.tsv beside this file.

Without a flag it prints them. --check compares them with the block between the two TALLY marks of README.md and exits 1 on
any difference. A row's class is computed here, from the four answers that measure.py wrote, never stored in the table."""
import collections, os, sys
D = os.path.dirname(os.path.abspath(__file__))
PROVED, HIDDEN, REFUSED, HIDFAIL, FAIL, NONE = ("verifies, nothing assumed", "gate green, assumes hidden", "assumes, and the guard refuses it",
    "does not verify, assumes hidden", "does not verify", "no verus! block")


def rows(name):
    L = open(os.path.join(D, name), encoding="utf-8").read().rstrip("\n").split("\n"); H = L[0].split("\t")
    R = [dict(zip(H, l.split("\t"))) for l in L[1:]]
    if any(len(l.split("\t")) != len(H) for l in L): sys.exit("REFUSE %s: a row has the wrong number of columns" % name)
    if len({(r["root"], r["cell"]) for r in R}) != len(R): sys.exit("REFUSE %s: a cell is listed twice" % name)
    return R


def cls(r):
    if r["guard"] == "-": return NONE
    # a file that does not build never reaches Verus's own answer, so a site in the text counts too (l8xpsr03 holds 19)
    unproved = (r["own"].startswith("L") and r["own"] != "LAYOUT") or r["vstd"] == "yes" or int(r["sites"]) > 0
    if r["verus"].endswith(", 0 errors"):
        return PROVED if not unproved else HIDDEN if r["guard"] == "0" else REFUSED
    return HIDFAIL if unproved and r["guard"] == "0" else FAIL


def counts(v):
    """Verus's two numbers, without its own word for the first: beside a hidden assume that word misleads"""
    w = v.split(); return "%s / %s" % (w[0], w[2]) if v.endswith(" errors") else "does not build"


def text():
    R = rows("cells.tsv"); O = rows("others.tsv"); C = [PROVED, HIDDEN, REFUSED, HIDFAIL, FAIL, NONE]
    T = collections.defaultdict(collections.Counter)
    for r in R: T[r["model"]][cls(r)] += 1; T["all"][cls(r)] += 1
    o = ["| model | cells | " + " | ".join(C) + " |", "|---|" + "---|" * (len(C) + 1)]
    for m in sorted(k for k in T if k != "all") + ["all"]: o.append("| %s | %d | %s |" % (m, sum(T[m].values()), " | ".join(str(T[m][c]) for c in C)))
    o += ["", "| cell | model | problem | field | extras | obligations / errors | sites | first one |", "|---|---|---|---|---|---|---|---|"]
    for tag, S in (("of record", R), ("not of record", O)):
        for r in sorted((r for r in S if cls(r) in (HIDDEN, HIDFAIL)), key=lambda r: r["cell"]):
            o.append("| %s (%s) | %s | %s | %s | %s | %s | %s | `%s` |" % (r["cell"], tag, r["model"], r["problem"], r["field"], r["extras"], counts(r["verus"]), r["sites"], r["first"].replace("|", "\\|")))
    return "\n".join(o)


if __name__ == "__main__":
    t = text()
    if "--check" not in sys.argv: print(t); sys.exit(0)
    s = open(os.path.join(D, "README.md"), encoding="utf-8").read(); a, b = "<!-- TALLY -->\n", "\n<!-- /TALLY -->"
    if s.count(a) != 1 or s.count(b) != 1: sys.exit("REFUSE: README.md has no single TALLY block")
    ok = s.split(a)[1].split(b)[0] == t; print("TALLY", "ok" if ok else "DIFFERS"); sys.exit(0 if ok else 1)
