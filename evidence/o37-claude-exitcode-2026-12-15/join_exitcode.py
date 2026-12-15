#!/usr/bin/env python3
# join_exitcode.py CELLMAP exitcode.tsv OUT: sum the census's Bash counts over the matrix's Claude DONE rows, by the cell id as a token of the
# transcript's project name (the join of evidence/o37-claude-gate-mkdtemp-2026-11-15/claude_join.py). A cell that serves two rows counts in both
# there; the second table counts each cell once.
import collections, csv, re, sys
cm, cen, outp = sys.argv[1:4]
R = list(csv.DictReader(open(cen), delimiter="\t")); F = ["bash", "D", "D_and_exit1", "D_not_error", "no_D_error", "D_exit1_with_zero_receipt", "rerun_after_D_exit1", "rerun_after_other"]
agg = collections.defaultdict(collections.Counter); out = []; one = collections.defaultdict(collections.Counter); seen = set()
for r in csv.DictReader(open(cm), delimiter="\t"):
    if r["model"].startswith("gemini") or r["status"] != "DONE": continue
    pat = re.compile(r"(?<![A-Za-z0-9])" + re.escape(r["cell"]) + r"(?![A-Za-z0-9])")
    t = [x for x in R if pat.search(x["project"])]; s = {f: sum(int(x[f]) for x in t) for f in F}; k = (r["model"], r["arm"])
    a = agg[k]; a["rows"] += 1; a["no_transcript"] += not t; a["rows_with"] += s["D_and_exit1"] > 0
    for f in F: a[f] += s[f]
    if (k, r["cell"]) not in seen:
        seen.add((k, r["cell"])); one[k]["cells"] += 1
        for f in F: one[k][f] += s[f]
    out.append("\t".join([r["model"], r["problem"], r["field"], r["arm"], r["extras"], r["cell"], str(len(t))] + [str(s[f]) for f in F]))
open(outp, "w").write("\t".join(["model", "problem", "field", "arm", "extras", "cell", "transcripts"] + F) + "\n" + "\n".join(out) + "\n")
print("\t".join(["model", "arm", "rows", "no_transcript", "rows_with"] + F + ["D_and_exit1/D", "D_and_exit1/bash", "rerun/D_and_exit1", "rerun/other"]))
for k in sorted(agg):
    a = agg[k]; oth = a["bash"] - a["D_and_exit1"]
    print("\t".join(list(k) + [str(a[f]) for f in ["rows", "no_transcript", "rows_with"] + F] + ["%.4f" % (x / y) if y else "-" for x, y in
          ((a["D_and_exit1"], a["D"]), (a["D_and_exit1"], a["bash"]), (a["rerun_after_D_exit1"], a["D_and_exit1"]), (a["rerun_after_other"], oth))]))
print("each cell once (%d rows, %d cells)" % (sum(a["rows"] for a in agg.values()), len({c for _, c in seen})))
print("\t".join(["model", "arm", "cells", "bash", "D", "D_and_exit1", "D_and_exit1/D"]))
for k in sorted(one): print("\t".join(list(k) + [str(one[k][f]) for f in ("cells", "bash", "D", "D_and_exit1")] + ["%.4f" % (one[k]["D_and_exit1"] / one[k]["D"])]))
