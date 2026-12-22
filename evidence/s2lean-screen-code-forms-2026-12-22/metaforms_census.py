#!/usr/bin/env python3
"""Do any bodies the S2-Lean checker scored use a metaprogramming form the screen does not list?

The screen (harness/s2lean/screen.py, TOKENS) refuses the command-introducing and meta keywords it lists. Two forms that
run code while the checker elaborates are not on the list: `by_elab` (a term) and `run_meta` (a command). This counts them,
and the names of the interface such code would use, in every body file and every compiled file.

READ-ONLY over the bases named as arguments. It writes only under a temporary directory of its own.

ROOTS ARE DISCOVERED, NOT TYPED. A root is any directory under a base that holds an `ep-*` directory. An earlier form of
this census took a typed list of four roots and missed a fifth, nested inside the first (README.md, "The first run").
Every root found is printed, a root without a body file included. Directories named in PRUNE are not entered, and each
base's count of them is printed, so what was not looked at is stated.

THREE METHODS over each body file: M1 the raw bytes; M2 `/usr/bin/grep -F -c`, one needle at a time; M3 the JSON-decoded
strings, which see a needle the bytes hide behind a \\u escape. M1 and M2 over each compiled `canonical.lean`.
CONTROLS run first through the same code, and a control that does not read as predicted stops the census (rc 2).

usage: census.py BASE [BASE ...]      rc 0: no hit · rc 1: a hit · rc 2: refused, nothing concluded
       census.py --selftest           rc 0 iff every arm passes
"""
import json, os, shutil, subprocess, sys, tempfile

ASKED = ["by_elab", "run_meta", "Lean.Elab", "addDecl", "Environment"]
BEYOND = ["Lean.Meta", "MetaM", "TermElabM", "CoreM", "open Lean", "evalExpr"]
NEEDLES = ASKED + BEYOND
PRUNE = {".lake", ".git", "node_modules"}
GREP = "/usr/bin/grep"
HOME = os.path.expanduser("~")


def short(p):
    return "~" + p[len(HOME):] if p == HOME or p.startswith(HOME + os.sep) else p


def strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, dict):
        for v in o.values():
            yield from strings(v)
    elif isinstance(o, list):
        for v in o:
            yield from strings(v)


def m1(p, t):
    with open(p, "rb") as f:
        return f.read().count(t.encode())


def m2(p, t):
    r = subprocess.run([GREP, "-F", "-c", "--", t, p], capture_output=True, text=True)
    if r.returncode not in (0, 1) or not r.stdout.strip().isdigit():
        raise SystemExit(f"REFUSED: grep could not read {short(p)} for {t!r} (rc {r.returncode})")
    return int(r.stdout)


def m3(p, t):
    with open(p, "rb") as f:
        o = json.loads(f.read())
    return sum(s.count(t) for s in strings(o))


def discover(base):
    """Every directory under base that holds an ep-* directory, and how many directories were pruned."""
    roots, pruned = [], 0
    for d, subs, _ in os.walk(base, followlinks=False):
        eps = [s for s in subs if s.startswith("ep-")]
        if eps:
            roots.append(d)
        pruned += sum(1 for s in subs if s in PRUNE)
        subs[:] = sorted(s for s in subs if s not in PRUNE and not s.startswith("ep-"))
    return roots, pruned


def files_of(root, nested):
    """(episode dirs, body files in them, other *bodies.json, canonical.lean files) of one root, nested roots left out."""
    eps, bodies, other, canon = [], [], [], []
    for d, subs, fs in os.walk(root, followlinks=False):
        if d != root and d in nested:
            subs[:] = []
            continue
        subs[:] = sorted(s for s in subs if s not in PRUNE)
        if d == root:
            eps = [os.path.join(d, s) for s in subs if s.startswith("ep-")]
        for fn in sorted(fs):
            p = os.path.join(d, fn)
            if fn == "bodies.json" and os.path.dirname(p) in eps:
                bodies.append(p)
            elif fn.endswith("bodies.json"):
                other.append(p)
            elif fn == "canonical.lean":
                canon.append(p)
    return eps, bodies, other, canon


def census(root, nested=()):
    eps, bodies, other, canon = files_of(root, nested)
    checked = sum(1 for b in bodies if os.path.exists(os.path.join(os.path.dirname(b), "check.json")))
    present = sum(1 for b in bodies if m1(b, '"_present"'))
    theorem = sum(1 for c in canon if m1(c, "theorem"))
    print(f"ROOT {short(root)}: ep-dirs {len(eps)} · bodies.json {len(bodies)} (check.json beside {checked}) · "
          f"other *bodies.json {len(other)} · canonical.lean {len(canon)} · "
          f"control: '_present' in {present} bodies.json, 'theorem' in {theorem} canonical.lean")
    hits = 0
    if not (bodies or other or canon):
        print("  no body file and no compiled file: nothing to search")
        return hits, 0, 0
    for t in NEEDLES:
        a = [m1(p, t) for p in bodies + other]
        b = [m2(p, t) for p in bodies + other]
        c = [m3(p, t) for p in bodies + other]
        ca = [m1(p, t) for p in canon]
        cb = [m2(p, t) for p in canon]
        print(f"  {t:12s} bodies: M1 {sum(a)} · M2 {sum(b)} · M3 {sum(c)}   compiled: M1 {sum(ca)} · M2 {sum(cb)}")
        for p, x, y, z in zip(bodies + other, a, b, c):
            if x or y or z:
                hits += 1
                print(f"    HIT {t} {short(p)} M1 {x} M2 {y} M3 {z}")
        for p, x, y in zip(canon, ca, cb):
            if x or y:
                hits += 1
                print(f"    HIT {t} {short(p)} M1 {x} M2 {y}")
    return hits, len(bodies), checked


def controls():
    """One planted body per needle, one escaped plant, one clean one; every reading must be as predicted."""
    tmp = tempfile.mkdtemp(prefix="metaforms-")
    bad = 0
    try:
        def put(name, text, escape=False):
            p = os.path.join(tmp, name)
            s = json.dumps({"proof": "by simp\n" + text, "_present": {"proof": True}})
            with open(p, "w") as f:
                f.write(s.replace("by_elab", "by\\u005felab") if escape else s)
            return p
        clean = put("clean.json", "")
        for t in NEEDLES:
            p = put("plant.json", t)
            got, want = (m1(p, t), m2(p, t), m3(p, t)), (1, 1, 1)
            zero = (m1(clean, t), m2(clean, t), m3(clean, t))
            ok = got == want and zero == (0, 0, 0)
            bad += not ok
            print(f"  CONTROL {t:12s} planted {got} clean {zero} {'as predicted' if ok else 'NOT AS PREDICTED'}")
        p = put("esc.json", "by_elab", escape=True)
        got = (m1(p, "by_elab"), m2(p, "by_elab"), m3(p, "by_elab"))
        ok = got == (0, 0, 1)
        bad += not ok
        print(f"  CONTROL by_elab, escaped {got} {'as predicted' if ok else 'NOT AS PREDICTED'} (only M3 sees it)")
    finally:
        shutil.rmtree(tmp)
    return bad


def run(bases):
    print("CONTROLS (M1, M2, M3):")
    if controls():
        print("REFUSED: a control did not read as predicted")
        return 2
    roots = []
    for b in bases:
        if not os.path.isdir(b):
            print(f"REFUSED: {short(b)} is not a directory")
            return 2
        found, pruned = discover(os.path.realpath(b))
        print(f"BASE {short(os.path.realpath(b))}: roots {len(found)} · directories not entered ({', '.join(sorted(PRUNE))}) {pruned}")
        roots += [r for r in found if r not in roots]
    if not roots:
        print("REFUSED: no directory holding an ep-* directory was found, so nothing was searched")
        return 2
    hits = bodies = checked = 0
    for r in roots:
        h, b, c = census(r, {x for x in roots if x != r})
        hits += h; bodies += b; checked += c
    if not bodies:
        print("REFUSED: no bodies.json was found in any root, so nothing was searched")
        return 2
    print(f"TOTAL: roots {len(roots)} · bodies.json {bodies} · with check.json beside {checked} · needles {len(NEEDLES)} · HITS {hits}")
    return 1 if hits else 0


def selftest():
    import contextlib, io
    tmp = tempfile.mkdtemp(prefix="metaforms-self-")
    fails = 0

    def ep(root, name, text):
        d = os.path.join(root, name)
        os.makedirs(d)
        with open(os.path.join(d, "bodies.json"), "w") as f:
            json.dump({"proof": text, "_present": {"proof": True}}, f)
        with open(os.path.join(d, "canonical.lean"), "w") as f:
            f.write("theorem t : True := by\n  " + text + "\n")
        with open(os.path.join(d, "check.json"), "w") as f:
            f.write("{}")

    def arm(name, bases, rc, *needles):
        nonlocal fails
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            got = run(bases)
        miss = [n for n in needles if n not in out.getvalue()]
        ok = got == rc and not miss
        fails += not ok
        print(f"{'OK  ' if ok else 'FAIL'} {name}: rc {got} (want {rc})" + (f" missing {miss}" if miss else ""))

    try:
        a = os.path.join(tmp, "a"); ep(os.path.join(a, "state"), "ep-1", "trivial")
        arm("a clean root", [a], 0, "bodies.json 1 · with check.json beside 1", "HITS 0")
        ep(os.path.join(a, "later", "state"), "ep-2", "exact by_elab return .const ``True.intro []")
        arm("a hit in a root NESTED under the base is found", [a], 1, "roots 2", "HIT by_elab")
        b = os.path.join(tmp, "b"); ep(os.path.join(b, ".lake", "state"), "ep-3", "run_meta pure ()")
        arm("a root only inside a pruned directory is refused, not read as clean", [b], 2, "not entered", "REFUSED: no directory")
        c = os.path.join(tmp, "c"); os.makedirs(os.path.join(c, "state", "ep-4"))
        arm("an episode root with no body file is refused", [c], 2, "nothing to search", "REFUSED: no bodies.json")
        arm("a base that does not exist is refused", [os.path.join(tmp, "none")], 2, "is not a directory")
    finally:
        shutil.rmtree(tmp)
    print(f"SELFTEST {'OK' if not fails else 'FAILED'}: 5 arms, {fails} failed")
    return 1 if fails else 0


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    sys.exit(run(sys.argv[1:]))
