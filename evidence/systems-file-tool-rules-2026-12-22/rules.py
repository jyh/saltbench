"""rules.py: which rules for the client's own file tools stand in the fence of each systems cell. Reads every ~/cells*/<cell>/ctl/fence.json. READ-ONLY."""
import collections, glob, json, os, re
H = os.path.expanduser("~"); COST = ("cells-matrix1", "cells-n3-topup")
tools, cost, odd, n = collections.Counter(), collections.Counter(), [], 0
for p in sorted(glob.glob(H + "/cells*/*/ctl/fence.json")):
    o = json.load(open(p)); root, cell = p.split("/")[-4:-2]; n += 1      # a fence that is not JSON stops the count
    k = collections.Counter(re.match(r"\w*", r).group(0) for r in o["permissions"]["deny"])
    tools[tuple(sorted(k))] += 1
    if root in COST: cost[(root, tuple(sorted(k)))] += 1
    if "Read" in k: odd.append((root, cell, dict(k), len(o["permissions"]["deny"])))
    if k["Edit"] != k["Grep"] or not k["Edit"]: odd.append((root, cell, dict(k), "Edit and Grep differ"))
    if o.get("hooks"): odd.append((root, cell, "a hook in the cell's own file"))
print("cells with a fence.json:", n)
for k, v in tools.most_common(): print("  %5d  rules for %s" % (v, ", ".join(k)))
print("the cost result:"); [print("  %5d  %s: rules for %s" % (v, r, ", ".join(k))) for (r, k), v in sorted(cost.items())]
print("cells that are not like the rest:"); [print("  ", *x) for x in odd]
