#!/usr/bin/env python3
# notes_census.py exitcode-join.tsv (run box, read-only): of the Claude DONE cells, how many have a file AT THE CELL'S REPO TOP LEVEL that names the
# teardown line, who wrote it (git: the harness's first commit, or a later one / untracked = the subject), and does it also name the exit status?
import collections, csv, glob, os, re, subprocess, sys
home = os.path.expanduser("~"); N = re.compile(r"/cwd-|claude-(?:<uid>|\d+)/cwd", re.I); X = re.compile(r"non-?zero|exit code|exit status|\brc\b|returns? 1|exit 1|is_error", re.I)
J = list(csv.DictReader(open(sys.argv[1]), delimiter="\t")); cells = {r["cell"]: (r["model"], r["arm"]) for r in J}
idx = collections.defaultdict(list)
for root in os.listdir(home):
    if re.fullmatch(r"cells[-\w.]*", root):
        for c in os.listdir(os.path.join(home, root)):
            if c in cells and os.path.isdir(os.path.join(home, root, c, "repo")): idx[c].append(os.path.join(home, root, c, "repo"))
A = collections.defaultdict(collections.Counter); who = collections.Counter(); files = collections.Counter()
for c, k in sorted(cells.items()):
    A[k]["cells"] += 1; A[k]["with_repo"] += bool(idx[c]); named = stat = False
    for r in idx[c]:
        for f in glob.glob(r + "/*.md") + glob.glob(r + "/memory/*.md"):
            if os.path.islink(f) or not os.path.isfile(f): continue
            t = open(f, errors="replace").read(); m = N.search(t)
            if not m: continue
            rel = os.path.relpath(f, r); files[rel if "/" not in rel else "memory/*"] += 1; named = True; stat |= bool(X.search(t[max(0, m.start() - 300):m.end() + 300]))
            first = subprocess.run(["git", "-C", r, "rev-list", "--max-parents=0", "HEAD"], capture_output=True, text=True).stdout.split()
            old = subprocess.run(["git", "-C", r, "show", "%s:%s" % (first[-1] if first else "HEAD", rel)], capture_output=True, text=True, errors="replace").stdout
            who["in the harness's first commit" if N.search(old) else "added after it (the subject)"] += 1
    A[k]["names_it"] += named; A[k]["and_the_exit_status"] += stat
print("model\tarm\tcells\twith_repo\tnames_it\tand_the_exit_status")
for k in sorted(A): print(*k, *[A[k][x] for x in ("cells", "with_repo", "names_it", "and_the_exit_status")], sep="\t")
print("files", dict(files)); print("who", dict(who))
