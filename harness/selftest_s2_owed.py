#!/usr/bin/env python3
"""selftest_s2_owed.py [HARNESS]: s2_owed.py on a stand-in harness. Its steps are asked of its own --plan; every script that a step calls is a stand-in that writes down its call and ends as the arm says.
No client, no Lean, no Verus. The last arms ask the real harness (this folder, or HARNESS) that every script a step names is there. exit 0 iff every arm is as expected."""
import concurrent.futures as cf, hashlib, os, re, shutil, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); REAL = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
PY = '#!/usr/bin/env python3\nimport os, sys, time\nk = "%s " + " ".join(sys.argv[1:]); r = os.path.dirname(os.path.abspath(__file__)).split("/h/")[0].removesuffix("/h")\n' \
     'open(r + "/calls", "a").write(k + "\\n"); open(r + "/env", "a").write(" ".join(sorted(os.environ)) + " PATH=" + os.environ["PATH"] + "\\n")\nbad = open(r + "/bad").read().split("\\n")\n' \
     'if k in bad: print("the reason"); sys.exit(int(bad[-1]) if bad[-1] != "hang" else time.sleep(60))\n'
SH = 'python3 - "$0" "$@" <<\'E\'\nimport os, sys\nr = sys.argv[1].split("/h/")[0]; k = "%s " + " ".join(sys.argv[2:])\nopen(r + "/calls", "a").write(k + "\\n"); open(r + "/env", "a").write(" ".join(sorted(os.environ)) + " PATH=" + os.environ["PATH"] + "\\n")\n' \
     'bad = open(r + "/bad").read().split("\\n")\nif k in bad: print("the reason"); sys.exit(int(bad[-1]))\nE\n'
SCRIPTS = []
WHERE = [("s2lean", "seat"), ("s2lean", "box"), ("s2rust", "seat"), ("s2rust", "box")]


def owed(r, regime, place, *more, client=None, env=None):
    a = [sys.executable, "-B", r + "/h/s2_owed.py", regime, place, "--bench", r + "/run", "--verus-root", "/v", "--lynette", "/l", "--logs", r + "/logs"]
    a += ["--client", client or r + "/client"] if place == "box" else []; a += ["--views", "/views"] if regime == "s2rust" else []
    p = subprocess.run(a + list(more), capture_output=True, text=True, env=dict(os.environ, **(env or {}))); return p.returncode, p.stdout + p.stderr


def planned(r, regime, place):                    # the calls that its own plan names, as a stand-in writes them down
    out = []
    for l in owed(r, regime, place, "--plan")[1].splitlines():
        m = re.match(r"PLAN \d+/\d+ .*?: \S+ " + re.escape(r) + r"/h/(\S+) ?(.*)$", l)
        if m: out.append(m.group(1) + " " + m.group(2))
    return out


def harness(top):
    r = os.path.realpath(tempfile.mkdtemp(dir=top)); os.makedirs(r + "/h/s2lean"); os.makedirs(r + "/h/s2rust"); os.makedirs(r + "/h/arms"); shutil.copy(REAL + "/s2_owed.py", r + "/h/")
    open(r + "/client", "w").write("#!/bin/bash\necho '2.1.278 (a client)'\n"); os.chmod(r + "/client", 0o755); open(r + "/bad", "w").write("\n0"); open(r + "/calls", "w").close(); open(r + "/env", "w").close()
    if not SCRIPTS: SCRIPTS.extend(sorted({c.split(" ")[0] for w in WHERE for c in planned(r, *w)}))
    for f in SCRIPTS: open(r + "/h/" + f, "w").write((PY if f.endswith(".py") else SH) % f)
    open(r + "/h/arms/a1.md", "w").write("an arm\n"); open(r + "/h/settings.bench.json", "w").write("{}\n"); open(r + "/h/hashes.sh", "w").write("x\n"); table(r); return r


def table(r, edit=lambda rows: rows):
    rows = []
    for d, _, fs in os.walk(r + "/h"):
        for f in fs:
            if f not in ("HASHES.txt", "hashes.sh"): p = os.path.join(d, f); rows.append([os.path.relpath(p, r + "/h"), hashlib.sha256(open(p, "rb").read()).hexdigest()])
    rows += [["claude-version", "2.1.278"], ["frozen", "problem_1", "0" * 64], ["settings.json", hashlib.sha256(b"{}\n").hexdigest()]]
    open(r + "/h/HASHES.txt", "w").write("# made for the test\n" + "".join(" ".join(x) + "\n" for x in edit(rows)))


def calls(r): return open(r + "/calls").read().splitlines()


def arms(top):
    out, jobs = [], []
    def arm(name, ok, got): out.append((name, bool(ok), got))
    def whole(w):
        r = harness(top); want = planned(r, *w); c0 = calls(r); rc, o = owed(r, *w)
        arm("%s %s: the plan runs nothing, and names %d scripts" % (*w, len(want)), c0 == [] and len(want) >= 2, (c0, want))
        arm("%s %s: all green, every step once and in the plan's order" % w, rc == 0 and calls(r) == want and "RED" not in o and re.search(r"ALL \d+ GREEN", o), (rc, o, calls(r)))
        arm("%s %s: it says what it does not ask" % w, o.count("NOT ASKED HERE: ") == 2, o)
    def red(w, i):
        r = harness(top); want = planned(r, *w); c = want[i]; open(r + "/bad", "w").write(c + "\n3"); rc, o = owed(r, *w)
        arm("%s %s: red at %s %d: 1, its words are shown, nothing after it" % (*w, c.split(" ")[0], i + 1), rc == 1 and calls(r) == want[:i + 1] and "the reason" in o and "GREEN" not in o.split("RED")[1] and "STOPPED at" in o, (rc, o, calls(r)))
    r = harness(top)
    for w in WHERE: jobs.append((whole, w)); jobs.extend((red, w, i) for i in range(len(planned(r, *w))))
    def breaks(name, do, words, w):
        r = harness(top); do(r); rc, o = owed(r, *w); arm(name, rc == 1 and words in o and "Traceback" not in o and calls(r) == [], (rc, o, calls(r)))
    def broken(name, do, words, w=("s2lean", "seat")): jobs.append((breaks, name, do, words, w))
    def put(f, s): return lambda r: open(r + "/h/" + f, "w").write(s)
    broken("a file that differs from its row", put("arms/a1.md", "other\n"), "arms/a1.md differs")
    broken("a file of a row is gone", lambda r: os.remove(r + "/h/arms/a1.md"), "arms/a1.md is not there")
    for f in ("new.py", "s2lean/new.lean", "s2rust/new.sb", "arms/a9.md"): broken("a new file with no row: %s" % f, put(f, "x\n"), "%s has no row" % f)
    broken("a file with two rows", lambda r: table(r, lambda rows: rows + [rows[0]]), "two rows")
    broken("no table", lambda r: os.remove(r + "/h/HASHES.txt"), "no HASHES.txt")
    broken("settings.json's row is settings.bench.json", put("settings.bench.json", "{ }\n"), "settings.json differs")
    r = harness(top); open(r + "/h/s2lean/notes.txt", "w").write("x"); rc, o = owed(r, "s2lean", "seat"); arm("a file of another kind needs no row", rc == 0, (rc, o))
    for w in (("s2lean", "box"), ("s2rust", "box")):
        broken("%s: another client than the pinned" % w[0], lambda r: open(r + "/client", "w").write("#!/bin/bash\necho '2.1.280 (a client)'\n"), "pinned ['2.1.278']", w)
        broken("%s: no client there" % w[0], lambda r: os.remove(r + "/client"), "No such file", w)
        broken("%s: no version is pinned" % w[0], lambda r: table(r, lambda rows: [x for x in rows if x[0] != "claude-version"]), "pinned []", w)
    with cf.ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(*j) for j in jobs]]
    r = harness(top); c = planned(r, "s2lean", "seat")[0]; open(r + "/bad", "w").write(c + "\nhang"); t = time.time(); rc, o = owed(r, "s2lean", "seat", "--wall", "2")
    arm("a step that hangs is ended, and red", rc == 1 and "over 2 s" in o and time.time() - t < 30, (rc, o, time.time() - t))
    r = harness(top); rc, o = owed(r, "s2rust", "box", env={"BENCH": "/somewhere", "CLAUDE_BIN_STUB": "1"}); e = open(r + "/env").read()
    arm("the caller's run variables reach no step; the toolchain's do", rc == 0 and not re.search(r"\b(BENCH|CLAUDE_BIN_STUB)\b", e) and e.count("VERUS_ROOT") == len(calls(r)), (rc, o, e))
    arm("S2-Rust's steps find rustup where the launcher does", len(re.findall(r" PATH=[^:]*/\.cargo/bin:", e)) == len(calls(r)) > 0, e)
    for a in (["s2lean"], ["s2rust", "seat"], ["s2lean", "box"], ["s2go", "seat"]):
        p = subprocess.run([sys.executable, "-B", r + "/h/s2_owed.py", *a], capture_output=True, text=True); arm("usage: %s: 2" % " ".join(a), p.returncode == 2, p.stdout + p.stderr)
    r = harness(top)
    for w in WHERE:
        gone = [c.split(" ")[0] for c in planned(r, *w) if not os.path.isfile(os.path.join(REAL, c.split(" ")[0]))]; arm("%s %s: every script of the plan is in the real harness" % w, not gone, gone)
    for f, c, w in (("s2lean/episode_s2.sh", "state/agent-fence.receipt", ("s2lean", "box")), ("s2rust/episode_s2rust.sh", "state/agent-fence.receipt", ("s2rust", "box")), ("s2lean/run_s2_stage0.sh", "state/s2-controls.json", ("s2lean", "box"))):
        arm("%s looks for %s, and that is the one the step names" % (f, c), "$BENCH/" + c in open(os.path.join(REAL, f), encoding="utf-8").read() and any(r + "/run/" + c in x for x in planned(r, *w)), planned(r, *w))
    return out


with tempfile.TemporaryDirectory() as top: res = sorted(arms(top))
for n, ok, got in res: print("  %-100s %s" % (n, "OK" if ok else "BAD: " + " / ".join(str(got).split("\\n"))[:700]))
bad = sum(not ok for _, ok, _ in res); print("%d arms, %d failed" % (len(res), bad)); sys.exit(1 if bad else 0)
