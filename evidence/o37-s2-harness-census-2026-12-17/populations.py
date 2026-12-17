#!/usr/bin/env python3
# populations.py S2CENSUS.tsv: s2census.tsv's rows summed into the four populations the paper reports (S1, S2-Lean, S2-Rust, O90's first
# stage), real episodes only (the `stub` client rows are dry runs), each also split into smoke and non-smoke (arm s0 or a SMOKE termination;
# S2-Rust's arm and termination come from its driver's landings logs, s2census.py's header).
# The root-to-population mapping: S1 = ~/bench/state rows of kind S1; S2-Lean = ~/bench/state rows of kind S2, ~/bench-a8, ~/bench-aw and
# ~/bench-c; S2-Rust = ~/bench-rust; O90 stage 1 = ~/bench/o90/state. Printed apart, outside the four: ~/bench-systems (an earlier
# Systems harness) and ~/bench-rust/specimen-unauditable (amendment 16's kept specimens, counted in no rate; the paper's blind-pass item
# reports two of them, PROVENANCE.md:151-154 and paper/saltbench-v1.tex:1056).
import csv, collections, sys
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
POP = {"~/bench-a8/state": "S2-Lean", "~/bench-aw/state": "S2-Lean", "~/bench-c/state": "S2-Lean", "~/bench-rust/state": "S2-Rust",
       "~/bench/o90/state": "O90-stage1", "~/bench-systems/state": "outside:systems-pilot",
       "~/bench-rust/specimen-unauditable": "outside:amend16-specimens"}
F = ["bash", "D", "DE1", "CAT", "SUB", "CATCALL", "CATCALL_ERR"]; agg = collections.defaultdict(collections.Counter)
for r in rows:
    if r["client"] == "stub": continue
    p = POP.get(r["statedir"]) or ({"S1": "S1", "S2": "S2-Lean"}[r["kind"]] if r["statedir"] == "~/bench/state" else None)
    if not p: continue
    part = "smoke" if (r["arm"] == "s0" or r["term"].startswith("SMOKE")) else "non-smoke"
    for k in ("all", part):
        agg[(p, k)]["episodes"] += 1
        for f in F: agg[(p, k)][f] += int(r[f])
print("population\tpart\tepisodes\tbash_results\tD(ADD.55 line)\tD_exit1\tCAT(ADD.56 line)\tsub-agent calls\tcat last, to the client\tof those, CAT")
tot = collections.Counter()
tns = collections.Counter()
for p in ("S1", "S2-Lean", "S2-Rust", "O90-stage1", "outside:systems-pilot", "outside:amend16-specimens"):
    for k in ("all", "non-smoke", "smoke"):
        a = agg.get((p, k))
        if not a: continue
        print("\t".join([p, k, str(a["episodes"])] + [str(a[f]) for f in F]))
        if k == "all" and not p.startswith("outside"): tot["episodes"] += a["episodes"]; [tot.__setitem__(f, tot[f] + a[f]) for f in F]
        if k == "non-smoke" and not p.startswith("outside"): tns["episodes"] += a["episodes"]; [tns.__setitem__(f, tns[f] + a[f]) for f in F]
print("\t".join(["FOUR POPULATIONS", "all", str(tot["episodes"])] + [str(tot[f]) for f in F]))
print("\t".join(["FOUR POPULATIONS", "non-smoke", str(tns["episodes"])] + [str(tns[f]) for f in F]))
