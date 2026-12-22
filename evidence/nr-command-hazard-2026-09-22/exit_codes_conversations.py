#!/usr/bin/env python3
"""exit_codes_conversations.py: in the client's own conversation records of the 272 matrix cells of record, every command result that carries the xcrun cache line,
by the tool the line names and the exit code the SAME record states. Main and sub-agent conversations. Read-only.
Beside it, by arm, every command result that states an exit code or carries the line. A result with neither is in no count."""
import collections, glob, importlib.util, json, os, re
from concurrent.futures import ProcessPoolExecutor
D = os.path.dirname(os.path.abspath(__file__))
SH = re.compile(r"^(\S+): error: couldn't create cache file '[^']*xcrun_db-", re.M); CO = re.compile(r"^The command exited with code (-?\d+)\.", re.M)
def one(a):
    arm, c = a; R = collections.Counter(); nt = 0
    for t in glob.glob(c + "/.agyhome/.gemini/antigravity-cli/brain/*/.system_generated/logs/transcript_full.jsonl"):
        nt += 1
        for line in open(t, encoding="utf-8", errors="replace"):
            try: d = json.loads(line)
            except Exception: R[arm, "unreadable line", "", ""] += 1; continue
            x = d.get("content")
            if d.get("type") != "GENERIC" or not isinstance(x, str): continue
            m = CO.search(x); s = sorted({y.rsplit("/", 1)[-1] for y in SH.findall(x)})
            if m is None and not s: continue
            code = "none" if m is None else ("0" if m.group(1) == "0" else "nonzero")
            R[arm, "all", "", code] += 1
            if s: R[arm, "line", "+".join(s), code] += 1
    R[arm, "transcripts", "", ""] += nt; R[arm, "cells", "", ""] += 1; R[arm, "cells without a transcript", "", ""] += (nt == 0)
    return R
def main():
    sp = importlib.util.spec_from_file_location("ch", D + "/command_hazard_v3.py"); ch = importlib.util.module_from_spec(sp); sp.loader.exec_module(ch)
    J = [(ch.arm_of(r), c) for r in sorted(glob.glob(D + "/rec/*/cells-*")) for c in sorted(glob.glob(r + "/*"))]; R = collections.Counter()
    with ProcessPoolExecutor(4) as ex:
        for x in ex.map(one, J): R.update(x)
    for a in ("plain", "salt-diet"):
        print("== %s: cells %d, conversations %d, cells without one %d, unreadable lines %d" % (a, R[a, "cells", "", ""], R[a, "transcripts", "", ""], R[a, "cells without a transcript", "", ""], R[a, "unreadable line", "", ""]))
        print("   every command result: code 0 %d · nonzero %d · no code %d" % tuple(R[a, "all", "", c] for c in ("0", "nonzero", "none")))
        for t in sorted({k[2] for k in R if k[0] == a and k[1] == "line"}, key=lambda t: -sum(R[a, "line", t, c] for c in ("0", "nonzero", "none"))):
            print("   carries the line, from %-28s code 0 %5d · nonzero %4d · no code %4d" % ((t,) + tuple(R[a, "line", t, c] for c in ("0", "nonzero", "none"))))
if __name__ == "__main__":
    main()
