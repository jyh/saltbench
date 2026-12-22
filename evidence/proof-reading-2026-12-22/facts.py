"""facts.py TABLE...: what the repositories of the salt-diet cells in these tables hold that could reach outside a cell: links, files with a second name, files that solution.rs reads in, and a name
for the crate. The tables are those that proof_reading.py takes. Read only"""
import collections, os, re, stat, sys
H = os.path.expanduser("~/"); seen, C = set(), collections.Counter()
KEYS = ("cells", "folders of cells", ".rs files", "links", "files with a second name", "cells without a solution.rs", "solution.rs reads a file in or names a path for a module", "solution.rs names its crate")
for t in sys.argv[1:]:
    for l in open(t, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if l.startswith("#") or len(f) < 7 or f[3] != "salt-diet" or (f[6], f[5]) in seen: continue
        C["folders of cells"] += f[6] not in {r for r, _ in seen}; seen.add((f[6], f[5])); r = H + "%s/%s/repo" % (f[6], f[5]); C["cells"] += 1
        C["links"] += sum(os.path.islink(p) for p in (H + f[6], os.path.dirname(r), r))
        for b, ds, fs in os.walk(r):
            ds[:] = [x for x in ds if x != "target" and not x.startswith(".")]; C["links"] += sum(os.path.islink(os.path.join(b, x)) for x in ds)
            for n in fs:
                s = os.lstat(os.path.join(b, n)); C[".rs files"] += n.endswith(".rs"); C["links"] += stat.S_ISLNK(s.st_mode); C["files with a second name"] += stat.S_ISREG(s.st_mode) and s.st_nlink > 1
        if not os.path.exists(r + "/solution.rs"): C["cells without a solution.rs"] += 1; continue
        s = open(r + "/solution.rs", encoding="utf-8", errors="replace").read()
        C[KEYS[6]] += bool(re.search(r"include(_str|_bytes)?\s*!|#\s*\[\s*path", s)); C[KEYS[7]] += "crate_name" in s
for k in KEYS: print("%6d  %s" % (C[k], k))
