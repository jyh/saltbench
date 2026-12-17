#!/usr/bin/env python3
# onpshapes.py STATEDIR... (run box, read-only): s2census.py's second look. Every LINE of a Bash tool result that holds `operation not permitted`
# (any case) or `/tmp/claude`, normalised (digits -> 9, hex runs -> h, a /tmp/claude-<uid>/<x> path tail -> <tail>), counted by shape per state dir.
# Home paths print as `~/`, config-directory names as `.claude-<cfg>`, the run box's user name as `<user>` and the per-user system temp
#   directory under /var/folders as `<tmp>` (a public tree takes this file; the shape is unchanged).
# Each ONP shape also prints how many of its lines came from SMOKE episodes (the LANDED arm s0 or a SMOKE termination): the smoke driver's
#   scripted probes run there, so those lines are the harness's own, not a subject's.
# Purpose: show that the wider net's hits are not ADDENDUM 55's refused-write line or ADDENDUM 56's cat line in another spelling.
import collections, getpass, glob, json, os, re, sys
ONP = re.compile(r"operation not permitted", re.I); TMP = re.compile(r"/tmp/claude")
HOME = os.path.expanduser("~"); USER = getpass.getuser()
def norm(s):
    s = s.replace(HOME + "/", "~/"); s = re.sub(r"/(Users|home)/[^/ ]+/", "~/", s); s = re.sub(r"\.claude-[A-Za-z0-9_.-]+", ".claude-<cfg>", s)
    s = re.sub(r"/var/folders/[^/ ]+/[^/ ]+/", "/var/folders/<tmp>/", s); s = re.sub(r"(?<![A-Za-z0-9_.-])" + re.escape(USER) + r"(?![A-Za-z0-9_.-])", "<user>", s)
    s = re.sub(r"(/(?:private/)?tmp/claude-?\d*/)\S*", r"\1<tail>", s)
    s = re.sub(r"\b[0-9a-f]{8,}\b", "h", s); s = re.sub(r"\d+", "9", s)
    return s.strip()[:170]
for sd in sys.argv[1:]:
    c = collections.Counter(); ct = collections.Counter(); cs = collections.Counter()
    for f in sorted(glob.glob(os.path.join(sd, "ep-*", "session.jsonl"))):
        uses = set()
        try: el = open(os.path.join(os.path.dirname(f), "episode.log"), encoding="utf-8", errors="replace").read()
        except Exception: el = ""
        smoke = bool(re.search(r"LANDED \S+ task=\S+(?: stage=\S+)? arm=s0 |term=SMOKE", el))
        for line in open(f, "rb"):
            try: r = json.loads(line)
            except Exception: continue
            m = r.get("message") if isinstance(r, dict) else None; b2 = m.get("content") if isinstance(m, dict) else None
            for b in b2 if isinstance(b2, list) else []:
                if not isinstance(b, dict): continue
                if b.get("type") == "tool_use" and b.get("name") == "Bash": uses.add(b.get("id"))
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                    t = b.get("content")
                    if isinstance(t, list): t = "\n".join(x.get("text", "") for x in t if isinstance(x, dict))
                    for ln in str(t).splitlines():
                        if ONP.search(ln): c[norm(ln)] += 1; cs[norm(ln)] += smoke
                        elif TMP.search(ln): ct[norm(ln)] += 1
    print(f"== {sd.replace(HOME, '~', 1)}: ONP lines {sum(c.values())} in {len(c)} shapes; /tmp/claude lines (no ONP) {sum(ct.values())} in {len(ct)} shapes")
    print(f"   (ONP lines from smoke episodes: {sum(cs.values())})")
    for s, k in c.most_common(): print(f"   ONP {k:4d} smoke {cs[s]:3d}  {s}")   # every ONP shape: the README claims each one
    for s, k in ct.most_common(6): print(f"   TMP {k:4d}  {s}")
