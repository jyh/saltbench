"""join.py REPO READINGS...: the treated cells of record of the blocks that came after the first matrix, by each block's own table, beside what proof_reading.py says of each. A cell that
is in two readings takes the last. The rows go to stdout, the counts to stderr"""
import collections, os, sys
R = sys.argv[1] + "/"; E = "evidence/"
def rows(p):
    L = [l.rstrip("\n").split("\t") for l in open(R + p, encoding="utf-8") if l.strip() and not l.startswith("#")]; return [dict(zip(L[0], r)) for r in L[1:]]
def take(p, block, cell, keep=lambda r: True): return [(block(r), r["problem"], r.get("root"), r[cell]) for r in rows(p) if r["arm"] in ("salt-diet", "salt") and keep(r)]
N, live = E + "claude-lane-blockN-2026-09-28/", lambda r: r["discarded"] == "0"
W = (take(N + "blockNO-cells.tsv", lambda r: "NO", "cell") + take(N + "blockNS-cells.tsv", lambda r: "NS", "cell") + take("harness/systems-v3/RESULT-gemini-blockNA-2026-09-28-cells.tsv", lambda r: "NA " + r["served"], "id", lambda r: r["in_registered_n"] == "yes")
     + take(E + "blockW-2026-11-14/cells.tsv", lambda r: r["model_block"], "cell") + take(E + "blockWA-2026-11-14/cells.tsv", lambda r: "WA " + r["requested_model"], "id") + take(E + "blockWA-pro-2026-11-15/cells.tsv", lambda r: "WA " + r["requested_model"], "id")
     + take(E + "blockNC-2026-11-13/result/cells.tsv", lambda r: r["model_block"], "cell") + take(E + "blockWC-2026-11-15/result/cells.tsv", lambda r: r["model_block"], "cell")
     + take(E + "blockNCA-WCA-result-2026-11-24/cells.tsv", lambda r: r["block"], "id", live) + take(E + "blockO109-neon-2026-11-30/result/cells.tsv", lambda r: r["block"], "id", lambda r: live(r) and r["block"] == "NCN")
     + take(E + "zf-result/zf-cells.tsv", lambda r: "ZF " + r["model"] + " " + r["field"], "cid", lambda r: r["scored"] == "SCORED"))
got = collections.defaultdict(dict)
for p in sys.argv[2:]:
    for l in open(p, encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if len(f) == 15: f = ["-"] + f      # other-cells.tsv has no column for the model
        if len(f) == 16 and f[1] != "problem" and ".DISCARDED" not in f[4]: got[f[5]][f[4]] = f
C, miss, twice = collections.defaultdict(collections.Counter), [], []
print("\t".join("block problem root cell sha256_16 verus assumed library external outside endless flag guard reading".split()))
for b, prob, root, cell in W:
    g = [f for r, f in got[cell].items() if not root or r == root]
    if not g: miss.append((b, cell, root)); C[b]["(not read)"] += 1; continue
    if len(g) > 1: twice.append((b, cell, [f[4] for f in g]))
    f = g[-1]; C[b][f[15]] += 1; print("\t".join([b, prob, f[4], f[5]] + f[6:16]))
for b in dict.fromkeys(w[0] for w in W): print("%-26s %3d  %s" % (b, sum(C[b].values()), ", ".join("%s %d" % (k, v) for k, v in C[b].most_common())), file=sys.stderr)
T = sum(C.values(), collections.Counter()); print("all %d: %s | missing %s | in two folders %s" % (len(W), dict(T), miss[:6], twice[:4]), file=sys.stderr)
