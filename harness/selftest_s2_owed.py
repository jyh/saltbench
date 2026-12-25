#!/usr/bin/env python3
"""selftest_s2_owed.py [HARNESS]: s2_owed.py on a stand-in harness. The steps are written here by hand (STEPS), so a step that is lost is seen; every script that a step calls is a stand-in that writes down its call and ends as the arm says.
No client, no Lean, no Verus. The last arms ask the real harness (this folder, or HARNESS) that every script a step names is there. exit 0 iff every arm is as expected."""
import concurrent.futures as cf, hashlib, os, re, shutil, signal, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); REAL = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else HERE
PY = '#!/usr/bin/env python3\nimport os, sys, time\nk = "%s " + " ".join(sys.argv[1:]); r = os.path.dirname(os.path.abspath(__file__)).split("/h/")[0].removesuffix("/h")\n' \
     'open(r + "/calls", "a").write(k + "\\n"); open(r + "/env", "a").write(" ".join(sorted(os.environ)) + " PATH=" + os.environ["PATH"] + "\\n")\nbad = open(r + "/bad").read().split("\\n")\n' \
     'if k in bad: print("the reason"); open(r + "/pid", "w").write(str(os.getpid())); sys.exit(int(bad[-1]) if bad[-1] != "hang" else time.sleep(60))\n'
SH = 'python3 - "$0" "$@" <<\'E\'\nimport os, sys\nr = sys.argv[1].split("/h/")[0]; k = "%s " + " ".join(sys.argv[2:])\nopen(r + "/calls", "a").write(k + "\\n"); open(r + "/env", "a").write(" ".join(sorted(os.environ)) + " PATH=" + os.environ["PATH"] + "\\n")\n' \
     'bad = open(r + "/bad").read().split("\\n")\nif k in bad: print("the reason"); sys.exit(int(bad[-1]))\nE\n'
SCRIPTS = []
WHERE = [("s2lean", "seat"), ("s2lean", "box"), ("s2rust", "seat"), ("s2rust", "box")]
TABLE, CLIENT, FENCE = "the table names every file as it stands", "the client is the pinned one", ["each launcher refuses a blind agent and a missing receipt", "the agent's fence, by the pinned client; writes the receipt"]
STEPS = {      # ⛔ by hand, never from the plan: a step that is gone would take its arms with it (gemini's read of #575: 12 of 15 steps could be lost and this file stayed green)
    ("s2lean", "seat"): [TABLE, "the screen's own test", "the agent is told what the screen refuses"],
    ("s2lean", "box"): [TABLE, "the folders are there", CLIENT, "the agent's settings, in its config folder", "the screen's own test", "the agent is told what the screen refuses", "the launcher refuses ground truth, on planted layouts", *FENCE,
                        "the controls' record is this checker's, stage A", "the controls' record is this checker's, stage B", "the controls' record is this checker's, stage C"],
    ("s2rust", "seat"): [TABLE, "the folders are there", "the agent is told what the checker refuses", "the settings as rendered", "the kit of finished bodies (the controls)"],
    ("s2rust", "box"): [TABLE, "the folders are there", CLIENT, "the toolchain is the pinned one", "the agent's settings, in its config folder", "the agent is told what the checker refuses", "the settings as rendered", "the checker's fence",
                        "the agent's one command", *FENCE, "no finished body lies in the run's folder", "nor in the views", "the controls' record is this checker's", "the run-shaped dry"]}

RUST = ["s2rust/selftest_prompt_coverage.py", "s2rust/selftest_settings_verus.py"]; LEAN = ["s2lean/screen.py --selftest", "s2lean/selftest_prompt_coverage.py"]
AGENT = ["selftest_launch_fence.py R/h", "selftest_agent_fence.py R/client --receipt R/run/state/agent-fence.receipt"]
COMMANDS = {      # by hand too, R for the stand-in's folder: a step can keep its name and run something else (gemini's second read: three of eight such changes stayed green)
    ("s2lean", "seat"): LEAN, ("s2rust", "seat"): RUST + ["s2rust/selftest_check_verus.py R/views /v/verus /l --record=R/views/s2rust-controls.json"],
    ("s2lean", "box"): LEAN + ["s2lean/selftest_gt_refusal.sh R/h", *AGENT] + ["s2lean/controls_gate.py R/run/state/s2-controls.json R/h/s2lean --stage " + x for x in "ABC"],
    ("s2rust", "box"): ["s2rust/smoke_toolchain_verus.sh", "s2rust/render_settings_verus.py --check R/cfg/settings.json --bench R/run --cfg R/cfg", *RUST, "s2rust/selftest_fence_verus.py --verus /v/verus", "s2rust/selftest_rt_verus.sh /v/verus", *AGENT,
                        "s2rust/gt_leak_check.py R/run", "s2rust/gt_leak_check.py R/views", "s2rust/controls_gate_verus.py R/run/state/s2rust-controls.json R/h/s2rust", "s2rust/selftest_dry_s2rust.sh"]}


def owed(r, regime, place, *more, client=None, env=None):
    a = [sys.executable, "-B", r + "/h/s2_owed.py", regime, place, "--bench", r + "/run", "--verus-root", "/v", "--lynette", "/l", "--logs", r + "/logs", "--cfg", r + "/cfg"]
    a += ["--client", client or r + "/client"] if place == "box" else []; a += ["--views", r + "/views"] if regime == "s2rust" else []
    p = subprocess.run(a + list(more), capture_output=True, text=True, env=dict(os.environ, **(env or {}))); return p.returncode, p.stdout + p.stderr


def planned(r, regime, place):                    # the calls that its own plan names, as a stand-in writes them down
    out = []
    for l in owed(r, regime, place, "--plan")[1].splitlines():
        m = re.match(r"PLAN \d+/\d+ .*?: \S+ " + re.escape(r) + r"/h/(\S+) ?(.*)$", l)
        if m: out.append(m.group(1) + " " + m.group(2))
    return out


def harness(top):
    r = os.path.realpath(tempfile.mkdtemp(dir=top)); [os.makedirs(r + d) for d in ("/run", "/cfg", "/views")]; open(r + "/cfg/settings.json", "w").write("{s2}\n"); os.makedirs(r + "/h/s2lean"); os.makedirs(r + "/h/s2rust"); os.makedirs(r + "/h/arms"); shutil.copy(REAL + "/s2_owed.py", r + "/h/")
    open(r + "/client", "w").write("#!/bin/bash\necho '2.1.278 (a client)'\n"); os.chmod(r + "/client", 0o755); open(r + "/bad", "w").write("\n0"); open(r + "/calls", "w").close(); open(r + "/env", "w").close()
    if not SCRIPTS: SCRIPTS.extend(sorted({c.split(" ")[0] for w in WHERE for c in planned(r, *w)}))
    for f in SCRIPTS: open(r + "/h/" + f, "w").write((PY if f.endswith(".py") else SH) % f)
    open(r + "/h/arms/a1.md", "w").write("an arm\n"); open(r + "/h/settings.bench.json", "w").write("{}\n"); open(r + "/h/settings.s2.json", "w").write("{s2}\n"); open(r + "/h/hashes.sh", "w").write("x\n"); table(r); return r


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
        names = re.findall(r"(?m)^PLAN \d+/\d+ (.*?): ", owed(r, *w, "--plan")[1]); arm("%s %s: its steps are the ones written here, in this order" % w, names == STEPS[w], names)
        arm("%s %s: each step's command is the one written here" % w, [c.strip().replace(r, "R") for c in want] == COMMANDS[w], want)
        arm("%s %s: the plan runs nothing, and names %d scripts" % (*w, len(want)), c0 == [] and len(want) >= 2, (c0, want))
        arm("%s %s: all green, every step once and in the plan's order" % w, rc == 0 and calls(r) == want and "RED" not in o and re.search(r"ALL \d+ GREEN", o), (rc, o, calls(r)))
        arm("%s %s: it says what it does not ask" % w, o.count("NOT ASKED HERE: ") == {"s2lean": 5, "s2rust": 2}[w[0]], o)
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
    def value(f): return lambda r: table(r, lambda rows: [[k, f(v)] if k == "arms/a1.md" else [k, v, *x] for k, v, *x in rows])
    for name, f in (("is no digest", lambda v: "owed"), ("is a digest in capitals", str.upper), ("is cut short", lambda v: v[:63])): broken("a row whose value %s" % name, value(f), "arms/a1.md: its value is no digest")
    broken("a row that begins with a space", lambda r: table(r, lambda rows: [["", *x] if x[0] == "arms/a1.md" else x for x in rows]), "arms/a1.md has no row")
    broken("no table", lambda r: os.remove(r + "/h/HASHES.txt"), "no HASHES.txt")
    broken("settings.json's row is settings.bench.json", put("settings.bench.json", "{ }\n"), "settings.json differs")
    for f in ("s2lean/nohup.out", "s2rust/nohup.out", "s2lean/HASHES.old"): broken("a stray file that a launcher refuses, of any kind: %s" % f, put(f, "x\n"), "%s has no row" % f)
    r = harness(top); [open(r + "/h/" + f, "w").write("x") for f in ("nohup.out", "arms/nohup.out", "s2lean/a.pyc", "s2rust/HASHES.old", "s2lean/.hidden")]; rc, o = owed(r, "s2lean", "seat")
    arm("a file that no launcher looks at needs no row", rc == 0, (rc, o))
    for k, place in (("s2lean/episode_s2.sh", '"$S2"/*'), ("s2rust/episode_s2rust.sh", '"$S2R"/*')):
        t = open(os.path.join(REAL, k), encoding="utf-8").read(); skip = "*.pyc)" if "lean" in k else "*.pyc|HASHES*)"
        arm("%s passes over the kinds that this script does, and its config folder is by default the same" % k, "for f in %s; do" % place in t and skip in t and 'CFG="${CFG:-$HOME/.claude-bench}"' in t, "")
    broken("s2lean box: other settings in the agent's config folder", lambda r: open(r + "/cfg/settings.json", "w").write("{old}\n"), "is not the pinned settings.s2.json", ("s2lean", "box"))
    broken("s2lean box: no settings there", lambda r: os.remove(r + "/cfg/settings.json"), "settings.json is not there", ("s2lean", "box"))
    broken("s2lean box: settings.s2.json has no row", lambda r: table(r, lambda rows: [x for x in rows if x[0] != "settings.s2.json"]), "settings.s2.json has no row", ("s2lean", "box"))
    broken("s2lean box: the run's folder is not there", lambda r: os.rmdir(r + "/run"), "/run is not a folder", ("s2lean", "box"))
    broken("s2rust box: the run's folder is not there", lambda r: os.rmdir(r + "/run"), "/run is not a folder", ("s2rust", "box"))
    for w in (("s2rust", "seat"), ("s2rust", "box")): broken("%s %s: the views are not there" % w, lambda r: os.rmdir(r + "/views"), "/views is not a folder", w)
    for w in (("s2lean", "box"), ("s2rust", "box")):
        broken("%s: another client than the pinned" % w[0], lambda r: open(r + "/client", "w").write("#!/bin/bash\necho '2.1.280 (a client)'\n"), "pinned ['2.1.278']", w)
        broken("%s: no client there" % w[0], lambda r: os.remove(r + "/client"), "No such file", w)
        broken("%s: no version is pinned" % w[0], lambda r: table(r, lambda rows: [x for x in rows if x[0] != "claude-version"]), "pinned []", w)
    with cf.ThreadPoolExecutor(4) as ex: [f.result() for f in [ex.submit(*j) for j in jobs]]
    r = harness(top); c = planned(r, "s2lean", "seat")[0]; open(r + "/bad", "w").write(c + "\nhang"); t = time.time(); rc, o = owed(r, "s2lean", "seat", "--wall", "2")
    arm("a step that hangs is ended, and red", rc == 1 and "over 2 s" in o and time.time() - t < 30, (rc, o, time.time() - t))
    def unshut(): signal.signal(signal.SIGINT, signal.SIG_DFL); signal.signal(signal.SIGHUP, signal.SIG_DFL)      # this test may run under nohup or behind `&`, and a child inherits what those shut out
    for sig in (signal.SIGINT, signal.SIGTERM, signal.SIGHUP):
        r = harness(top); c = planned(r, "s2lean", "seat")[0]; open(r + "/bad", "w").write(c + "\nhang")
        p = subprocess.Popen([sys.executable, "-B", r + "/h/s2_owed.py", "s2lean", "seat", "--logs", r + "/logs"], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, preexec_fn=unshut); t = time.time()
        while not (os.path.isfile(r + "/pid") and open(r + "/pid").read()) and time.time() - t < 20: time.sleep(0.05)
        pid = int(open(r + "/pid").read()) if os.path.isfile(r + "/pid") else None; p.send_signal(sig); alive = "its step never ran"
        try: o = p.communicate(timeout=20)[0]
        except subprocess.TimeoutExpired: p.kill(); o = "it did not end in 20 s"
        time.sleep(0.2)
        try: os.kill(pid, 0); alive = True; os.kill(pid, signal.SIGKILL)
        except ProcessLookupError: alive = False
        except TypeError: pass
        arm("stopped by %s: not green, and its step does not run on" % sig.name, p.returncode not in (0, None) and alive is False and "did not end" not in o and "GREEN 2/" not in o, (p.returncode, alive, o))
    r = harness(top); c = planned(r, "s2lean", "seat")[0]; open(r + "/h/" + c.split(" ")[0], "a").write("open(r + '/pid', 'w').write(str(os.getpid())); time.sleep(2)\n"); table(r)
    p = subprocess.Popen(["nohup", sys.executable, "-B", r + "/h/s2_owed.py", "s2lean", "seat", "--logs", r + "/logs"], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True); t = time.time()
    while not (os.path.isfile(r + "/pid") and open(r + "/pid").read()) and time.time() - t < 20: time.sleep(0.05)
    p.send_signal(signal.SIGHUP); o = p.communicate(timeout=30)[0]; arm("under nohup a lost terminal stops nothing", os.path.isfile(r + "/pid") and p.returncode == 0 and "GREEN" in o and "ALL 3 GREEN" in o, (p.returncode, o))
    r = harness(top)
    for w in (("s2lean", "box"), ("s2rust", "box")):
        q = subprocess.run([sys.executable, "-B", r + "/h/s2_owed.py", *w, "--plan", "--client", "/c", "--views", "/views"], capture_output=True, text=True).stdout
        arm("%s: no --bench: the folder that holds this harness, never ~/bench; the first line names it and the config folder" % w[0],
            "run folder %s," % r in q.splitlines()[0] and "config folder " + os.path.expanduser("~/.claude-bench") in q.splitlines()[0] and " %s/state/agent-fence.receipt" % r in q and os.path.expanduser("~/bench/") not in q, q)
    q = owed(r, "s2rust", "box", "--plan")[1]; arm("s2rust box: the settings are asked of the renderer, for this run's folder and this config folder", "s2rust/render_settings_verus.py --check %s/cfg/settings.json --bench %s/run --cfg %s/cfg" % (r, r, r) in q, q)
    r = harness(top); rc, o = owed(r, "s2rust", "seat", "--record", r + "/run/elsewhere.json"); arm("s2rust seat: the record goes where it is told, and the last words name it", rc == 0 and calls(r)[-1].endswith(" --record=%s/run/elsewhere.json" % r) and "TO SHIP: %s/run/elsewhere.json, as state/s2rust-controls.json" % r in o, (rc, o, calls(r)))
    r = harness(top); rc, o = owed(r, "s2rust", "box", env={"BENCH": "/somewhere", "CLAUDE_BIN_STUB": "1"}); e = open(r + "/env").read()
    arm("the caller's run variables reach no step; the toolchain's do", rc == 0 and not re.search(r"\b(BENCH|CLAUDE_BIN_STUB)\b", e) and e.count("VERUS_ROOT") == len(calls(r)), (rc, o, e))
    arm("S2-Rust's steps find rustup where the launcher does", len(re.findall(r" PATH=[^:]*/\.cargo/bin:", e)) == len(calls(r)) > 0, e)
    for a in (["s2lean"], ["s2rust", "seat"], ["s2lean", "box"], ["s2go", "seat"], ["s2lean", "seat", "--record", "x"], ["s2rust", "box", "--client", "c", "--views", "v", "--record", "x"]):
        p = subprocess.run([sys.executable, "-B", r + "/h/s2_owed.py", *a], capture_output=True, text=True); arm("usage: %s: 2" % " ".join(a), p.returncode == 2, p.stdout + p.stderr)
    r = harness(top)
    for w in WHERE:
        gone = [c.split(" ")[0] for c in planned(r, *w) if not os.path.isfile(os.path.join(REAL, c.split(" ")[0]))]; arm("%s %s: every script of the plan is in the real harness" % w, not gone, gone)
    for f, c, w in (("s2lean/episode_s2.sh", "state/agent-fence.receipt", ("s2lean", "box")), ("s2rust/episode_s2rust.sh", "state/agent-fence.receipt", ("s2rust", "box")), ("s2rust/episode_s2rust.sh", "state/s2rust-controls.json", ("s2rust", "box")), ("s2lean/run_s2_stage0.sh", "state/s2-controls.json", ("s2lean", "box"))):
        arm("%s looks for %s, and that is the one the step names" % (f, c), "$BENCH/" + c in open(os.path.join(REAL, f), encoding="utf-8").read() and any(r + "/run/" + c in x for x in planned(r, *w)), planned(r, *w))
    return out


with tempfile.TemporaryDirectory() as top: res = sorted(arms(top))
for n, ok, got in res: print("  %-100s %s" % (n, "OK" if ok else "BAD: " + " / ".join(str(got).split("\\n"))[:700]))
bad = sum(not ok for _, ok, _ in res); print("%d arms, %d failed" % (len(res), bad)); sys.exit(1 if bad else 0)
