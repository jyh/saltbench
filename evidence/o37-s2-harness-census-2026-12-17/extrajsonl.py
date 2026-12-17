#!/usr/bin/env python3
# extrajsonl.py STATEDIR... (run box, read-only): every *.jsonl under an episode directory OTHER than its session.jsonl (the episode scripts'
# configdir-projects/ copy of the config dir's projects tree). Per file: is it the episode's own session (same session id, byte-equal or
# not), a sub-agent transcript (a subagents/ path), or another session; its Bash results; and ADDENDUM 55's and 56's needles (s2census.py's).
import collections, glob, hashlib, json, os, re, sys
D = re.compile(r"operation not permitted: (?:/private)?/tmp/claude-\d+/cwd-")
CAT = re.compile(r"^cat: stdout: Operation not permitted$", re.M)
def scan(f):
    k = collections.Counter(); uses = set()
    for line in open(f, "rb"):
        try: r = json.loads(line)
        except Exception: k["unparsed"] += 1; continue
        m = r.get("message") if isinstance(r, dict) else None; c = m.get("content") if isinstance(m, dict) else None
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict): continue
            if b.get("type") == "tool_use" and b.get("name") == "Bash": uses.add(b.get("id"))
            elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                t = b.get("content")
                if isinstance(t, list): t = "\n".join(x.get("text", "") for x in t if isinstance(x, dict))
                t = str(t); k["bash"] += 1; k["D"] += bool(D.search(t)); k["CAT"] += bool(CAT.search(t))
    return k
def h(f): return hashlib.sha256(open(f, "rb").read()).hexdigest()
HOME = os.path.expanduser("~")
for sd in sys.argv[1:]:
    cls = collections.Counter(); tot = collections.defaultdict(collections.Counter); eps = set()
    for ep in sorted(glob.glob(os.path.join(sd, "ep-*"))):
        main = os.path.join(ep, "session.jsonl"); mh = h(main) if os.path.isfile(main) else None
        for f in sorted(os.path.join(dp, n) for dp, dn, fn in os.walk(ep) for n in fn if n.endswith(".jsonl")):   # os.walk: hidden names too (kent NOTE 1)
            if f == main: continue
            rel = os.path.relpath(f, ep); eps.add(ep)
            if "/subagents/" in "/" + rel: c = "subagent"
            elif mh and h(f) == mh: c = "copy-of-session"
            else:
                sid = os.path.basename(f)[:-6]; same = False
                try: same = sid in open(os.path.join(ep, "episode.log"), encoding="utf-8", errors="replace").read()
                except Exception: pass
                c = "same-session-not-equal" if same else ("stub-dir" if "/-stub/" in "/" + rel else "other-session")
            cls[c] += 1; k = scan(f)
            for x in ("bash", "D", "CAT", "unparsed"): tot[c][x] += k[x]
    print(f"== {sd.replace(HOME, '~', 1)}: episodes with extra jsonl {len(eps)}; files by class {dict(cls)}")
    for c in sorted(tot): print(f"   {c}: bash_results={tot[c]['bash']} D={tot[c]['D']} CAT={tot[c]['CAT']} unparsed_lines={tot[c]['unparsed']}")
