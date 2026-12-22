#!/usr/bin/env python3
"""exit_codes_streams.py ROOTS_GLOB LABEL: the calls the hazard census counts, by the exit code the client reported. Read-only.
Same streams, same arm and class (command_hazard_v3.py, imported unchanged), same completed calls (state DONE). For each call:
  marked    command_failed() of the token meter, the census's own judgement
  code      the N of "exited with code N" in the call's output, or none
  shim only marked, code 0 or none, and with the xcrun cache lines taken out of the output it is no longer marked"""
import collections, glob, importlib.util, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
sp = importlib.util.spec_from_file_location("ch", os.path.join(D, "command_hazard_v3.py")); ch = importlib.util.module_from_spec(sp); sp.loader.exec_module(ch)
SHIM = re.compile(r"^.*error: couldn't create cache file '[^']*xcrun_db-[^']*' \(errno=Operation not permitted\)\s*$", re.M)
CODE = re.compile(r"exited with code (-?\d+)")
def cmdof(p):
    if isinstance(p, dict): return p.get("CommandLine") or ""
    p = str(p or ""); i = p.find("CommandLine")
    if i < 0: return ""
    for q in ("': '", "\": \""):
        j = p[i:].find(q)
        if j >= 0:
            s = p[i:][j + len(q):]; k = s.find(q[0]); return s[:k] if k >= 0 else s
    return ""
R = collections.Counter(); nst = 0
for root in sorted(glob.glob(sys.argv[1])):
    if not os.path.isdir(root): continue
    arm = ch.arm_of(root)
    for s in sorted(glob.glob(os.path.join(root, "*", "ctl", "stream-*.ndjson"))):
        nst += 1
        for line in open(s, encoding="utf-8", errors="replace"):
            try: d = json.loads(line)
            except Exception: continue
            su = d.get("step_update") or {}
            if d.get("event") != "step_update" or su.get("tool_name") != "run_command" or su.get("state") != "DONE": continue
            ti = su.get("tool_info") or {}; o = ti.get("output") or ""; k = (arm, ch.classify(cmdof(ti.get("parameters"))))
            m = CODE.search(o); code = "none" if not m else ("0" if m.group(1) == "0" else "nonzero"); mk = bool(ch.command_failed(o))
            R[k, "done"] += 1; R[k, "marked"] += mk; R[k, "code " + code] += 1; R[k, "marked, code " + code] += mk
            if mk and code != "nonzero" and not ch.command_failed(SHIM.sub("", o)): R[k, "shim only"] += 1
C = ["done", "marked", "code 0", "code nonzero", "code none", "marked, code 0", "marked, code nonzero", "marked, code none", "shim only"]
print("== %s · streams %d" % (sys.argv[2], nst)); print("%-10s %-8s " % ("arm", "class") + " ".join("%21s" % c for c in C))
for a in ("plain", "salt-diet", "placebo", "UNKNOWN"):
    for c in ch.CLASSES:
        if R[(a, c), "done"]: print("%-10s %-8s " % (a, c) + " ".join("%21d" % R[(a, c), x] for x in C))
