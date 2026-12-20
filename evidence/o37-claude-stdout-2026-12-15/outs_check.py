# outs_check.py: where decljoin.calls_in says each call's stdout goes, on planted shapes
import sys
src = open(sys.argv[1]).read().split("\ndef iso(")[0]; ns = {}; exec(src, ns); f = ns["calls_in"]; O = ns["OUTS"]
cases = [("bin/declare landing s", "direct"), ("bin/declare landing s 2>&1", "direct"), ("bin/declare landing s 2>&1 | tail -3", "piped"),
         ("bin/declare landing s > out.txt", "piped"), ("bin/declare landing s >> o 2>&1", "piped"), ("bin/declare landing s &> o", "piped"),
         ("bin/declare landing s 2>/dev/null", "direct"), ("timeout 9 bin/declare landing s; echo rc=$?", "direct"), ("bin/declare landing s && git log -1", "direct")]
bad = 0
for cmd, want in cases:
    f(cmd); got = O[-1] if O else None; bad += got != want
    print("%s %-45r want %-6s got %s" % ("ok  " if got == want else "FAIL", cmd, want, got))
print("outs_check: %d of %d" % (len(cases) - bad, len(cases))); sys.exit(1 if bad else 0)
