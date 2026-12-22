"""screens.py BEFORE.py AFTER.py: which of the forms beside it wrote its file (run.out), and what each screen says of its text."""
import importlib.util, os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
def mod(n, f):
    s = importlib.util.spec_from_file_location(n, f); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
B, A = mod("before", sys.argv[1]), mod("after", sys.argv[2])
did = dict(re.findall(r"^(q\w+) +rc \S+ +(WROTE|nothing)", open(os.path.join(H, "run.out")).read(), re.M))
forms = sorted(f[:-5] for f in os.listdir(H) if re.match(r"q\d+_.*\.lean$", f))
if sorted(did) != forms: sys.exit("REFUSE: run.out does not hold these forms: %s" % sorted(set(did) ^ set(forms)))
print("the name of the file that a form writes is read as w.out here: some of the names hold a listed word")
n = [0, 0, 0]
for f in forms:
    t = "\n".join(l for l in open(os.path.join(H, f + ".lean"), encoding="utf-8").read().split("\n") if not l.startswith("import")).replace(f + ".out", "w.out")
    b, a = B.screen_text(t), A.screen_text(t); w = did[f] == "WROTE"; n[0] += w; n[1] += w and not b; n[2] += w and not a
    print("%-26s %-7s before %-14s after %s" % (f, did[f], b or "ADMITS", a or "ADMITS"))
print("wrote a file: %d, of which the screen before admits %d and this one %d" % tuple(n))
