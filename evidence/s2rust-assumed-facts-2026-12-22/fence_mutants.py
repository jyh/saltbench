"""fence_mutants.py REPO: defects planted in deny_terms, in each of the two checkers, each run through the fence kit of its own checker"""
import subprocess, sys, os, shutil, tempfile, concurrent.futures as cf
R = sys.argv[1]
M = [("F1 a tree is not resolved", 'sorted({os.path.realpath(os.path.expanduser(p)), os.path.join(*parts(p))})', '[os.path.join(*parts(p))]'),
     ("F2 a prefix's folder is not resolved", '(os.path.realpath(d), name)', '(d, name)'),
     ("F3 what a denied name links to is not denied", 'and os.path.islink(os.path.join(d, f))', 'and False'),
     ("F4 no prefix is denied", 'for d, name in map(parts, prefixes):', 'for d, name in ():'),
     ("F5 capitals are another name", 'f.lower().startswith(name.lower())', 'f.startswith(name)')]
# two clauses that only the Verus kit drives: the Lean fence's kit has no arm for them, and the two functions are asked to be equal
V = [("F6 the link itself is not denied", 'sorted({os.path.realpath(os.path.expanduser(p)), os.path.join(*parts(p))})', '[os.path.realpath(os.path.expanduser(p))]'),
     ("F7 a slash at the end stays", '.rstrip("/")', ''),
     ("F8 the agent's list has the written name alone", 'dict.fromkeys((os.path.expanduser(p), os.path.realpath(os.path.expanduser(p))))', '(os.path.expanduser(p),)')]
# in s2rust the list that deny_terms gets is resolved already (deny_read_paths), so F1 alone changes nothing there: both places are broken together
V.append(("F9 no place resolves a tree", (M[0][1], V[2][1]), (M[0][2], V[2][2])))
K = [("s2lean/check.py", "s2lean/selftest_vac_probe_fence.py"), ("s2rust/check_verus.py", "s2rust/selftest_fence_verus.py")]
def one(a):
    (n, x, y), (f, k) = a; d = tempfile.mkdtemp(); t = d + "/harness"; os.makedirs(t)
    for s in ("s2lean", "s2rust"): shutil.copytree(R + "/harness/" + s, t + "/" + s)
    s = open(t + "/" + f, encoding="utf-8").read()
    for x, y in ((x, y),) if isinstance(x, str) else zip(x, y): assert s.count(x) == 1, (n, f, s.count(x)); s = s.replace(x, y)
    open(t + "/" + f, "w", encoding="utf-8").write(s)
    r = subprocess.run([sys.executable, t + "/" + k], capture_output=True, text=True); shutil.rmtree(d)
    fl = [l.strip()[5:60] for l in r.stdout.splitlines() if l.strip().startswith("FAIL") and "one deny_terms" not in l]      # that arm sees every edit of one copy alone
    return "%s %s in %s: %s" % ("KILLED  " if fl else "SURVIVES", n, f, fl[:3])
with cf.ThreadPoolExecutor(4) as x:
    for l in x.map(one, [(M[0], K[0])] + [(m, k) for m in M[1:] for k in K] + [(m, K[1]) for m in V]): print(l)
