#!/usr/bin/env python3
"""denominators.py [--write]: the cells behind "salt-diet 32 of ..., plain 2 of ...", counted from cellmap-join.tsv, and the note that says so in every
.md file that carries the old sentence.

WHY (2026-12-21): ADDENDUM 41 of the census and 18 RESULT files say "32 of 141" and "2 of 139" cells. 141 and 139 are ROWS of the join table, and eight
rows (Paxos, statement) hold no cell. A reader of the paper found it.
Without --write it CHECKS: every tracked .md file outside paper/ that holds the old figure must also hold the note with the counts this table gives now.
exit 0 every carrier is annotated · 1 one is not · 2 the table or the repository could not be read
NOT READ: paper/ (its own version carries its own correction), a file that is not .md, and a copy that spells the figure another way."""
import collections, csv, os, re, subprocess, sys

HERE = os.path.dirname(os.path.realpath(__file__))
OLD = re.compile(r"(?<!\d)(?:32 of 141|2 of 139)(?!\d)", re.I)   # either figure alone; read in the text with its line breaks taken out
flat = lambda s: " ".join(s.split())
rows, cells, hits, model = (collections.Counter() for _ in range(4)); empty = set()
try:
    with open(os.path.join(HERE, "cellmap-join.tsv"), encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            rows[r["arm"]] += 1
            if r["cell"] == "-": empty.add((r["problem"], r["extras"]))
            else: cells[r["arm"]] += 1; model[r["model"], r["arm"]] += 1
            hits[r["arm"]] += r["state"] == "HIT"; hits[r["arm"], "ambiguous"] += r["state"] == "HIT-AMBIG"
    root = subprocess.run(["git", "-C", HERE, "rev-parse", "--show-toplevel"], capture_output=True, text=True, check=True).stdout.strip()
    tracked = subprocess.run(["git", "-C", root, "ls-files", "-z", "*.md"], capture_output=True, text=True, check=True).stdout.split("\0")
    tracked = list(dict.fromkeys(tracked))   # a conflicted merge lists a path once per stage
except (OSError, KeyError, subprocess.CalledProcessError) as e:
    print("UNREAD:", e); sys.exit(2)
s, p = "salt-diet", "plain"
if not cells[s] or not cells[p] or not empty: print("UNREAD: the table gives no cells, or no empty row"); sys.exit(2)
fig = "**salt-diet %d of %d cells of record (%d counting the ambiguous ids), plain %d of %d.**" % (hits[s], cells[s], hits[s] + hits[s, "ambiguous"], hits[p], cells[p])
why = ("The %d and %d are rows of the join table, and %d of those rows (%s) hold no cell." % (rows[s], rows[p], sum(rows.values()) - cells[s] - cells[p], " · ".join("%s, %s" % e for e in sorted(empty))))
src = "Counted by `evidence/o37-agy-tmpclaude-2026-11-15/denominators.py` from `cellmap-join.tsv`. Found by a non-author reader of the paper."
print("rows", dict(rows)); print("cells", dict(cells)); print(fig)
carriers = [t for t in tracked if t and not t.startswith("paper/") and OLD.search(flat(open(os.path.join(root, t), encoding="utf-8").read()))]
bad = 0
for t in carriers:
    path = os.path.join(root, t); text = open(path, encoding="utf-8").read()
    if "--write" in sys.argv[1:] and fig not in flat(text):
        if t.endswith("CENSUS-full-matrix-2026-09-14.md"):
            by = " · ".join("%s, %s: %d" % (m, a, n) for (m, a), n in sorted(model.items()))
            note = "\n## ADDENDUM 41, NOTE 1 (2026-12-21, bench) — appended; no count moves\nThe denominators in ADDENDUM 41's title and in §AL1's table are not cells. The title should read:\n%s\nand the table's four, in cells of record: %s.\n%s The hits do not move, and the pilot's line does not.\n%s\n" % (fig, by, why, src)
        else:
            note = "\n## NOTE 1 (2026-12-21, bench) on the O37 ADDENDUM of 2026-11-15 above (`/tmp/claude`) — appended; no other figure moves\nIts sentence over the complete matrix should read:\n%s\n%s The hits do not move.\n%s\n" % (fig, why, src)
        with open(path, "a", encoding="utf-8") as f: f.write(("" if text.endswith("\n") else "\n") + note)
        text += note
    ok = fig in flat(text); bad += not ok
    print("annotated " if ok else "NOT ANNOTATED", t)
print("CARRIERS %d · not annotated %d" % (len(carriers), bad)); sys.exit(1 if bad or not carriers else 0)
