#!/usr/bin/env python3
"""Printed table entries that move: record -> less the 3 web-served -> less all 5. Read from the tracked *-moved files only.
usage: python3 entries.py <saltbench checkout>"""
import os, re, sys
R = sys.argv[1]
A = os.path.join(R, "evidence/o37-agy-web-served-2026-11-20/recut")
B = os.path.join(R, "evidence/o37-agy-other-record-recut-2026-11-25")
KEEP = re.compile(r"^#+ (T[1-4]|\$[1-4]|W[1-4]|P[1-4])\b")
def rows(p):
    """-> {(section, key cells): (old, new)}; key = the leading cells that do not hold a number"""
    out, sec = {}, None
    for l in open(p, encoding="utf-8"):
        l = l.rstrip("\n")
        if l.startswith("#") and not l.startswith("#RECUT"): sec = l.split(" · ")[0].lstrip("# ") if KEEP.match(l) else None; full = l; continue
        m = re.match(r"\s+(OLD|NEW|GONE|ADDED)\s*\| (.*) \|$", l)
        if not m or sec is None: continue
        c = [x.strip() for x in m.group(2).split(" | ")]
        key = (("signs " if "sign counts" in full or "counts, per" in full else "") + sec.split(",")[0], c[0], c[1])
        out.setdefault(key, {})["old" if m.group(1) in ("OLD", "GONE") else "new"] = c[2:]
    return out
n = 0
for lab in ("descriptive-v2-O57", "cost-v3", "correctness-v3"):
    three = rows(os.path.join(A, lab + "-moved.txt")); five = rows(os.path.join(B, lab + "-moved.txt")); two = rows(os.path.join(B, lab + "-moved-vs-ruled.txt"))
    print("==", lab, "rows moved by the 3:", len(three), "by the 5:", len(five), "by the 2 on top of the 3:", len(two))
    for k in five:
        rec = five[k].get("old"); fin = five[k].get("new"); mid = three.get(k, {}).get("new", rec)
        by2 = k in two
        for i, (a, b, c) in enumerate(zip(rec or [], mid or [], fin or [])):
            if a != c or a != b:
                n += by2 and b != c
                print("  %-26s %-24s %-12s col%d  record %-14s less3 %-14s less5 %-14s %s" % (k + (i + 1, a, b, c, "<-- the two" if by2 and b != c else "")))
print("entries the two move:", n)
