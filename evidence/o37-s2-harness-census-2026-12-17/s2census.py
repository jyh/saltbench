#!/usr/bin/env python3
# s2census.py OUT [--control JSONL]... STATEDIR... (run box, read-only, no spend). bench, 2026-12-17; paper's ask @141,869,226.
# In every archived S2-harness episode transcript (<STATEDIR>/ep-*/session.jsonl), the results of Bash tool calls:
#   D    = holds ADDENDUM 55's refused-write line: census_exitcode.py's needle, the same regex
#   DE1  = D and the result is an error opening `Exit code 1` (ADDENDUM 55's "succeeded and read as failed")
#   CAT  = holds ADDENDUM 56's line `cat: stdout: Operation not permitted` alone on a line: stdout_census.py's needle, the same regex
#   ONP  = holds `operation not permitted` in any case: a wider net, so another spelling of either line would show here
#   TMP  = holds `/tmp/claude` at all
# Per transcript also: client version, first and last record timestamps, models, and the episode's identity from its episode.log
# (S1 by `image=swebench`; else the LANDED line's task, stage, arm, term). Reads tool results of Bash calls only, never the model's text.
# SUB = tool calls named Task or Agent (a sub-agent launched): the episode archives keep the MAIN transcript only, so SUB says whether any was used.
# Paths are printed with the home directory as `~` (a public tree takes them).
# CATCALL = Bash calls whose LAST command is `cat` with no stdout redirect, so its output went straight to the client (ADDENDUM 56's
#   denominator; last(), word() and Q copied from evidence/o37-claude-stdout-2026-12-15/stdout_census.py); CATCALL_ERR = those holding CAT.
# S2-Rust's driver writes no LANDED line in episode.log: its landings are positional lines in <STATEDIR>/../logs/*landings*.log
#   (`ep-<id> <task> <arm> <term> <verdict> <metered>`), read for an episode whose episode.log has none. A line is taken only if its third
#   field is an arm id (`a<n>` or `s<n>`, episode_s2.sh's grammar): the Systems pilot's landings put the stage there and are not read.
# An episode with no session.jsonl is listed with its episode.log's last line and its landing line, if any.
# --control JSONL: a systems-cell transcript read by the SAME function first and printed as CONTROL (it must show D and/or CAT, or the
# needles are not reaching anything). A transcript that cannot be parsed is counted and named, never read as zero.
import collections, glob, json, os, re, sys
D = re.compile(r"operation not permitted: (?:/private)?/tmp/claude-\d+/cwd-")
CAT = re.compile(r"^cat: stdout: Operation not permitted$", re.M)
ONP = re.compile(r"operation not permitted", re.I)
TMP = re.compile(r"/tmp/claude")
Q = re.compile(r"""'[^']*'|"(?:[^"\\]|\\.)*\"""", re.S)
def last(c):
    """stdout_census.py's: the last command segment: of the line that opens a heredoc, when there is one, else of the last line; quotes blanked first."""
    c = Q.sub("Q", c.strip())
    h = re.search(r"<<-?\s*(\w+|Q)", c)
    ln = next((x for x in c.split("\n") if "<<" in x), "") if h else c.split("\n")[-1]
    s = [x.strip() for x in re.split(r"\|\||&&|[;|]", ln) if x.strip()]
    return s[-1] if s else ""
def word(s):
    w = [x for x in s.split() if not re.match(r"[A-Za-z_]\w*=", x)]
    w = os.path.basename(w[0].strip("\"'(){}")) if w else "?"
    return "python" if w.startswith("python") else w

def scan(f):
    k = collections.Counter(); uses = {}; ver = set(); models = set(); ts = []; bad = 0
    with open(f, "rb") as fh:
        for line in fh:
            try: r = json.loads(line)
            except Exception: bad += 1; continue
            if not isinstance(r, dict): continue
            if r.get("version"): ver.add(r["version"])
            if r.get("timestamp"): ts.append(r["timestamp"])
            m = r.get("message")
            if isinstance(m, dict) and m.get("model"): models.add(m["model"])
            c = m.get("content") if isinstance(m, dict) else None
            for b in c if isinstance(c, list) else []:
                if not isinstance(b, dict): continue
                if b.get("type") == "tool_use":
                    k["tool_use"] += 1
                    if b.get("name") == "Bash": uses[b.get("id")] = (b.get("input") or {}).get("command", ""); k["bash_use"] += 1
                    if b.get("name") in ("Task", "Agent"): k["SUB"] += 1
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                    t = b.get("content")
                    if isinstance(t, list): t = "\n".join(x.get("text", "") for x in t if isinstance(x, dict))
                    t = str(t); e = bool(b.get("is_error")); d = bool(D.search(t))
                    k["bash"] += 1; k["D"] += d; k["DE1"] += d and e and t.startswith("Exit code 1\n")
                    k["CAT"] += bool(CAT.search(t)); k["ONP"] += bool(ONP.search(t)); k["TMP"] += bool(TMP.search(t))
                    k["error"] += e
                    sl = last(uses[b["tool_use_id"]])
                    if not re.search(r"(?<![0-9&])>", sl) and word(sl) == "cat": k["CATCALL"] += 1; k["CATCALL_ERR"] += bool(CAT.search(t))
    return k, ver, models, (min(ts) if ts else "?"), (max(ts) if ts else "?"), bad

LAND = {}
def landings(sd):
    for lf in sorted(glob.glob(os.path.join(os.path.dirname(sd.rstrip("/")), "logs", "*landings*.log"))):
        for ln in open(lf, encoding="utf-8", errors="replace"):
            f = ln.split()
            if len(f) >= 4 and f[0].startswith("ep-") and re.fullmatch(r"[as][0-9]{1,2}", f[2]): LAND[f[0]] = (f[1], f[2], f[3], ln.strip())
def ident(epdir):
    p = os.path.join(epdir, "episode.log"); s = ""
    try: s = open(p, encoding="utf-8", errors="replace").read()
    except Exception: return ("?", "?", "?", "?", "?")
    kind = "S1" if "image=swebench" in s else "S2"
    m = re.search(r"LANDED (\S+) task=(\S+)(?: stage=(\S+))? arm=(\S+) term=(\S+)", s)
    if m: return (kind, m.group(2), m.group(3) or "-", m.group(4), m.group(5))
    L = LAND.get(os.path.basename(epdir))
    if L: return (kind, L[0], "-", L[1], L[2])
    m = re.search(r"task=(\S+)", s)
    return (kind, m.group(1) if m else "?", "?", "?", "no-LANDED")

args = sys.argv[1:]
if len(args) < 2: sys.exit("s2census: usage OUT [--control JSONL]... STATEDIR...")
out = args.pop(0); controls = []; dirs = []
while args:
    a = args.pop(0)
    if a == "--control": controls.append(args.pop(0))
    else: dirs.append(a)
if not dirs or any(not os.path.isdir(x) for x in dirs): sys.exit("s2census: REFUSE - every STATEDIR must be a directory")
F = ["tool_use", "bash_use", "bash", "error", "D", "DE1", "CAT", "ONP", "TMP", "SUB", "CATCALL", "CATCALL_ERR"]
HOME = os.path.expanduser("~")
def tilde(p): return "~" + p[len(HOME):] if p == HOME or p.startswith(HOME + "/") else p
for c in controls:
    k, ver, models, t0, t1, bad = scan(c)
    print("CONTROL", os.path.basename(c), "client", ",".join(sorted(ver)) or "?", " ".join(f"{x}={k[x]}" for x in F), "unparsed", bad)
rows = []; tot = collections.defaultdict(collections.Counter); span = collections.defaultdict(lambda: ["9", "0"]); cl = collections.defaultdict(set); md = collections.defaultdict(set)
n = 0; unparsed = []; nos = []
for sd in dirs:
    landings(sd)
    for ep in sorted(glob.glob(os.path.join(sd, "ep-*"))):
        f = os.path.join(ep, "session.jsonl")
        if not os.path.isfile(f):
            tot[(sd, "NO-session.jsonl")]["episodes"] += 1
            try: ll = [x for x in open(os.path.join(ep, "episode.log"), encoding="utf-8", errors="replace").read().splitlines() if x.strip()][-1]
            except Exception: ll = "(no episode.log)"
            L = LAND.get(os.path.basename(ep))
            nos.append(f"{tilde(ep)} | last episode.log line: {ll.replace(HOME, '~')[:170]} | landing: {L[3][:120] if L else 'none'}"); continue
        n += 1; k, ver, models, t0, t1, bad = scan(f); kind, task, stage, arm, term = ident(ep)
        if bad: unparsed.append(f"{tilde(f)} {bad}")
        key = (sd, kind); tot[key]["episodes"] += 1
        for x in F: tot[key][x] += k[x]
        if k["D"]: tot[key]["eps_with_D"] += 1
        if k["CAT"]: tot[key]["eps_with_CAT"] += 1
        span[key][0] = min(span[key][0], t0); span[key][1] = max(span[key][1], t1); cl[key] |= ver; md[key] |= models
        rows.append("\t".join([tilde(sd), os.path.basename(ep), kind, task, stage, arm, term, ",".join(sorted(ver)) or "?", ",".join(sorted(models)) or "?", t0, t1] + [str(k[x]) for x in F] + [str(bad)]))
open(out, "w").write("statedir\tepisode\tkind\ttask\tstage\tarm\tterm\tclient\tmodels\tfirst\tlast\t" + "\t".join(F) + "\tunparsed_lines\n" + "\n".join(rows) + "\n")
print("transcripts read", n, "state dirs", len(dirs))
for key in sorted(tot):
    t = tot[key]
    print("\t".join([tilde(key[0]), key[1], f"episodes={t['episodes']}", f"bash_results={t['bash']}", f"D={t['D']}", f"D_exit1={t['DE1']}", f"CAT={t['CAT']}",
                     f"ONP={t['ONP']}", f"TMP={t['TMP']}", f"eps_with_D={t['eps_with_D']}", f"eps_with_CAT={t['eps_with_CAT']}", f"SUB={t['SUB']}", f"CATCALL={t['CATCALL']}", f"CATCALL_ERR={t['CATCALL_ERR']}",
                     f"span={span[key][0][:10]}..{span[key][1][:10]}", "client=" + ",".join(sorted(cl[key])), "models=" + ",".join(sorted(md[key]))]))
print("transcripts with unparsed lines:", len(unparsed)); [print("  ", u) for u in unparsed[:20]]
print("episodes with no session.jsonl:", len(nos)); [print("  ", u) for u in nos]
