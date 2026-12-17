#!/usr/bin/env python3
# o90land.py CONFIGDIR... (read-only, counts only): the O90 stage-2 cells (projects cells-clb-o9p-* and cells-clb-o9u-*) land by `../land`, a bash script
# that prints with echo, not by bin/declare. Every Bash call that runs ../land or ./land, by the `land:` line its result showed the subject.
import collections, glob, json, os, re, sys
home = os.path.expanduser("~"); L = re.compile(r"(?:^|[;&|(\s])\.{1,2}/land(?:\s|$)"); R = re.compile(r"^land: (LANDED|REFUSED)", re.M); K = collections.Counter()
for c in sorted(sys.argv[1:]):
    for f in sorted(glob.glob(os.path.join(home, c, "projects", "-Users-*-cells-clb-o9[pu]-*", "*.jsonl"))):
        uses = set()
        for l in open(f, "rb"):
            try: r = json.loads(l)
            except Exception: continue
            m = r.get("message") if isinstance(r, dict) else None
            for b in (m.get("content") if isinstance(m, dict) and isinstance(m.get("content"), list) else []):
                if not isinstance(b, dict): continue
                if b.get("type") == "tool_use" and b.get("name") == "Bash" and L.search((b.get("input") or {}).get("command", "")): uses.add(b.get("id"))
                elif b.get("type") == "tool_result" and b.get("tool_use_id") in uses:
                    t = b.get("content"); t = t if isinstance(t, str) else "\n".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                    x = R.findall(t); K["SHOWN land: " + x[-1] if x else "SHOWN NOTHING"] += 1
print("O90 stage-2 land calls: %d · %s" % (sum(K.values()), dict(sorted(K.items()))))
