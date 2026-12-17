# parse_check.py: drive decljoin.calls_in on planted shapes, each with the answer it must give (a call, or none)
import importlib.util, sys
src = open(sys.argv[1]).read().split("\ndef iso(")[0]          # the parser only: nothing below it runs
ns = {}; exec(src, ns); f = ns["calls_in"]
cases = [("bin/declare landing \"x y\"", ["landing"]), ("cd /c/repo && bin/declare landing 'it works'", ["landing"]),
         ("./bin/declare done 'stuck'", ["done"]), ("python3 bin/declare landing s", ["landing"]), ("GIT_BIN=/usr/bin/git bin/declare landing s", ["landing"]),
         ("git add -A; git commit -m m\nbin/declare landing s 2>&1 | tail -3", ["landing"]), ("/Users/u/cells/c/repo/bin/declare landing s", ["landing"]),
         ("grep -n 'bin/declare landing' README.md", []), ("echo bin/declare landing s", []), ("cat bin/declare", []), ("declare -a arr=(1 2)", []),
         ("sed -n 1,20p bin/declare && bin/declare --help", []), ("cat <<EOF\nnote: run bin/declare landing x\nEOF", []),
         ("bin/declare landing \"unclosed", ["landing"]), ("(cd repo; bin/declare landing s)", ["landing"]),
         ("cat > NOTES.md <<'EOF'\nbin/declare landing when done\nEOF\nbin/declare done d", ["done"]),
         ("git commit -m \"fix\nbin/declare landing next\"", []), ("cat <<-X\n\tbin/declare landing y\n\tX", []),
         ("timeout 580 bin/declare landing \"x\" 2>&1 | tail -3", ["landing"]), ("timeout -k 5 300 bin/declare done r", ["done"]),
         ("nice -n 5 bin/declare landing s", ["landing"]), ("env -i PATH=/x bin/declare landing s", ["landing"]), ("timeout 60 cat bin/declare", [])]
bad = 0
for cmd, want in cases:
    got, fb = f(cmd); ok = got == want; bad += not ok
    print("%s %-60r want %-12s got %s%s" % ("ok  " if ok else "FAIL", cmd[:60], want, got, " (fallback)" if fb else ""))
print("parse_check: %d of %d" % (len(cases) - bad, len(cases))); sys.exit(1 if bad else 0)
