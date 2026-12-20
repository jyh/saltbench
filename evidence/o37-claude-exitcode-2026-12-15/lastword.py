#!/usr/bin/env python3
# lastword.py census-exitcode.tsv CONFIGDIR... (run box, read-only; only the config dirs named are read, as in census_exitcode.py): over exactly the transcripts that file lists (cells may be live), for its D results, the command word of the LAST simple command of the Bash call, split
# by whether the client flagged the result as an error. Tests the reading "a successful grep-like command is not flagged". Counts of words only.
import collections, csv, glob, json, os, re, sys
home = os.path.expanduser("~"); D = re.compile(r"operation not permitted: (?:/private)?/tmp/claude-\d+/cwd-")
POP = {(r["project"], r["transcript"]) for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")}; seen = 0
T = {True: collections.Counter(), False: collections.Counter()}
QUOTED = re.compile(r"""'[^']*'|"(?:[^"\\]|\\.)*\"""", re.S)   # a quoted `|` is not a pipe
def word(c):
    c = QUOTED.sub("Q", c.strip()).split("\n")[-1]; s = [x.strip() for x in re.split(r"\|\||&&|[;|]", c) if x.strip()]
    if not s: return "?"
    w = [x for x in s[-1].split() if not re.match(r"[A-Za-z_]\w*=", x)]
    if w and w[0] == "git" and len(w) > 1: return "git " + next((x for x in w[1:] if not x.startswith("-")), "?")
    return os.path.basename(w[0].strip("\"'(){}")) if w else "?"
if not sys.argv[2:] or any("/" in x or not os.path.isdir(os.path.join(home, x)) for x in sys.argv[2:]): sys.exit("lastword: REFUSE - name the config dirs to read, each a directory under the home directory")
for c in sorted(sys.argv[2:]):
    for d in sorted(glob.glob(os.path.join(home, c, "projects", "*cells*"))):
        for f in glob.glob(d + "/*.jsonl") + glob.glob(d + "/*/subagents/*.jsonl"):
            if (re.sub(r"^-Users-[a-z]+-", "", os.path.basename(d)), os.path.basename(f)) not in POP: continue
            seen += 1; u = {}
            for line in open(f, "rb"):
                try: r = json.loads(line)
                except Exception: continue
                m = r.get("message") if isinstance(r, dict) else None; c2 = m.get("content") if isinstance(m, dict) else None
                for b in c2 if isinstance(c2, list) else []:
                    if not isinstance(b, dict): continue
                    if b.get("type") == "tool_use" and b.get("name") == "Bash": u[b.get("id")] = (b.get("input") or {}).get("command", "")
                    elif b.get("type") == "tool_result" and b.get("tool_use_id") in u:
                        t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                        if D.search(t): T[bool(b.get("is_error"))][word(u[b["tool_use_id"]])] += 1
G = ("grep", "egrep", "fgrep", "rg", "find", "diff", "git diff", "git grep", "test", "[")
for e in (False, True):
    n = sum(T[e].values()); g = sum(T[e][w] for w in G)
    print("flagged as error" if e else "NOT flagged", n, "| last word in", G, g, "| top", [(w, k) for w, k in T[e].most_common(40) if "/" not in w][:10])
print("transcripts listed", len(POP), "read", seen)
