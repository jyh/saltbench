"""fence_mutants.py REPO: defects planted in deny_terms, in each of the two checkers, each run through the fence kit of its own checker"""
import subprocess, sys, os, shutil, tempfile, time, concurrent.futures as cf
R = sys.argv[1]
M = [("F1 a tree is not resolved", 'os.path.realpath(os.path.expanduser(p)) for p in trees', 'os.path.expanduser(p) for p in trees'),
     ("F2 a prefix's folder is not resolved", '; d = os.path.realpath(d)\n', '\n'),
     ("F3 what a denied name links to is not denied", 'if f.startswith(name) and os.path.islink', 'if False and os.path.islink'),
     ("F4 no prefix is denied", '    for p in prefixes:\n', '    for p in ():\n')]
K = [("s2lean/check.py", "s2lean/selftest_vac_probe_fence.py"), ("s2rust/check_verus.py", "s2rust/selftest_fence_verus.py")]
def one(a):
    (n, x, y), (f, k) = a; d = tempfile.mkdtemp(); t = d + "/harness"; os.makedirs(t)
    for s in ("s2lean", "s2rust"): shutil.copytree(R + "/harness/" + s, t + "/" + s)
    s = open(t + "/" + f, encoding="utf-8").read(); assert s.count(x) == 1, (n, f, s.count(x)); open(t + "/" + f, "w", encoding="utf-8").write(s.replace(x, y))
    t0 = time.time(); r = subprocess.run([sys.executable, t + "/" + k], capture_output=True, text=True); shutil.rmtree(d)
    fl = [l.strip()[5:60] for l in r.stdout.splitlines() if l.strip().startswith("FAIL")]
    return "%s %s in %s (%ds): %s" % ("KILLED  " if fl else "SURVIVES", n, f, time.time() - t0, fl[:3])
with cf.ThreadPoolExecutor(4) as x:
    for l in x.map(one, [(m, k) for m in M for k in K]): print(l)
