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
    ("a row whose value is no digest passes", 'bad.append("%s: its value is no digest" % k); continue', "continue", "a row whose value is no digest"),
    ("a digest in capitals passes", 'if not re.fullmatch(r"[0-9a-f]{64}", v)', 'v = v.lower()\n        if not re.fullmatch(r"[0-9a-f]{64}", v)', "a row whose value is a digest in capitals"),
    ("a digest cut short is said to differ, not to be none", '[0-9a-f]{64}', '[0-9a-f]+', "a row whose value is cut short"),
    ("a row may begin with a space", 'l[0] not in "# \\t"', 'l[0] != "#"', "a row that begins with a space"),
    ("no table is a crash", 'if not os.path.isfile(table): return ["there is no HASHES.txt"]\n', "pass\n", "no table"),
    ("settings.json's row is looked for by its name", '"settings.bench.json" if k == "settings.json" else k', "k", "s2lean seat: all green"),
    ("every kind of file needs a row", "else n.endswith(KINDS) ", "else n != \"HASHES.txt\" ", "a file that no launcher looks at"),
    ("a stray file of another kind passes in s2lean/ and s2rust/", 'if d in ("s2lean", "s2rust") else', "if False else", "a stray file that a launcher refuses, of any kind: s2lean/nohup.out"),
    ("s2lean/HASHES.old passes as s2rust's does", 'not (d == "s2rust" and n.startswith("HASHES"))', 'not n.startswith("HASHES")', "a stray file that a launcher refuses, of any kind: s2lean/HASHES.old"),
    ("other settings pass", "hexdigest() in want else", "hexdigest() else", "s2lean box: other settings"),
    ("no settings is a crash", 'if not os.path.isfile(f): return ["%s is not there" % f]\n    return [] if', "return [] if", "s2lean box: no settings there"),
    ("the renderer is not told the config folder", '"--cfg", a.cfg))]', '))]', "s2rust box: the settings are asked of the renderer"),
    ("the views need not be there", '([a.views] if a.regime == "s2rust" else [])', "[]", "s2rust seat: the views are not there"),
    ("the run's folder need not be there", '([a.bench] if a.place == "box" else [])', "[]", "s2lean box: the run's folder is not there"),
    ("the run folder is ~/bench by default", "default=os.path.dirname(H)", 'default=HOME + "/bench"', "s2lean: no --bench"),
    ("the first line does not name the folders", "run folder %s, config folder %s\" % (a.regime, a.place, n, H, a.bench, a.cfg)", "\" % (a.regime, a.place, n, H)", "s2rust: no --bench"),
    ("another config folder by default", 'default=HOME + "/.claude-bench"', 'default=HOME + "/.claude"', "s2lean: no --bench"),
    ("Ctrl-C leaves the step running", "        finally:      #", "        except ZeroDivisionError: pass\n        else:      #", "stopped by SIGINT"),
    ("TERM leaves the step running", "for s in (signal.SIGTERM, signal.SIGHUP):", "for s in (signal.SIGHUP,):", "stopped by SIGTERM"),
    ("a lost terminal leaves the step running", "for s in (signal.SIGTERM, signal.SIGHUP):", "for s in (signal.SIGTERM,):", "stopped by SIGHUP"),
    ("nohup is undone", "if signal.getsignal(s) != signal.SIG_IGN: signal.signal", "signal.signal", "under nohup a lost terminal stops nothing"),
    ("any client will do", "return [] if len(want) == 1 and got == want else", "return [] if got else", "s2lean: another client"),
    ("no pinned version is a match", "len(want) == 1 and got == want", "(not want or got == want)", "s2rust: no version is pinned"),
    ("no client is a crash", "except (OSError, subprocess.TimeoutExpired) as e: return", "except ZeroDivisionError as e: return", "s2lean: no client there"),
    ("a red step does not stop", 'print("STOPPED at %d of %d: %d not run" % (i, n, n - i)); return 1', 'print("STOPPED at %d of %d: %d not run" % (i, n, n - i))', "s2lean box: red at s2lean/screen.py"),
    ("a step's code is not read", "return rc == 0, [", "return True, [", "s2rust box: red at s2rust/gt_leak_check.py"),
    ("a step that is over its time is green", 'rc = "none, over %d s" % wall', "rc = 0", "a step that hangs"),
    ("a step that is over its time runs on", "            try: os.killpg(p.pid, signal.SIGKILL)", "            try: pass", "a step that hangs"),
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
COMMANDS = [("s2lean seat", 'py("s2lean/screen.py", "--selftest")', 'py("s2lean/screen.py")'), ("s2rust seat", 'py("s2rust/selftest_check_verus.py", a.views, verus, a.lynette)', 'py("s2rust/selftest_check_verus.py", a.views)'),
            ("s2rust box", 'py("s2rust/selftest_fence_verus.py", "--verus", verus)', 'py("s2rust/selftest_fence_verus.py")'), ("s2rust box", 'sh("s2rust/selftest_rt_verus.sh", verus)', 'sh("s2rust/selftest_rt_verus.sh")'),
            ("s2lean box", 'sh("s2lean/selftest_gt_refusal.sh", H)', 'sh("s2lean/selftest_gt_refusal.sh")'), ("s2rust box", 'py("s2rust/gt_leak_check.py", a.views)', 'py("s2rust/gt_leak_check.py", a.bench)'),
            ("s2lean box", 'py("selftest_launch_fence.py", H)', 'py("selftest_launch_fence.py")'), ("s2lean box", '"--stage", s)', '"--stage", "A")')]
M += [("a step keeps its name and runs something else: " + b[:60], a, b, w + ": each step's command") for w, a, b in COMMANDS]
LOST = [("s2lean box", "the screen's own test"), ("s2lean box", "the agent is told what the screen refuses"), ("s2lean box", "the launcher refuses ground truth, on planted layouts"), ("s2lean box", "the agent's settings, in its config folder"),
        ("s2rust seat", "the kit of finished bodies (the controls)"), ("s2rust seat", "the folders are there"), ("s2rust box", "the toolchain is the pinned one"), ("s2rust box", "the agent's settings, in its config folder"),
        ("s2rust box", "the agent is told what the checker refuses"), ("s2rust box", "the settings as rendered"), ("s2rust box", "the checker's fence"), ("s2rust box", "the agent's one command"), ("s2rust box", "no finished body lies in the run's folder"),
        ("s2rust box", "nor in the views"), ("s2rust box", "the run-shaped dry"), ("s2lean seat", "the table names every file as it stands"), ("s2lean box", "the client is the pinned one"),
        ("s2lean box", "each launcher refuses a blind agent and a missing receipt"), ("s2rust box", "the agent's fence, by the pinned client; writes the receipt")] + [("s2lean box", "the controls' record is this checker's, stage " + x) for x in "ABC"]
M += [("a step is lost: " + n, "    todo, env = steps(a);", "    todo, env = steps(a); todo = [x for x in todo if x[0] != %r];" % n, w + ": its steps are the ones written here") for w, n in LOST]      # gemini's fifteen, and the rest


def run(m):
    with tempfile.TemporaryDirectory() as d:
        t = d + "/harness"; shutil.copytree(H, t, ignore=shutil.ignore_patterns("__pycache__", "views", "data", "systems-*", "u1-*", "u2-*", "o90-*", "audit")); p = t + "/s2_owed.py"; s = open(p, encoding="utf-8").read()
        if m:
            if s.count(m[1]) != 1: return "NOT PLANTED: %d places" % s.count(m[1])
            open(p, "w", encoding="utf-8").write(s.replace(m[1], m[2]))
        r = subprocess.run([sys.executable, "-B", t + "/selftest_s2_owed.py"], capture_output=True, text=True)
        if not m: return "green" if r.returncode == 0 else "RED: " + r.stdout[-500:] + r.stderr[-300:]
        hit = [l for l in r.stdout.splitlines() if l.strip().startswith(m[3])]
        return "caught" if any(" BAD: " in l for l in hit) else "NOT CAUGHT" if hit else "NO SUCH ARM: " + r.stderr[-300:]


base = run(None); print("unplanted: " + base, flush=True)
if base != "green": sys.exit("nothing planted: a red test catches everything")
with ThreadPoolExecutor(int(sys.argv[2]) if len(sys.argv) > 2 else 3) as ex: res = list(ex.map(run, M))
for m, r in zip(M, res): print("  %-90s %s" % (m[0], r))
n = sum(r == "caught" for r in res); print("%d of %d caught" % (n, len(M))); sys.exit(0 if base == "green" and n == len(M) else 1)
