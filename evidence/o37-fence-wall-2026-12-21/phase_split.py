#!/usr/bin/env python3
"""phase_split.py CELLS.tsv: does each of the 23 cells that stand in two roots split cleanly by phase? Run box, read only.
The ORIGINAL root holds phase 1 alone and has the stamp ctl/end-1 and no ctl/end-2. The COPY has both; its end-1 is the original's. The two rows of
shell-seconds.tsv add only if every session of the original started and ended by end-1, every session of the copy started after end-1 and ended by
end-2, and each root has at least one session with a time. A cell that fails any of these is printed with what failed."""
import collections, glob, os, re, sys
from datetime import datetime

H = os.path.expanduser("~")
sec = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def verdict(orig, copy):
    """orig, copy: (sessions [(first, last)], end1 or None, end2 or None), seconds. Returns the list of what fails."""
    (so, o1, o2), (sc, c1, c2) = orig, copy
    bad = []
    if not so: bad.append("no session in the original")
    if not sc: bad.append("no session in the copy")
    if o2 is not None or c2 is None or o1 is None or c1 != o1: bad.append("the stamps are not one phase 1 and one copy")
    else:
        if any(b > o1 for _, b in so): bad.append("an original session ends after end-1")
        if any(a <= c1 for a, _ in sc): bad.append("a copy session starts before end-1")
        if any(b > c2 for _, b in sc): bad.append("a copy session ends after end-2")
    return bad


def read(root, cell):
    ts = []
    for d in glob.glob(f"{H}/.claude*/projects/" + re.sub(r"[^A-Za-z0-9]", "-", f"{H}/{root}/{cell}/repo")):
        for f in glob.glob(d + "/*.jsonl"):
            t = [sec(x) for x in re.findall(r'"timestamp":"([^"]+)"', open(f, encoding="utf-8", errors="replace").read())]
            if t: ts.append((min(t), max(t)))
    e = [f"{H}/{root}/{cell}/ctl/end-{i}" for i in (1, 2)]
    return ts, *[sec(open(p).read().split()[0]) if os.path.exists(p) else None for p in e]


def selftest():
    good = (([(1, 9)], 10, None), ([(11, 19)], 10, 20))
    arms = [("clean", good, 0), ("original ends late", (([(1, 11)], 10, None), good[1]), 1), ("original empty", (([], 10, None), good[1]), 1), ("copy empty", (good[0], ([], 10, 20)), 1),
            ("copy starts early", (good[0], ([(9, 19)], 10, 20)), 1), ("copy ends late", (good[0], ([(11, 21)], 10, 20)), 1), ("another end-1", (good[0], ([(11, 19)], 9, 20)), 1)]
    bad = [n for n, (o, c), w in arms if len(verdict(o, c)) != w]
    print("selftest", "FAILED " + str(bad) if bad else "OK, %d arms" % len(arms))
    return bool(bad)


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: sys.exit(selftest())
    by = collections.defaultdict(list)
    for l in open(sys.argv[1]):
        c, r = l.split()[:2]
        if r not in by[c]: by[c].append(r)
    two = {c: r for c, r in by.items() if len(r) > 1}; ok = 0; slack = []
    for c, roots in sorted(two.items()):
        info = sorted((read(r, c) for r in roots), key=lambda x: x[2] is not None)
        bad = verdict(*info) if len(info) == 2 else ["%d roots" % len(info)]
        ok += not bad
        if bad: print("NOT CLEAN", c, roots, bad)
        else: slack.append(info[0][1] - max(b for _, b in info[0][0]))
    print("ids in two roots", len(two), "· split cleanly", ok, "· not", len(two) - ok)
    if slack: print("seconds from the last session record of the original to its end-1: smallest %.0f, largest %.0f" % (min(slack), max(slack)))
    sys.exit(ok != len(two))
