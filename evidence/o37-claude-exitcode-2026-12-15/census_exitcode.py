#!/usr/bin/env python3
# census_exitcode.py OUT CONFIGDIR... (run box, read-only, no spend): in every Claude-lane session transcript of a cell (sub-agent transcripts included), how
# each Bash tool RESULT reached the subject. D = the result holds `operation not permitted: /tmp/claude-<uid>/cwd-<x>`, the client's own teardown
# line; E = the result opens with `Exit code 1`. Reads tool results of Bash calls only, never the model's text. Counts, no content.
# Z = a D+E result whose own text also prints a zero receipt (rc=0, exit 0, EXIT=0 and the like): a LOWER bound on "it succeeded, and read as failed".
# R1 / R0 = the SAME command string is the transcript's next Bash call, after a D+E result / after any other result: does a false failure get re-run?
# ONLY the config dirs named on the command line are read (names under the home directory); nothing is listed or guessed, and none named is a
# refusal. Inside them only project directories of cells are opened.
import collections, glob, json, os, re, sys
home = os.path.expanduser("~")
D = re.compile(r"operation not permitted: (?:/private)?/tmp/claude-\d+/cwd-")
Z = re.compile(r"(?<![A-Za-z0-9])(?:rc|exit|status|exit code)\s*[=: ]\s*0(?![0-9.])", re.I)
rows, n, ver = [], 0, collections.defaultdict(lambda: [0] * 5)
dirs = sorted(sys.argv[2:])
if not dirs or any("/" in x or not os.path.isdir(os.path.join(home, x)) for x in dirs): sys.exit("census_exitcode: REFUSE - name the config dirs to read, each a directory under the home directory")
for c in dirs:
    for d in sorted(glob.glob(os.path.join(home, c, "projects", "*cells*"))):
        proj = re.sub(r"^-Users-[a-z]+-", "", os.path.basename(d))
        for f in sorted(glob.glob(d + "/*.jsonl") + glob.glob(d + "/*/subagents/*.jsonl")):
            n += 1; uses = {}; k = [0] * 8; v = "?"; last = None
            for line in open(f, "rb"):
                try: r = json.loads(line)
                except Exception: continue
                if not isinstance(r, dict): continue
                v = r.get("version") or v
                m = r.get("message"); c2 = m.get("content") if isinstance(m, dict) else None
                for b in c2 if isinstance(c2, list) else []:
                    if not isinstance(b, dict): continue
                    if b.get("type") == "tool_use" and b.get("name") == "Bash": 
                        cmd = (b.get("input") or {}).get("command", ""); uses[b.get("id")] = cmd
                        if last and cmd and last[0] == cmd: k[6 if last[1] else 7] += 1
                        last = None
                    elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                        t = b.get("content")
                        if isinstance(t, list): t = "\n".join(x.get("text", "") for x in t if isinstance(x, dict))
                        t = str(t); e = bool(b.get("is_error")); d1 = bool(D.search(t)); e1 = e and t.startswith("Exit code 1\n")
                        k[0] += 1; k[1] += d1; k[2] += d1 and e1; k[3] += d1 and not e; k[4] += (not d1) and e; k[5] += d1 and e1 and bool(Z.search(t)); last = (uses[b["tool_use_id"]], d1 and e1)
            rows.append("\t".join([proj, os.path.basename(f), v] + [str(int(x)) for x in k]))
            for i in range(5): ver[v][i] += int(k[i])
open(sys.argv[1], "w").write("project\ttranscript\tclient\tbash\tD\tD_and_exit1\tD_not_error\tno_D_error\tD_exit1_with_zero_receipt\trerun_after_D_exit1\trerun_after_other\n" + "\n".join(rows) + "\n")
print("config dirs read", len(dirs), "transcripts", n)
print("client\tbash\tD\tD_and_exit1\tD_not_error\tno_D_error")
for v in sorted(ver): print(v, *ver[v], sep="\t")
