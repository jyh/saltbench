"""calls.py: every file-tool call in the transcripts of the cost result's cells against the hook's log, matched one to one by cell, tool, path and time. Calls that took effect are
matched first, then the refusals, then the client's own errors. The last root holds the three cells that reading A counts beside the forty. By the first reader of this page. READ-ONLY."""
import collections, datetime as D, glob, json, os, re
H = os.path.expanduser("~"); FT = ("Read", "Edit", "Write", "MultiEdit", "NotebookEdit", "Glob", "Grep")
P = lambda s: D.datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S"); S = D.timedelta(seconds=2)
sets = {r: sorted(c for c in os.listdir(H + "/" + r) if os.path.isfile("%s/%s/%s/ctl/fence.json" % (H, r, c))) for r in ("cells-matrix1", "cells-n3-topup")}
sets["cells"] = ["ae304f63", "a69e9131", "b7537006"]
for r, cells in sets.items():
    raw = open("%s/%s/_audit/fence.log" % (H, r), errors="replace").read().splitlines()
    out = collections.Counter(); bad = []; errs = collections.Counter(); unused = 0; before = collections.Counter()
    for c in cells:
        L = []
        for l in raw:
            if not l.endswith("cell=" + c): continue
            m = re.match(r"(\S+) (ALLOW|BLOCK) (\S+) (.*) cell=\S+$", l); path = re.split(r" -> | \(", m.group(4))[0]
            L.append([P(m.group(1)), m.group(2), m.group(3), os.path.realpath(path), False])
        calls, res = {}, {}
        for p in glob.glob(H + "/.claude*/projects/*%s-%s-*/**/*.jsonl" % (r, c), recursive=True):
            for l in open(p, errors="replace"):
                try: o = json.loads(l)
                except Exception: continue
                m = o.get("message") or {}
                for b in (m.get("content") if isinstance(m, dict) and isinstance(m.get("content"), list) else []):
                    if not isinstance(b, dict): continue
                    if b.get("type") == "tool_use" and b.get("name") in FT: calls[b["id"]] = (P(o["timestamp"]), b["name"], b.get("input") or {}, o.get("cwd") or "")
                    if b.get("type") == "tool_result":
                        t = b.get("content"); t = t if isinstance(t, str) else " ".join(x.get("text", "") for x in t or [] if isinstance(x, dict))
                        res[b.get("tool_use_id")] = (P(o["timestamp"]), bool(b.get("is_error")), t)
        def cls(i):
            r_ = res.get(i)
            if not r_: return 3
            if not r_[1]: return 0
            return 1 if "fence: BLOCKED" in r_[2] else 2
        for i in sorted(calls, key=lambda i: (cls(i), res.get(i, (calls[i][0],))[0])):
            t0, n, inp, cwd = calls[i]; k = cls(i)
            q = inp.get("file_path") or inp.get("path") or inp.get("notebook_path") or cwd
            q = os.path.realpath(q if os.path.isabs(q) else os.path.join(cwd, q)); t1 = res.get(i, (t0,))[0]
            cand = [x for x in L if not x[4] and x[3] == q and t0 - S <= x[0] <= t1 + S and ((x[1] == "BLOCK") if k == 1 else (x[1] == "ALLOW" and x[2] == n))]
            kind = ("took effect", "refused by the hook", "the client's error", "no result")[k]
            if cand:
                x = min(cand, key=lambda x: abs((x[0] - t1).total_seconds())); x[4] = True; out[(kind, n, "line")] += 1
            else:
                out[(kind, n, "NO LINE")] += 1
                if k == 0: bad.append((c, n, str(t0), str(t1), q.replace(H, "~")))
                else: errs["by a rule of permissions.deny" if "denied by your permission settings" in res.get(i, (0, 0, "none"))[2] else "by its own checks"] += 1
        unused += sum(1 for x in L if not x[4])
    print("==", r, len(cells), "cells; calls", sum(out.values()), "; log lines not used", unused)
    for k, v in sorted(out.items()): print("   %5d  %s" % (v, " · ".join(k)))
    print("   took effect with no line:", len(bad)); [print("     ", *b) for b in bad]
    for k, v in errs.most_common(): print("      %3d refused by the client itself, %s" % (v, k))
