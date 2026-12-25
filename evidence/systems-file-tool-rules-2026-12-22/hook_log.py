"""hook_log.py: what the file-tool hook wrote for the cells of the cost result (<root>/_audit/fence.log, one line a call). READ-ONLY."""
import collections, os, re
H = os.path.expanduser("~")
for r in ("cells-matrix1", "cells-n3-topup"):
    d = os.path.join(H, r); cells = {c for c in os.listdir(d) if os.path.isfile(os.path.join(d, c, "ctl/fence.json"))}
    T, seen, other = collections.Counter(), set(), 0
    for l in open(d + "/_audit/fence.log", errors="replace"):
        m = re.search(r" (ALLOW|BLOCK) (\S+) ", l); c = re.search(r"cell=(\S+)", l)
        if m: T[m.groups()] += 1
        else: other += 1
        if c: seen.add(c.group(1))
    print(r, "cells", len(cells), "· in the log", len(seen & cells), "· not in it", " ".join(sorted(cells - seen)) or "none", "· lines of another shape", other)
    for k, v in sorted(T.items()): print("  %5d  %s %s" % ((v,) + k))
