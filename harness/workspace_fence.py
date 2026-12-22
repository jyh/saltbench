#!/usr/bin/env python3
"""workspace_fence.py SETTINGS PATH..: is a folder that the agent needs inside its own fence? Both launchers ask this before an episode starts.

An agent that cannot read its own folder works blind, and its episode is scored all the same: two S2-Rust episodes ran so (see
s2rust/episode_s2rust.sh). The first form of this check compared `denyRead` with plain paths and did not know a `*`, so since `~/bench*` is in the
fence it called a folder open that the client denies. This one reads both layers, the sandbox's denyRead and the Read rules of the client's own
tools, knows an entry that ends in `*`, compares without regard to capitals (as the volume and the client do), looks through links, and takes a path by way
of /System/Volumes/Data for the path that it is.
exit 0 no path is inside · 2 one is, named · 3 an entry of a form that it does not know: it refuses, it never guesses"""
import json, os, re, sys


def entries(settings):
    out = list((settings.get("sandbox", {}).get("filesystem", {}) or {}).get("denyRead") or [])
    for r in (settings.get("permissions", {}) or {}).get("deny") or []:
        if not r.startswith("Read"): continue
        m = re.fullmatch(r"Read\((/(?=/)|(?=~/))(.*)\)", r)
        if not m: raise ValueError(r)      # a bare Read denies every read; one slash is the client's own way to say "from the settings file's folder"
        out.append(re.sub(r"/\*\*?$", "", m.group(2)))
    return list(dict.fromkeys(out))


def plain(p): return re.sub(r"^/system/volumes/data(?=/)", "", p.casefold())


def names(entry):
    """the entry as (lower-case path, does it end in a star): as it is written, and with the links of its folder resolved"""
    star = entry.endswith("*"); e = os.path.expanduser(entry[:-1] if star else entry)
    if re.search(r"[*?\[\]{}]", e) or not e.startswith("/"): raise ValueError(entry)
    real = os.path.join(os.path.realpath(os.path.dirname(e)), os.path.basename(e)) if star else os.path.realpath(e)
    return {(plain(p), star) for p in (e, real)}


def inside(path, entry):
    ps = {plain(p) for p in (os.path.abspath(os.path.expanduser(path)), os.path.realpath(os.path.expanduser(path)))}
    return any(p.startswith(e) if star else p == e or p.startswith(e.rstrip("/") + "/") for e, star in names(entry) for p in ps)


def main(a):
    if len(a) < 2: print(__doc__); return 3
    try:
        ents = entries(json.load(open(a[0], encoding="utf-8")))
        if not ents: print("FENCE: %s denies no path at all" % a[0]); return 3
        hit = [(p, e) for p in a[1:] for e in ents if inside(p, e)]
    except ValueError as x: print("FENCE: an entry of a form that this check does not know: %s" % x); return 3
    for p, e in hit: print("FENCE SELF-BLOCK: the agent needs %s, and its own fence denies it (%s)" % (p, e))
    if not hit: print("fence and workspace disjoint: %d path(s), %d entries" % (len(a) - 1, len(ents)))
    return 2 if hit else 0


if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
