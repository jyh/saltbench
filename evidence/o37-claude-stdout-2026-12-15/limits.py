#!/usr/bin/env python3
# limits.py --write | --check | --print | --selftest: the limit each of the 13 RESULT files carries about the fault of 2026-10-17 (census ADDENDUM 56).
# Every figure is read from two files beside this one, never typed: stdout-cells.tsv (per cell project) and decljoin.out's table (b'') (per
# block and arm, the sessions whose first landing printed nothing). The join reads only sessions that called bin/declare, so each limit says what it did not
# read: the phases that ended at the cost cap, from coverage.out and decljoin.out's END KIND line. Which cells a comparison reaches is read too: a cell project that is in
# ../o37-claude-exitcode-2026-12-15/census-exitcode.tsv and not in stdout-cells.tsv ran before the fault (no project has results in both eras).
# --check: each file holds its own paragraph once, at its end, and no other file's.
import collections, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(H, "..", "..", "harness", "systems-v3"); X = os.path.join(H, "..", "o37-claude-exitcode-2026-12-15")
HEAD = ("## ⚖️ ADDENDUM — O37, 2026-12-15 (census ADDENDUM 56): FROM 2026-10-17, MOST `cat` CALLS FAILED AND python3 MOSTLY PRINTED NOTHING WHEN A COMMAND'S "
        "OUTPUT WENT STRAIGHT TO THE AGENT. APPENDED; everything above is unchanged.")
# file -> (its blocks, the kind of comparison it makes)
F = {"RESULT-claude-blockNCO-2026-11-17.md": (("NCO", "NFO"), "nc"), "RESULT-claude-blockNCS-2026-11-17.md": (("NCS", "NFS"), "nc"),
     "RESULT-claude-blockTO-2026-11-22.md": (("TO",), "arms"), "RESULT-claude-blockTS-2026-11-22.md": (("TS",), "arms"),
     "RESULT-claude-blockTWO-2026-11-24.md": (("TWO",), "arms"), "RESULT-claude-blockTWS-2026-11-24.md": (("TWS",), "arms"),
     "RESULT-claude-blockWCO-2026-11-17.md": (("WCO", "WFO"), "wc"), "RESULT-claude-blockWCS-2026-11-17.md": (("WCS", "WFS"), "wc"),
     "RESULT-claude-blockWO-2026-11-15.md": (("WO",), "arms"), "RESULT-claude-blockWS-2026-11-15.md": (("WS",), "arms"),
     "RESULT-claude-OD-effort-matrix-2026-10-24.md": (("FH", "FX", "OX"), "od"), "RESULT-claude-OD-identity-2026-10-17.md": (("FH", "FX", "OX"), "od"),
     "RESULT-O37-aeneas-lzw-2026-11-09.md": (("ZO", "ZS"), "aeneas")}
VERUS_LZW = ("6d58f1ec", "9aca67c5", "f5f66c47", "clbszs01", "clbszs02", "clbszs03")   # the Verus cells the aeneas file's §R2 sets beside its Lean cells

CAPS = {}
def rows(p): return [l.split("\t") for l in open(p, encoding="utf-8").read().split("\n") if l and not l.startswith("#")]
def load():
    cells = collections.defaultdict(lambda: [0, 0, 0, 0, 0]); proj = set()
    for r in rows(os.path.join(H, "stdout-cells.tsv"))[1:]:
        proj.add(r[2])
        if not re.search(r"-(clb[a-z0-9]+|[0-9a-f]{8})-repo$", r[2]): continue   # a copy made for a test (its name goes on after the cell id), not a cell
        c = cells[(r[0], r[1])]; c[0] += 1
        for i in range(4): c[i + 1] += int(r[3 + i])
    sil = {}; on = False
    for l in open(os.path.join(H, "decljoin.out"), encoding="utf-8"):
        if l.startswith("(b'')"): on = True; continue
        if on:
            m = re.match(r"  (\w+)\s+(plain|saltdiet|other)\s+silent\s+(\d+) \(COST after [^)]*\) · shown\s+(\d+) ", l)
            if not m: break
            sil[(m.group(1), m.group(2).replace("saltdiet", "salt-diet"))] = (int(m.group(3)), int(m.group(4)))
    old = {r[0] for r in rows(os.path.join(X, "census-exitcode.tsv"))[1:]} - proj
    ex = {}   # table (b'''): the estimated extra after an unseen landing, by arm: sessions, USD, their sessions' USD
    for m in re.finditer(r"^  (plain|saltdiet) +silent (\d+) · excess ([\d.]+) USD · their sessions' COST ([\d.]+) USD", open(os.path.join(H, "decljoin.out"), encoding="utf-8").read(), re.M):
        ex[m.group(1)] = (int(m.group(2)), 100 * float(m.group(3)) / float(m.group(4)))
    assert set(ex) == {"plain", "saltdiet"} and sum(v[0] for v in ex.values()) == sum(v[0] for v in sil.values()), ex
    cap = re.findall(r"'CAP-COST': (\d+)", open(os.path.join(H, "coverage.out"), encoding="utf-8").read()); dj = open(os.path.join(H, "decljoin.out"), encoding="utf-8").read()
    read = re.findall(r"^END KIND of every session with a real call, by era: \{'from 10-17': \{[^}]*'CAP-COST': (\d+)", dj, re.M); assert len(cap) == len(read) == 1, (cap, read)
    CAPS.update(all=int(cap[0]), read=int(read[0]), ids=re.findall(r"'(clb\w+) \w+ CAP-COST'", dj)); return cells, sil, proj, old, ex
def base(rel):   # the baseline cells a p1-baselines.tsv names: how many ran before the fault, how many under it
    cells, sil, proj, old, ex = DATA; n = [0, 0]
    for r in rows(os.path.join(H, "..", rel))[1:]:
        a, b = any("-%s-" % r[3] in p for p in old), any("-%s-" % r[3] in p for p in proj); assert a != b, r[3]; n[b] += 1
    return n
def arm(bs, a):
    c = [sum(x) for x in zip(*(DATA[0][(b, a)] for b in bs if (b, a) in DATA[0]))] or None
    return c
def phrase(name, c): return "%s %d of %s (%.1f %%)" % (name, c[2], format(c[1], ","), 100.0 * c[2] / c[1])
def para(f):
    bs, kind = F[f]; cells, sil, proj, old, ex = DATA; names = " and ".join([", ".join(bs[:-1]), bs[-1]]) if len(bs) > 1 else bs[0]
    n = sum(v[0] for k, v in cells.items() if k[0] in bs); py = [sum(v[i] for k, v in cells.items() if k[0] in bs) for i in (3, 4)]
    s = sum(v[0] for k, v in sil.items() if k[0] in bs); t = sum(sum(v) for k, v in sil.items() if k[0] in bs)
    p, d, o = arm(bs, "plain"), arm(bs, "salt-diet"), arm(bs, "other")
    who = {"od": "every cell of the two OD results (%d cell projects, blocks %s)", "aeneas": "every Lean cell of this file (%d cell projects, blocks %s)"}.get(
        kind, "every cell that ran for this file (%d cell projects, block" + ("s" if len(bs) > 1 else "") + " %s)")
    a = ("*bench.* This reached " + who % (n, names) + ". When a command's output went straight to the agent, most `cat FILE` calls failed with an error, and the "
         "developer tools' python3 mostly ended 0 and printed nothing, because the fence denied the directory where the client keeps that output.")
    if kind == "od": a += " **Every configuration ran under it.** Bash results with a cat error: " + " · ".join(phrase(b, cells[(b, "plain")]) for b in bs) + "."
    elif kind == "aeneas": a += " Bash results with a cat error: " + " · ".join(phrase(w, cells[(b, "other")]) for b, w in zip(bs, ("Opus", "Sonnet"))) + "."
    else: a += " **Both arms ran under it.** Bash results with a cat error: " + phrase("plain", p) + " · " + phrase("salt-diet", d) + "; whether a difference of rate moved a comparison is not measured."
    a += " python3 calls that ended 0 and printed nothing: %d of %d." % (py[1], py[0])
    if kind == "aeneas":
        under = [c for c in VERUS_LZW if any(c in q for q in proj)]; bef = [c for c in VERUS_LZW if any(c in q for q in old)]; assert not under and len(bef) == len(VERUS_LZW), (under, bef)
        pil = [q for q in old | proj if re.match(r"cells-clb-a[os]-crc32-lean-aeneas-", q)]; assert pil and not set(pil) & proj
        a += (" **Both comparisons in this file are one-sided on it:** the Verus cells of §R2 and the CRC-32 pilot of 2026-09-30 ran before it, so no difference between "
              "them and the Lean cells can be separated from it.")
    elif kind == "nc":
        b = base("blockNC-2026-11-13/p1-baselines.tsv"); assert b[1] == 0; a += " The phase-1 baselines that prediction (i) counts (block N's cells) all ran before it."
    elif kind == "wc":
        b = base("blockWC-2026-11-15/p1-baselines.tsv"); assert b[0] == 0; a += " The phase-1 baselines that prediction (i) counts (block W's cells) all ran under it too."
    a += " The cells' own records were read for the sessions that called `bin/declare`. In those it moved no landing and no session's end; "
    if s == 0: a += "all %d joined sessions that landed were shown their landing receipt." % t
    else: a += ("of the %d joined sessions that landed, %s not shown the landing receipt. Over all %d such sessions in the census, the work after the landing is an "
                "estimated extra of %.1f %% (plain) and %.1f %% (salt-diet) of their cost." % (t, "1 was" if s == 1 else "%d were" % s, sum(v[0] for v in ex.values()), ex["plain"][1], ex["saltdiet"][1]))
    a += " A session that never called it was not examined, and most of the sessions the cost cap stopped are of that kind: the census holds %d phases that ended at the cap from 2026-10-17, and %d of them is among the sessions read" % (CAPS["all"], CAPS["read"])
    if kind == "aeneas":   # this file's own table names its capped cells; none may be the one the join read
        capped = re.findall(r"^  (clb\w+) +claude-\S+ +CAP-COST ", CUT.split(rd(f))[0], re.M); assert capped and not set(capped) & set(CAPS["ids"]), capped
        a += " (in this file, %d of the %d cells ended at the cap, and none of those was read)" % (len(capped), n)
    a += ". Whether it moved those ends is not measured, nor is its effect on anything else. Source: `evidence/o37-claude-stdout-2026-12-15/` (`limits.py` writes this paragraph from its tables)."
    return HEAD + "\n" + wrap(a) + "\n"
def wrap(s, w=150):
    out, l = [], ""
    for x in s.split(" "):
        if l and len(l) + 1 + len(x) > w: out.append(l); l = x
        else: l = (l + " " + x) if l else x
    return "\n".join(out + [l])
CUT = re.compile(r"\n## ⚖️ ADDENDUM — O37, 2026-12-15 \(census ADDENDUM 56\)")
def check(read):
    bad = []
    for f in F:
        t = read(f); k = len(CUT.findall(t))
        if k != 1: bad.append("%s: %d limits, want 1" % (f, k))
        elif t[CUT.search(t).start() + 1:] != para(f): bad.append("%s: its limit is not the one its tables give" % f)
    return bad
def rd(f): return open(os.path.join(V, f), encoding="utf-8").read()
DATA = load()
if __name__ == "__main__":
    a = sys.argv[1:] or ["--help"]
    if a == ["--print"]: print("\n".join("=== %s\n%s" % (f, para(f)) for f in F))
    elif a == ["--write"]:
        for f in F:
            t = rd(f); m = CUT.search(t); t = (t[:m.start() + 1] if m else t.rstrip("\n") + "\n\n") + para(f)   # composed before the file is opened: para() reads it
            open(os.path.join(V, f), "w", encoding="utf-8").write(t)
    elif a == ["--check"]:
        b = check(rd); print("\n".join(b) if b else "limits: 13 of 13 files end with their own paragraph"); sys.exit(1 if b else 0)
    elif a == ["--selftest"]:
        f, g = "RESULT-claude-blockNCO-2026-11-17.md", "RESULT-claude-blockTO-2026-11-22.md"; ok = 0
        for name, fake in (("a sibling's paragraph", lambda x: rd(x) if x != f else rd(x)[:CUT.search(rd(x)).start() + 1] + para(g)), ("one figure moved", lambda x: rd(x) if x != f else re.sub(r"plain (\d+) of", lambda m: "plain %d of" % (int(m.group(1)) + 1), rd(x))),
                           ("no limit", lambda x: rd(x) if x != f else rd(x)[:CUT.search(rd(x)).start()]), ("two limits", lambda x: rd(x) if x != f else rd(x) + "\n" + para(f)), ("a line after it", lambda x: rd(x) if x != f else rd(x) + "more\n")):
            b = check(fake); v = len(b) == 1 and b[0].startswith(f); ok += v; print("%s  %s: %s" % ("ok  " if v else "FAIL", name, b))
        c = check(rd); v = not c; ok += v; print("%s  the files as they are" % ("ok  " if v else "FAIL")); sys.exit(0 if ok == 6 else 1)
    else: print("usage: limits.py --write | --check | --print | --selftest"); sys.exit(64)
