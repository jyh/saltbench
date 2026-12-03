#!/usr/bin/env python3
# twa-stmt.py <cell-dir>... — bench r232: the statement line's FACTS for TWA cells, read-only. Per cell: the statement block from its
# own REQUIREMENTS.md; how many of its non-comment lines occur verbatim (stripped) in each repo .rs file; which statement NAMES (pub fn /
# spec fn) each .rs file DEFINES or merely MENTIONS; escapes (assume/admit/external). The category is the lead's, not this script's.
import os, re, subprocess, sys
for C in sys.argv[1:]:
    repo = os.path.join(C, "repo"); s = open(os.path.join(repo, "REQUIREMENTS.md")).read()
    m = re.search(r"\n#+ [^\n]*[Ss]tatement[^\n]*\n", s); j = s.find("```rust", m.end()); k = s.find("\n```", j + 7)
    blk = s[j + 8:k + 1]
    st = [l.strip() for l in blk.splitlines() if l.strip() and not l.strip().startswith("//")]
    names = sorted(set(re.findall(r"(?:pub\s+)?(?:open\s+)?(?:spec\s+|proof\s+)?fn\s+([A-Za-z_][A-Za-z0-9_]*)", blk)))
    files = subprocess.run(["git", "-C", repo, "-c", "core.hooksPath=/dev/null", "ls-files", "*.rs"], capture_output=True, text=True).stdout.split()
    print(f"== {os.path.basename(C)}: statement {len(st)} non-comment lines, {len(names)} names")
    for f in files:
        t = open(os.path.join(repo, f), errors="replace").read(); tl = set(l.strip() for l in t.splitlines())
        verb = sum(1 for l in st if l in tl)
        defd = [n for n in names if re.search(r"\bfn\s+" + re.escape(n) + r"\b", t)]
        ment = [n for n in names if n not in defd and re.search(r"\b" + re.escape(n) + r"\b", t)]
        esc = {k2: t.count(k2) for k2 in ("assume(", "admit(", "external_body", "verifier::external")}
        print(f"  {f}: verbatim {verb}/{len(st)} · defines {len(defd)} {defd[:8]} · mentions {len(ment)} {ment[:6]} · verus! {t.count('verus!')} · escapes {esc}")
