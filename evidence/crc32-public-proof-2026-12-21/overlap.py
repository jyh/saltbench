#!/usr/bin/env python3
"""overlap.py -- does the Lean text a cell wrote for CRC-32 look like a proof that was public before the cell ran?

usage: python3 overlap.py <cells-dir> <public-dir> <model-dir>
  <cells-dir>/<root>/<cell>/**/*.lean   the cells' Lean files (not redistributed: README, "What is not here")
  <public-dir>/{lean-zip,wado,leanexe,silmaril}.lean   the four public texts at the commits in sources.tsv (lean-zip is two files, joined)
  <model-dir>/**/*.lean                 the x86 model the x86 cells were given

Per cell and public text, over Lean tokens with comments removed: L, the longest run of tokens both share, found exactly (every shared run of
four tokens is extended both ways); g6, how many distinct 6-token runs both share; names, the declaration names both use. Text the cell was GIVEN does not
count in any of the three: a file whose bytes occur in two or more cells, a file the harness generates, and the model. A file that two cells hold could
also be one that both copied, so each such file is compared with the public texts itself, and the longest run is printed. lean-zip was public before every cell. The other three were committed after every
cell, so what the cells share with them is what independent proofs of one fact share: the baseline.
Three planted cells are the positive controls: lean-zip's text added to a real cell verbatim, with each of its declared names changed, and its first half alone.
rc 1 if a plant is not found (verbatim: L is the whole text; renamed: g6 above every real cell's; half: L is the half), or if a given file shares 60 tokens
or more with a public text, else 0."""
import collections, glob, hashlib, os, re, sys
from multiprocessing import Pool

CELLS, PUBDIR, MODELDIR = (sys.argv[1:4] + [None] * 3)[:3]
KEYS = ("lean-zip", "wado", "leanexe", "silmaril")
GENERATED = {"Translation.lean", "O37Check.lean"}
MIN_OWN = 150   # tokens; below this a cell wrote no proof to compare
SMOKE = {"cells-clb-x86w-crc32-saltdiet/clbwcs01", "cells-x86-agy-smoke-salt/xass01"}   # plumbing runs, never scored: compared, and left out of the summary


def rd(p):
    with open(p, encoding="utf-8", errors="replace") as f:
        return f.read()


def strip(s):
    return re.sub(r"--[^\n]*", " ", re.sub(r"/-.*?-/", " ", s, flags=re.S))


TOK = re.compile(r"[A-Za-z_][\w'!?.]*|0x[0-9a-fA-F]+|\d+|[^\sA-Za-z0-9_]")
DECL = re.compile(r"(?:theorem|lemma|def|abbrev|instance)\s+([A-Za-z_][\w'.]*)")
toks = lambda s: TOK.findall(strip(s))
names = lambda s: {n.split(".")[-1] for n in DECL.findall(strip(s))}
grams = lambda t, n: {tuple(t[i:i + n]) for i in range(len(t) - n + 1)}
flat = lambda t: "\0" + "\0".join(t) + "\0"


def longest(t, p, given):
    """The longest run of tokens that t and p share and that stands in none of the flat texts in given. Exact: a run counts by its maximal extension,
    and a run that a given text holds is held there with every part of it."""
    at = collections.defaultdict(list)
    for j in range(len(p) - 3):
        at[tuple(p[j:j + 4])].append(j)
    best = 0
    for i in range(len(t) - 3):
        for j in at.get(tuple(t[i:i + 4]), ()):
            if i and j and t[i - 1] == p[j - 1]:
                continue   # not the start of its run
            n = 4
            while i + n < len(t) and j + n < len(p) and t[i + n] == p[j + n]:
                n += 1
            if n > best and not any(flat(t[i:i + n]) in g for g in given):
                best = n
    return best


def load():
    cells, seen = collections.defaultdict(dict), collections.defaultdict(set)
    for p in glob.glob(os.path.join(CELLS, "*", "*", "**", "*.lean"), recursive=True):
        c = "/".join(os.path.relpath(p, CELLS).split(os.sep)[:2]); b = rd(p); h = hashlib.sha256(b.encode()).hexdigest()
        cells[c][h] = (os.path.basename(p), b); seen[h].add(c)
    return [(c, "\n".join(b for h, (n, b) in sorted(cells[c].items()) if len(seen[h]) == 1 and n not in GENERATED),
             "\n".join(b for h, (n, b) in sorted(cells[c].items()) if len(seen[h]) > 1)) for c in sorted(cells)]


def init(pub, model):
    global PT, PN, MN, M6, MF
    PT = {k: toks(v) for k, v in pub.items()}; PN = {k: names(v) for k, v in pub.items()}; MN = names(model); M6 = grams(toks(model), 6); MF = flat(toks(model))


def one(a):
    c, own, giv = a; t = toks(own)
    if len(t) < MIN_OWN:
        return c, len(t), None
    gt = toks(giv); on = names(own) - names(giv) - MN; g6 = grams(gt, 6) | M6; o6 = grams(t, 6); r = {}
    for k in KEYS:
        L = longest(t, PT[k], (flat(gt), MF))
        r[k] = (L, len((o6 & grams(PT[k], 6)) - g6), sorted(on & PN[k]))
    return c, len(t), r


def main():
    if not MODELDIR:
        sys.exit(__doc__)
    pub = {k: rd(os.path.join(PUBDIR, k + ".lean")) for k in KEYS}
    model = "\n".join(rd(p) for p in sorted(glob.glob(os.path.join(MODELDIR, "**", "*.lean"), recursive=True)))
    cells = load(); init(pub, model); lz = pub["lean-zip"]; ren = lz
    for n in sorted(names(lz), key=len, reverse=True):
        ren = re.sub(r"\b" + re.escape(n) + r"\b", "q_" + hashlib.md5(n.encode()).hexdigest()[:6], ren)
    host = min((x for x in cells if len(toks(x[1])) >= MIN_OWN), key=lambda x: (abs(len(toks(x[1])) - 2300), x[0]))
    half = "\n".join(lz.split("\n")[:lz.count("\n") // 2]); nh = len(toks(half))
    plants = [("PLANT/verbatim", host[1] + "\n" + lz, host[2]), ("PLANT/names-changed", host[1] + "\n" + ren, host[2]), ("PLANT/first-half", host[1] + "\n" + half, host[2])]
    given = {b for _, _, g in cells for b in [g] if g}
    gmax = {k: max([longest(toks(b), PT[k], (MF,)) for b in given], default=0) for k in KEYS}
    with Pool(min(6, os.cpu_count() or 1), init, (pub, model)) as p:
        rows = p.map(one, cells + plants, chunksize=1)
    print("cell\town_tokens\t" + "\t".join(f"{k}:L\t{k}:g6\t{k}:names" for k in KEYS))
    for c, n, r in rows:
        print(f"{c}\t{n}\t" + ("\t".join(f"{r[k][0]}\t{r[k][1]}\t{','.join(r[k][2]) or '-'}" for k in KEYS) if r else "no proof of its own"))
    every = [(c, r) for c, n, r in rows if r and not c.startswith("PLANT")]; real = [x for x in every if x[0] not in SMOKE]; pl = {c: r for c, n, r in rows if c.startswith("PLANT")}
    size = {k: len(PT[k]) for k in KEYS}
    print(f"\n# cells read {len(cells)} · compared {len(every)}, {len(real)} of them scored (the lines below are over those) · without a proof of their own {len(cells) - len(every)}; plants added to {host[0]}")
    for k in KEYS:
        g = sorted(r[k][1] for _, r in real); m = len(g) // 2; med = g[m] if len(g) % 2 else (g[m - 1] + g[m]) / 2
        print(f"# {k}: {size[k]} tokens · longest run over the cells {max(r[k][0] for _, r in real)} · g6 median {med} max {g[-1]} · "
              f"g6 max per 100 tokens of it {100 * g[-1] / size[k]:.1f} · names shared {sorted({x for _, r in real for x in r[k][2]})}")
    ab = [c for c, r in real if r["lean-zip"][1] / size["lean-zip"] > max(r[k][1] / size[k] for k in KEYS[1:])]
    print(f"# cells whose g6 per token is higher for lean-zip than for all three later texts: {len(ab)} {ab}")
    v, w = pl["PLANT/verbatim"]["lean-zip"], pl["PLANT/names-changed"]["lean-zip"]; top = max(r["lean-zip"][1] for _, r in every)
    h = pl["PLANT/first-half"]["lean-zip"]; bad = [k for k in KEYS if gmax[k] >= 60]
    ok = v[0] == size["lean-zip"] and w[1] > top and h[0] >= nh and not bad
    print(f"# files held by two or more cells, longest run with each public text: {gmax}{' · A GIVEN FILE HOLDS PUBLIC TEXT: ' + str(bad) if bad else ''}")
    print(f"# plants: verbatim L {v[0]} g6 {v[1]} · names changed L {w[0]} g6 {w[1]} · first half ({nh} tokens) L {h[0]} g6 {h[1]} · highest real g6 {top} · {'FOUND' if ok else 'NOT FOUND'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
