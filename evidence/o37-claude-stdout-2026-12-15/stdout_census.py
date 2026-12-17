#!/usr/bin/env python3
# stdout_census.py CENSUS.tsv OUT.tsv CONFIGDIR... (run box, read-only, no spend; counts only, never the model's text)
# Over exactly the transcripts CENSUS.tsv lists (ADDENDUM 55's census, evidence/o37-claude-exitcode-2026-12-15/census-exitcode.tsv), every
# Bash call's RESULT, by how its LAST command reached the subject. A command "to the client" is one whose last segment has no stdout redirect,
# so its output went to the client's own file. "Ended 0" = the result holds the client's teardown line, `operation not permitted:
# /tmp/claude-<uid>/cwd-<x>`, so the command ran to its end (ADDENDUM 55). "Printed nothing" = once `Exit code N` and that line are taken away,
# nothing is left. A `cat: stdout: Operation not permitted` line anywhere in a result is a CAT ERROR.
# Printed: by era, the last command word's counts; by era and arm, cat errors over all Bash results; OUT.tsv, one row per cell from 2026-10-17.
# ONLY the config dirs named on the command line are read (names under the home directory); none named is a refusal.
import collections, csv, glob, json, os, re, sys

home = os.path.expanduser("~")
D = re.compile(r"^.*operation not permitted: (?:/private)?/tmp/claude-\d+/cwd-.*$", re.M)
CAT = re.compile(r"^cat: stdout: Operation not permitted$", re.M)
Q = re.compile(r"""'[^']*'|"(?:[^"\\]|\\.)*\"""", re.S)
WORDS = ("cat", "python", "declare", "rt", "bus", "tail", "head", "sed", "ls", "perl")


def last(c):
    """the last command segment: of the line that opens a heredoc, when there is one, else of the last line; quotes blanked first."""
    c = Q.sub("Q", c.strip())
    h = re.search(r"<<-?\s*(\w+|Q)", c)
    ln = next((x for x in c.split("\n") if "<<" in x), "") if h else c.split("\n")[-1]
    s = [x.strip() for x in re.split(r"\|\||&&|[;|]", ln) if x.strip()]
    return s[-1] if s else ""


def word(s):
    w = [x for x in s.split() if not re.match(r"[A-Za-z_]\w*=", x)]
    w = os.path.basename(w[0].strip("\"'(){}")) if w else "?"
    return "python" if w.startswith("python") else w


def era(day):
    return "to 10-06" if day <= "2026-10-06" else ("from 10-17" if day >= "2026-10-17" else "10-07..10-16")


def arm(proj):
    return "salt-diet" if "saltdiet" in proj or "salt-diet" in proj else ("plain" if "plain" in proj else ("placebo" if "placebo" in proj else "other"))


def block(proj):
    m = re.match(r"^cells-clb-([a-z0-9]+)-", proj)
    return m.group(1).upper() if m else "-"


if len(sys.argv) < 4: sys.exit("stdout_census: usage: stdout_census.py CENSUS.tsv OUT.tsv CONFIGDIR...")
POP = {(r["project"], r["transcript"]) for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")}
dirs = sorted(sys.argv[3:])
if any("/" in x or not os.path.isdir(os.path.join(home, x)) for x in dirs):
    sys.exit("stdout_census: REFUSE - name the config dirs to read, each a directory under the home directory")

K = collections.defaultdict(collections.Counter)        # era -> counter
A = collections.defaultdict(collections.Counter)        # (era, arm) -> counter
C = collections.defaultdict(collections.Counter)        # cell project -> counter (from 10-17)
DAYS = collections.defaultdict(set); DAY = collections.defaultdict(lambda: [0, 0]); seen = 0
for c in dirs:
    for d in sorted(glob.glob(os.path.join(home, c, "projects", "*cells*"))):
        proj = re.sub(r"^-Users-[a-z]+-", "", os.path.basename(d))
        for f in sorted(glob.glob(d + "/*.jsonl") + glob.glob(d + "/*/subagents/*.jsonl")):
            if (proj, os.path.basename(f)) not in POP: continue
            seen += 1; u = {}
            for line in open(f, "rb"):
                try: r = json.loads(line)
                except Exception: continue
                if not isinstance(r, dict): continue
                m = r.get("message"); c2 = m.get("content") if isinstance(m, dict) else None; day = (r.get("timestamp") or "")[:10]
                for b in c2 if isinstance(c2, list) else []:
                    if not isinstance(b, dict): continue
                    if b.get("type") == "tool_use" and b.get("name") == "Bash": u[b.get("id")] = (b.get("input") or {}).get("command", "")
                    elif b.get("type") == "tool_result" and b.get("tool_use_id") in u:
                        t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                        e = era(day); a = arm(proj); cat = bool(CAT.search(t)); DAYS[proj].add(e)
                        K[e]["bash results"] += 1; A[(e, a)]["bash results"] += 1; A[(e, a)]["cat error anywhere"] += cat
                        if e == "from 10-17": C[proj]["bash results"] += 1; C[proj]["cat error anywhere"] += cat
                        s = last(u[b["tool_use_id"]])
                        if re.search(r"(?<![0-9&])>", s): continue          # its stdout went to a file, not to the client
                        w = word(s)
                        if w not in WORDS: continue
                        body = re.sub(r"^Exit code \d+\n?", "", D.sub("", t)).strip(); ended = bool(D.search(t))
                        K[e][w + " last"] += 1; K[e][w + " last, ended 0"] += ended; K[e][w + " last, ended 0, printed nothing"] += ended and not body
                        if w == "cat":
                            K[e]["cat last, cat error"] += cat
                            if "2026-09-25" <= day <= "2026-10-20": DAY[(day, "x86" if "-x86" in proj else "v3")][0] += 1; DAY[(day, "x86" if "-x86" in proj else "v3")][1] += cat
                        if e == "from 10-17" and w in ("python", "declare"):
                            C[proj][w + " ended 0"] += ended; C[proj][w + " ended 0, printed nothing"] += ended and not body

print("transcripts read %d of %d listed" % (seen, len(POP)))
for e in sorted(K, reverse=True):
    print("== %s · bash results %d" % (e, K[e]["bash results"]))
    for w in WORDS:
        if K[e][w + " last"]:
            print("   %-8s last, to the client %6d · ended 0 %6d · ended 0 and printed nothing %5d%s" % (
                w, K[e][w + " last"], K[e][w + " last, ended 0"], K[e][w + " last, ended 0, printed nothing"],
                " · cat error %d" % K[e]["cat last, cat error"] if w == "cat" else ""))
print("== by era and arm: results with a cat error anywhere, of all Bash results")
for k in sorted(A, key=lambda x: (x[0] != "to 10-06", x[1])):
    v = A[k]; print("   %-11s %-9s %5d of %6d (%.1f %%)" % (k + (v["cat error anywhere"], v["bash results"], 100.0 * v["cat error anywhere"] / v["bash results"] if v["bash results"] else 0)))
print("== by day, 2026-09-25 to 2026-10-20, cat last to the client: day lane calls/stdout errors (lane x86 = the cells whose launcher sets CLAUDE_CODE_TMPDIR)")
print("   " + " · ".join("%s %s %d/%d" % (k[0][5:], k[1], DAY[k][0], DAY[k][1]) for k in sorted(DAY)))
both = sorted(p for p in DAYS if {"to 10-06", "from 10-17"} <= DAYS[p])
print("== cell projects with results in BOTH eras: %d %s" % (len(both), both[:10]))
cols = ["bash results", "cat error anywhere", "python ended 0", "python ended 0, printed nothing", "declare ended 0", "declare ended 0, printed nothing"]
with open(sys.argv[2], "w") as o:
    o.write("block\tarm\tcell_project\t" + "\t".join(x.replace(" ", "_").replace(",", "") for x in cols) + "\n")
    for p in sorted(C, key=lambda x: (block(x), arm(x), x)):
        o.write("\t".join([block(p), arm(p), p] + [str(C[p][x]) for x in cols]) + "\n")
print("== %s: %d cell projects from 2026-10-17, %d blocks" % (os.path.basename(sys.argv[2]), len(C), len({block(p) for p in C})))
