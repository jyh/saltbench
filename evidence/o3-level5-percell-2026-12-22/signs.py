#!/usr/bin/env python3
"""The arm signs of the correctness reading with the served and content-fed cells out, by cell. Read-only.

usage: python3 -I evidence/o3-level5-percell-2026-12-22/signs.py [--no-percell]

It uses tables_correctness_v3's own build, summarise, interval and sign, and changes none of them. The cells taken out are
read from the two censuses, never typed. Where the record scored a condition per cell, the cells that stay are counted again.
Where it scored the condition by count only (rule 3d), percell.tsv gives each cell's verdict; the run refuses if those
verdicts do not add up to the count of record. With --no-percell such a condition keeps every count the record allows,
and the row prints each sign one of those counts gives.
"""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
R = os.path.dirname(os.path.dirname(HERE)); V3 = os.path.join(R, "harness", "systems-v3")
sys.path.insert(0, V3); os.chdir(V3)
import tables_correctness_v3 as t  # noqa: E402
def tsv(p): return list(csv.reader(open(os.path.join(R, p), encoding="utf-8"), delimiter="\t"))
web = [r[1] for r in tsv("evidence/o37-agy-web-served-2026-11-20/join.tsv") if len(r) > 10 and r[10] == "WEB-SERVED" and r[0] == "MATRIX"]
con = [l.split()[0] for l in open(os.path.join(R, "evidence/o37-agy-ctl-read-census-2026-11-25/recut/set-content.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")]
per = {} if "--no-percell" in sys.argv[1:] else {r[0]: r[6] for r in tsv("evidence/o3-level5-percell-2026-12-22/percell.tsv")[1:]}
if len(web) != 3 or len(con) != 2: sys.exit("REFUSE: expected 3 web-served matrix cells and 2 content cells, read %d and %d" % (len(web), len(con)))
print("out, web-served:", " ".join(web)); print("out, another record's content:", " ".join(con))
conds, prov, counts = t.build(os.path.join(V3, "CELLMAP-correctness-tables-v3-2026-10-01.tsv"))
def cnt(k, n): return {"k": k, "n": n, "c": 0, "u": 0, "mark": ""}
def options(key, out):
    """the counts the condition can have once the cells of `out` are gone: one, unless only a count is on the record"""
    c = conds[key]; s = t.summarise(c); gone = [f["cell"] for f in c["cells"] if f["cell"] in out]
    if s["mark"] or not gone: return [s]
    if not c.get("bycond"): return [t.summarise({"status": "DONE", "cells": [f for f in c["cells"] if f["cell"] not in out]})]
    k, n = c["bycond"][0], c["bycond"][1]; ids = [f["cell"] for f in c["cells"]]
    if all(i in per for i in ids):
        if sum(per[i] == "PASS" for i in ids) != k or len(ids) != n: sys.exit("REFUSE: percell.tsv does not add up to the count of record for %s" % (key,))
        stay = [i for i in ids if i not in gone]; return [cnt(sum(per[i] == "PASS" for i in stay), len(stay))]
    q = len(gone); return [cnt(x, n - q) for x in range(max(0, k - q), min(k, n - q) + 1)]
for name, out in (("of record", []), ("less the 3 web-served", web), ("less all 5", web + con)):
    tot = {"greenfield": {}, "brownfield": {}}; print("\n== the tables " + name)
    for key in sorted(conds):
        if key[3] != "salt-diet": continue
        pl = key[:3] + ("plain",) + key[4:]
        lab = " or ".join(sorted({t.sign(a, b) for a in options(key, out) for b in options(pl, out)}))
        tot[key[2]][lab] = tot[key[2]].get(lab, 0) + 1
        gone = [f["cell"] for q in (key, pl) for f in conds[q]["cells"] if f["cell"] in out]
        if gone: print("  %s %s %s %s | out %s | salt-diet %s | plain %s | sign of record %s, now %s" % (key[0], key[1], key[2], key[4], " ".join(gone), " or ".join(map(t.show, options(key, out))), " or ".join(map(t.show, options(pl, out))), t.sign(t.summarise(conds[key]), t.summarise(conds[pl])), lab))
    for f in tot: print("  %s rows: %s" % (f, " · ".join("%s %d" % x for x in sorted(tot[f].items()))))
