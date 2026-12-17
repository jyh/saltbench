#!/usr/bin/env python3
# coverage.py CENSUS.tsv (run box, read-only): the census's REACH, derived from the cells rather than the transcripts. Every Claude-lane cell dir
# ~/cells*/<id>/ (ctl/client reads claude) with a ctl/end-<p> dated 2026-10-17 or later: does the census hold a transcript of its repo (project name =
# the repo path under the home directory with "/" as "-")? Printed: cell phases by end kind; those with NO transcript by root, with their earliest end.
import collections, csv, glob, os, re, sys, time
home = os.path.expanduser("~")
P = {r["project"] for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")}
k = collections.Counter(); miss = collections.defaultdict(list); n = 0
for cell in sorted(glob.glob(os.path.join(home, "cells*", "*"))):
    try: client = open(os.path.join(cell, "ctl", "client")).read().strip()
    except OSError: continue
    if client != "claude": continue
    for e in sorted(glob.glob(os.path.join(cell, "ctl", "end-*"))):
        if not re.search(r"/end-\d+$", e): continue
        f = (open(e, errors="replace").readline().split() + ["", ""])[:2]
        if f[0][:10] < "2026-10-17": continue
        n += 1; proj = re.sub(r"[^A-Za-z0-9]", "-", os.path.relpath(cell, home)) + "-repo"
        if proj in P: k[f[1]] += 1
        else: miss[os.path.basename(os.path.dirname(cell))].append(f[0])
print("measured %s (cells still starting on the box move these counts)" % time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()))
print("Claude-lane cell phases ended from 2026-10-17: %d · in the census %d, by end kind %s" % (n, sum(k.values()), dict(sorted(k.items()))))
for r in sorted(miss): print("  NO TRANSCRIPT in the census: root %s, %d cell phases, the earliest ended %s" % (r, len(miss[r]), min(miss[r])))
