#!/usr/bin/env python3
"""mutants.py HARNESS [JOBS]: each plant takes one guard out of s2_owed.py; harness/selftest_s2_owed.py must turn red at the arm it is aimed at. The unplanted copy must be green. exit 0 iff so."""
import os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
H = os.path.abspath(sys.argv[1])
M = [
    ("a file that differs passes", ".hexdigest() != v:", ".hexdigest() == 0:", "a file that differs from its row"),
    ("a file that is gone passes", 'if not os.path.isfile(f): bad.append("%s is not there" % k)', "if not os.path.isfile(f): pass", "a file of a row is gone"),
    ("a file with no row passes", "and k not in two and k not in NO_ROW", "and False", "a new file with no row: new.py"),
    ("only the top folder is looked through", 'for d in ("", "arms", "s2lean", "s2rust"):', 'for d in ("",):', "a new file with no row: s2rust/new.sb"),
    ("the last of two rows wins", 'if r[0] in two: bad', "if False: bad", "a file with two rows"),
    ("no table is a crash", 'if not os.path.isfile(table): return ["there is no HASHES.txt"]\n', "pass\n", "no table"),
    ("settings.json's row is looked for by its name", '"settings.bench.json" if k == "settings.json" else k', "k", "s2lean seat: all green"),
    ("every kind of file needs a row", "if n.endswith(KINDS) and os", "if n != \"HASHES.txt\" and os", "a file of another kind"),
    ("any client will do", "return [] if len(want) == 1 and got == want else", "return [] if got else", "s2lean: another client"),
    ("no pinned version is a match", "len(want) == 1 and got == want", "(not want or got == want)", "s2rust: no version is pinned"),
    ("no client is a crash", "except (OSError, subprocess.TimeoutExpired) as e: return", "except ZeroDivisionError as e: return", "s2lean: no client there"),
    ("a red step does not stop", 'print("STOPPED at %d of %d: %d not run" % (i, n, n - i)); return 1', 'print("STOPPED at %d of %d: %d not run" % (i, n, n - i))', "s2lean box: red at s2lean/screen.py"),
    ("a step's code is not read", "return rc == 0, [", "return True, [", "s2rust box: red at s2rust/gt_leak_check.py"),
    ("a step that is over its time is green", 'rc = "none, over %d s" % wall', "rc = 0", "a step that hangs"),
    ("a step that is over its time runs on", "        try: os.killpg(p.pid, signal.SIGKILL)", "        try: pass", "a step that hangs"),
    ("the words of a red step are lost", ".read().splitlines()[-6:]", ".read().splitlines()[:0]", "s2rust seat: red at s2rust/selftest_check_verus.py"),
    ("--plan runs the steps", '" ".join(what))); continue', '" ".join(what)))', "s2lean seat: the plan runs nothing"),
    ("the caller's variables go on", "if k not in NOT_OURS}", "if True}", "the caller's run variables"),
    ("the toolchain's variables are lost", 'PYTHONDONTWRITEBYTECODE="1", **env)', 'PYTHONDONTWRITEBYTECODE="1")', "the caller's run variables"),
    ("S2-Rust's steps do not find rustup", 'if a.regime == "s2rust": env["PATH"]', 'if False: env["PATH"]', "S2-Rust's steps find rustup"),
    ("a box with no client named", 'if a.place == "box" and not a.client: ap.error', "if False: ap.error", "usage: s2lean box"),
    ("S2-Rust with no views named", 'if a.regime == "s2rust" and not a.views: ap.error', "if False: ap.error", "usage: s2rust seat"),
    ("it does not say what it does not ask", 'for w in NOT_ASKED[a.regime]: print', "for w in []: print", "s2rust box: it says what"),
    ("the receipt goes to another place", '"state", "agent-fence.receipt"', '"agent-fence.receipt"', "s2lean/episode_s2.sh looks for"),
]


def run(m):
    with tempfile.TemporaryDirectory() as d:
        t = d + "/harness"; shutil.copytree(H, t, ignore=shutil.ignore_patterns("__pycache__", "views", "data")); p = t + "/s2_owed.py"; s = open(p, encoding="utf-8").read()
        if m:
            if s.count(m[1]) != 1: return "NOT PLANTED: %d places" % s.count(m[1])
            open(p, "w", encoding="utf-8").write(s.replace(m[1], m[2]))
        r = subprocess.run([sys.executable, "-B", t + "/selftest_s2_owed.py"], capture_output=True, text=True)
        if not m: return "green" if r.returncode == 0 else "RED: " + r.stdout[-500:] + r.stderr[-300:]
        hit = [l for l in r.stdout.splitlines() if l.strip().startswith(m[3])]
        return "caught" if any(" BAD: " in l for l in hit) else "NOT CAUGHT" if hit else "NO SUCH ARM: " + r.stderr[-300:]


base = run(None); print("unplanted: " + base)
with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as ex: res = list(ex.map(run, M))
for m, r in zip(M, res): print("  %-52s %s" % (m[0], r))
n = sum(r == "caught" for r in res); print("%d of %d caught" % (n, len(M))); sys.exit(0 if base == "green" and n == len(M) else 1)
