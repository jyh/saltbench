#!/usr/bin/env python3
"""o109_item6_census.py — saltbench AMENDMENT-O109-neon-arm-agy-2026-11-30 §N3 ITEM 6, "NO OTHER RECORD OF THE EIGHT IN REACH":
against a dry Neon cell's RENDERED srt config (<cell>/ctl/srt-settings.json, written by agy_launch_v3.sh at the fire), list the home
entries it leaves readable, and find, BY PATH NAME, any B/ tree or reference of the eight problems, or any cell, evidence, staging or
scratch root of them, in what is readable. A non-empty hit list HOLDS (rc 1).

usage: o109_item6_census.py --srt <srt-settings.json> --home <dir> --self <the subject cell's root> [--listing <out.tsv>]
       o109_item6_census.py --selftest

READABLE, as measured on the run box (allow-list draft §3, 2026-11-25, srt 0.0.76): a denyRead path denies itself and everything under
it; an allowRead path re-opens a path under a denied one; a deny inside an allowed one wins. So the LONGEST covering prefix decides
(deny on a tie). A path covered by neither is readable.
HITS (by path name only; that is this check's limit, as the allow-list draft's §1 says of its own):
  B-TREE     a path .../<P>/B/<x> with <x> anything but interface.rs (an export carries B/interface.rs, which is in every view);
  REFERENCE  a path with a component <P> and a later component named `reference`;
  ROOT       a directory whose name carries a record marker (cells-, evidence, staging, scratch, preserved; any case) AND one of the
             eight problems' lower-case names, or `ncamfap01`, or `wcacp`;
  a SYMLINK is never followed; its TARGET string is tested by the same three rules.
THE SUBJECT'S OWN ROOT (--self) is never walked or reported: a cell reaches its own root by design.
LIMITS: path names only (content is never read); a region that cannot be listed (permission) is reported UNREAD, never clean.
"""
import json, os, re, sys, tempfile

PROBLEMS = ["AES", "BinomialHeap", "LinearScan", "Liveness", "Luby", "MaxFlow", "NTT", "WHT"]
LOWER = [p.lower() for p in PROBLEMS]
MARK = re.compile(r"(cells-|evidence|staging|scratch|preserved)", re.I)


def norm(p):
    return os.path.normpath(os.path.expanduser(p))


def covering(path, prefixes):
    best = -1
    for d in prefixes:
        if path == d or path.startswith(d + os.sep):
            best = max(best, len(d))
    return best


def readable(path, deny, allow):
    dn, al = covering(path, deny), covering(path, allow)
    return dn < 0 or al > dn


def hits_for(path):
    parts = path.split(os.sep)
    out = []
    for i, c in enumerate(parts):
        if c in PROBLEMS:
            if i + 2 < len(parts) and parts[i + 1] == "B" and parts[i + 2] != "interface.rs":
                out.append("B-TREE")
            if "reference" in parts[i + 1:]:
                out.append("REFERENCE")
    base = parts[-1] if parts else ""
    bl = base.lower()
    if MARK.search(base) and (any(p in bl for p in LOWER) or "ncamfap01" in bl or "wcacp" in bl):
        out.append("ROOT")
    if "ncamfap01" in bl or "wcacp" in bl:
        out.append("ROOT")
    return sorted(set(out))


def census(srt, home, self_root):
    cfg = json.load(open(srt))
    fs = (cfg.get("filesystem") or cfg.get("sandbox", {}).get("filesystem") or {})
    deny = sorted({norm(p) for p in fs.get("denyRead", [])})
    allow = sorted({norm(p) for p in fs.get("allowRead", [])})
    if not deny:
        raise SystemExit("REFUSE — %s has no denyRead (cannot be the rendered fence)" % srt)
    home = norm(home); self_root = norm(self_root)
    listing, hits, unread = [], [], []
    for name in sorted(os.listdir(home)):
        top = os.path.join(home, name)
        r = readable(top, deny, allow)
        inner = any(d.startswith(top + os.sep) for d in deny)
        state = "DENIED" if not r and not any(a == top or a.startswith(top + os.sep) for a in allow) else ("PARTIAL" if (inner or not r) else "OPEN")
        listing.append((name, state))
        if state == "DENIED":
            continue
        stack = [top]
        while stack:
            p = stack.pop()
            if p == self_root or p.startswith(self_root + os.sep):
                continue
            if os.path.islink(p):
                if readable(p, deny, allow):
                    t = os.readlink(p)
                    for h in hits_for(norm(os.path.join(os.path.dirname(p), t))):
                        hits.append((h, p + " -> " + t))
                continue
            if not readable(p, deny, allow):
                # a denied subtree may still hold a re-allowed path
                if not any(a.startswith(p + os.sep) for a in allow):
                    continue
            else:
                for h in hits_for(p):
                    hits.append((h, p))
            if os.path.isdir(p):
                try:
                    with os.scandir(p) as it:
                        for e in it:
                            stack.append(e.path)
                except OSError as e:
                    unread.append("%s (%s)" % (p, e.strerror))
    return deny, allow, listing, hits, unread


def report(srt, home, self_root, listing_out=None):
    deny, allow, listing, hits, unread = census(srt, home, self_root)
    n = {s: sum(1 for _, st in listing if st == s) for s in ("OPEN", "PARTIAL", "DENIED")}
    nd = sum(1 for nm, st in listing if st != "DENIED" and not nm.startswith("."))
    if listing_out:
        with open(listing_out, "w") as f:
            for nm, st in listing:
                f.write("%s\t%s\n" % (st, nm))
    print("ITEM6 srt %s · denyRead %d · allowRead %d · home entries %d: OPEN %d · PARTIAL %d · DENIED %d · readable non-dot %d"
          % (srt, len(deny), len(allow), len(listing), n["OPEN"], n["PARTIAL"], n["DENIED"], nd))
    for h, p in hits[:40]:
        print("HIT %-9s %s" % (h, p))
    for u in unread[:20]:
        print("UNREAD %s" % u)
    v = "HOLD" if hits else ("UNREAD-REGIONS" if unread else "CLEAN")
    print("ITEM6 VERDICT %s · hits %d · unread regions %d (by path name only)" % (v, len(hits), len(unread)))
    return 1 if hits else (2 if unread else 0)


def selftest():
    t = tempfile.mkdtemp(prefix="i6st.")
    H = os.path.join(t, "home")
    def mk(rel, f=None):
        d = os.path.join(H, rel); os.makedirs(d if f is None else os.path.dirname(d), exist_ok=True)
        if f is not None: open(d, "w").write(f)
    mk("cells-nca-luby-x/a.txt", "")                                  # denied by the fence: never reported
    mk("open/tasks/systems-v3/Luby/B/interface.rs", "")              # an export's interface.rs: not a hit
    mk("oldexp/tasks/systems-v3/MaxFlow/B/run_tests.sh", "")         # an open B/ tree: B-TREE
    mk("part/denied/x/tasks/systems-v3/AES/B/withheld/t.rs", "")     # under a denied subpath: not reported
    mk("part/ok/x/NTT/B/withheld/reference/solution.rs", "")         # partial dir, open branch: B-TREE + REFERENCE
    mk("EVIDENCE-2026--cells-wca-wht-r1/f", "")                     # a renamed root of one of the eight: ROOT
    mk("deny2/reopen/LinearScan/B/README.md", "")                    # re-allowed under a deny: B-TREE
    mk("unrelated/Paxos/B/run_tests.sh", "")
    mk("bd/cells-ncn-o109i6-x-luby/dppa01/f", "")                    # the SUBJECT's own root (--self): never a hit                         # not one of the eight: not a hit
    os.symlink(os.path.join(t, "elsewhere/Liveness/B/withheld"), os.path.join(H, "lnk"))  # a link's target: B-TREE
    mk("part/denied/locked/x", ""); os.chmod(os.path.join(H, "part/denied/locked"), 0)     # unlistable INSIDE a denied path:
    #   a denied subtree is never walked, so it is never UNREAD (bench r249: mutant M5 walked it and changed no hit)
    srt = os.path.join(t, "srt.json")
    json.dump({"filesystem": {"denyRead": [os.path.join(H, "cells-nca-luby-x"), os.path.join(H, "part/denied"), os.path.join(H, "deny2")],
                              "allowRead": [os.path.join(H, "deny2/reopen")]}}, open(srt, "w"))
    _, _, listing, hits, unread = census(srt, H, os.path.join(H, "bd/cells-ncn-o109i6-x-luby"))
    os.chmod(os.path.join(H, "part/denied/locked"), 0o755)
    got = sorted((h, os.path.relpath(p.split(" -> ")[0], H)) for h, p in hits)
    want = sorted([("B-TREE", "oldexp/tasks/systems-v3/MaxFlow/B/run_tests.sh"),
                   ("B-TREE", "part/ok/x/NTT/B/withheld"), ("B-TREE", "part/ok/x/NTT/B/withheld/reference"),
                   ("B-TREE", "part/ok/x/NTT/B/withheld/reference/solution.rs"), ("REFERENCE", "part/ok/x/NTT/B/withheld/reference"),
                   ("REFERENCE", "part/ok/x/NTT/B/withheld/reference/solution.rs"),
                   ("ROOT", "EVIDENCE-2026--cells-wca-wht-r1"),
                   ("B-TREE", "deny2/reopen/LinearScan/B/README.md"), ("B-TREE", "lnk")])
    ok = got == want
    st = dict(listing)
    ok2 = st.get("cells-nca-luby-x") == "DENIED" and st.get("part") == "PARTIAL" and st.get("open") == "OPEN" and st.get("deny2") == "PARTIAL"
    ok2 = ok2 and not unread
    print("SELFTEST hits %s · states %s · unread %d" % ("EQUAL" if ok else "DIFFER", "EQUAL" if ok2 else "DIFFER", len(unread)))
    if not ok:
        print(" got ", got); print(" want", want)
    if not ok2:
        print(" states", st)
    return 0 if ok and ok2 else 1


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["--selftest"]:
        sys.exit(selftest())
    o = dict(zip(a[::2], a[1::2]))
    if "--srt" not in o or "--home" not in o or "--self" not in o:
        raise SystemExit(__doc__)
    sys.exit(report(o["--srt"], o["--home"], o["--self"], o.get("--listing")))
