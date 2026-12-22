"""unproven_cells.py: the cells of record that the token meter calls NO-COMMAND-PROVEN-OK (each completed command marked, or without output), by block and arm: their commands, the marked, the marked whose only mark is the xcrun cache line, the ones without output, and the cells where every mark is that line. Read-only."""
import glob, importlib.util, json, os, re, collections
D = os.path.dirname(os.path.abspath(__file__)); sp = importlib.util.spec_from_file_location("ch", D + "/command_hazard_v3.py"); ch = importlib.util.module_from_spec(sp); sp.loader.exec_module(ch)
SHIM = re.compile(r"^.*error: couldn't create cache file '[^']*xcrun_db-[^']*' \(errno=Operation not permitted\)\s*$", re.M)
T = collections.Counter()
for lv in ("b4", "s3", "l5", "l6", "l7", "l8"):
    for root in sorted(glob.glob(D + "/rec/" + lv + "/cells-*")):
        a = ch.arm_of(root)
        for c in sorted(glob.glob(root + "/*")):
            n = m = o = e = 0
            for s in glob.glob(c + "/ctl/stream-*.ndjson"):
                for l in open(s, encoding="utf-8", errors="replace"):
                    try: d = json.loads(l)
                    except Exception: continue
                    su = d.get("step_update") or {}
                    if d.get("event") != "step_update" or su.get("tool_name") != "run_command" or su.get("state") != "DONE": continue
                    x = (su.get("tool_info") or {}).get("output") or ""; n += 1; e += not x.strip()
                    if ch.command_failed(x): m += 1; o += not ch.command_failed(SHIM.sub("", x))
            if n and m + e == n: T[lv, a, "empty"] += e; T[lv, a, "marked"] += m; T[lv, a, "cells"] += 1; T[lv, a, "commands"] += n; T[lv, a, "only the line"] += o; T[lv, a, "whole cells"] += (o == m)
for k in sorted({x[:2] for x in T}): print(k, {q: T[k + (q,)] for q in ("cells", "commands", "marked", "only the line", "empty", "whole cells")})
