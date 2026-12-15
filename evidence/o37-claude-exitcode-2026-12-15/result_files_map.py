# result_files_map.py <repo-root> census-exitcode.tsv — the RESULT-*.md files that hold an affected cell (a transcript project with D_and_exit1 > 0):
# every file naming the cell id as a whole word, and the block result whose root holds it (cells-clb-<blk>-… → RESULT-claude-block<BLK>-*.md).
# The form of evidence/o37-claude-gate-mkdtemp-2026-11-15/result_files_map.py. Prints: file, number of affected cells it names or holds.
import collections, csv, glob, os, re, sys
root, cen = sys.argv[1:3]; per = collections.defaultdict(set); aff = {}
for r in csv.DictReader(open(cen), delimiter="\t"):
    m = re.search(r"-([A-Za-z0-9]+)-repo$", r["project"])
    if m and int(r["D_and_exit1"]) > 0: aff.setdefault(m.group(1), set()).add(r["project"])
for f in glob.glob(os.path.join(root, "harness/*/RESULT-*.md")):
    rel = os.path.relpath(f, root); tok = set(re.findall(r"[A-Za-z0-9_]+", open(f, encoding="utf-8", errors="replace").read())); per[rel] |= set(aff) & tok
    b = re.search(r"RESULT-claude-block([A-Z]+)-\d", f)
    if b: per[rel] |= {c for c, ps in aff.items() if any(re.match(r"cells-clb-%s-" % b.group(1).lower(), p) for p in ps)}
for f in sorted(per):
    if per[f]: print("%s\t%d" % (f, len(per[f])))
