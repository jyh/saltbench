"""clients.py: which client each systems cell ran (ctl/client), and whether it has a fence.json and a Read rule. READ-ONLY."""
import collections, glob, json, os
H = os.path.expanduser("~"); V = collections.Counter()
for d in glob.glob(H + "/cells*/*"):
    if not os.path.isdir(d + "/ctl"): continue
    p, f = d + "/ctl/client", d + "/ctl/fence.json"
    c = os.path.basename(open(p, errors="replace").read().split()[0]) if os.path.isfile(p) else "none on record"
    r = any(x.startswith("Read") for x in json.load(open(f))["permissions"]["deny"]) if os.path.isfile(f) else None
    V[(c, "no fence.json" if r is None else "fence.json with Read rules" if r else "fence.json without a Read rule")] += 1
for k, v in sorted(V.items()): print("%5d  client %s: %s" % ((v,) + k))
