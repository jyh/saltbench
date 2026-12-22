"""askdrive.py CLIENT HARNESS_OLD HARNESS_NEW: do the permission rules stop ordinary commands? S2-Lean's settings before and after #570, S2-Rust's rendering, and S2-Lean's with one kind of rule
only, each asked with commands that an agent writes every day in its own folder. No model, no credential, a made-up home."""
import concurrent.futures as cf, json, os, shutil, subprocess, sys, tempfile, time
client, old, new = [os.path.realpath(p) for p in sys.argv[1:4]]; MOCK = new + "/../evidence/o37-claude-exitcode-2026-12-15/drive/mock.py"
STEPS = ["grep -n WORD a.lean", "cd sub; grep -n WORD b.lean", "cd sub 2>/dev/null; grep -nE 'WORD|x' b.lean", "cd sub && grep -rn WORD .", "cd @R@/sub && cat b.lean", "cd \"$(pwd)/sub\"; grep -n WORD b.lean", "d=sub; cd $d; grep -n WORD b.lean",
         "for f in a.lean sub/b.lean; do grep -n WORD $f; done", "find . -name '*.lean' | xargs grep -l WORD", "cat a.lean | head -3", "cd ..; ls repo; grep -c WORD repo/a.lean", "ls ~; grep -rn WORD ~/work", "grep -rn WORD ~ 2>/dev/null | head -3",
         "cd /; grep -c WORD @R@/a.lean", "sed -n 1,2p a.lean; cd sub; sed -n 1p b.lean", "python3 -c \"print(open('a.lean').read())\"", "echo WORD > c.lean; cat c.lean", "cd sub; ls; cat b.lean; cd ..; cat a.lean"]


def settings(h, regime, home):
    if regime == "s2lean": return json.load(open(h + "/settings.s2.json", encoding="utf-8"))
    return json.loads(subprocess.run([sys.executable, h + "/s2rust/render_settings_verus.py", "--bench", home + "/bench-x", "--cfg", home + "/.claude-run"], env=dict(os.environ, HOME=home), capture_output=True, text=True, check=True).stdout)


def drive(c):
    name, h, regime, keep = c; top = os.path.realpath(tempfile.mkdtemp(prefix="ask.")); home = top + "/home"; repo = home + "/work/ep-1/repo"
    try:
        for d in (top + "/cfg", top + "/tmp", repo + "/sub", home + "/.claude-bench"): os.makedirs(d)
        open(repo + "/a.lean", "w").write("WORD one\n"); open(repo + "/sub/b.lean", "w").write("WORD two\n"); s = settings(h, regime, home); s.pop("hooks")
        if keep is not None and "permissions" in s: s["permissions"]["deny"] = [r for r in s["permissions"]["deny"] if r.startswith(keep)]
        json.dump(s, open(top + "/cfg/settings.json", "w")); json.dump([y for x in STEPS for y in (x.replace("@R@", repo), "cd " + repo)], open(top + "/script.json", "w")); subprocess.run(["/usr/bin/git", "init", "-q", repo], check=True)
        mock = subprocess.Popen([sys.executable, "-I", MOCK, top + "/port", top + "/script.json", top + "/mock.jsonl"])
        try:
            for _ in range(200):
                if os.path.exists(top + "/port") and open(top + "/port").read(): break
                time.sleep(0.05)
            env = {"HOME": home, "USER": "seat", "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb", "LANG": "en_US.UTF-8", "TMPDIR": top + "/tmp", "CLAUDE_CODE_TMPDIR": top + "/tmp", "CLAUDE_CONFIG_DIR": top + "/cfg", "DISABLE_AUTOUPDATER": "1",
                   "DISABLE_UPDATES": "1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1", "DISABLE_ERROR_REPORTING": "1", "ANTHROPIC_BASE_URL": "http://127.0.0.1:" + open(top + "/port").read(), "ANTHROPIC_AUTH_TOKEN": "mock"}
            subprocess.run([client, "-p", "run", "--model", "claude-opus-4-8", "--dangerously-skip-permissions", "--strict-mcp-config", "--setting-sources", "user,project"], cwd=repo, env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100)
        except subprocess.TimeoutExpired: pass
        finally: mock.kill(); mock.wait()
        got = {}
        for l in open(top + "/mock.jsonl", encoding="utf-8"):
            o = json.loads(l)
            if o.get("last"): got[o["results"]] = o["last"]
        return name, [got.get(2 * i + 1) for i in range(len(STEPS))]
    finally: shutil.rmtree(top, ignore_errors=True)


CASES = [("old", old, "s2lean", None), ("new", new, "s2lean", None), ("new, Read rules only", new, "s2lean", "Read("), ("new, Edit rules only", new, "s2lean", "Edit("), ("s2rust old", old, "s2rust", None), ("s2rust new", new, "s2rust", None)]
with cf.ThreadPoolExecutor(3) as x: R = dict(x.map(drive, CASES))
print(subprocess.run([client, "--version"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip()); base = R["old"]
for i, s in enumerate(STEPS):
    cell = lambda r: "none" if r is None else "ok" if "WORD" in r["content"] or "c:1" in r["content"] or not r["is_error"] else "REFUSED" if "permission" in r["content"].lower() or "deny" in r["content"].lower() else "error"
    print("%-62s %s" % (s[:62], " | ".join("%s: %s" % (n, cell(R[n][i])) for n, *_ in CASES)))
for n, *_ in CASES[1:]:
    w = [(STEPS[i], r["content"][:330]) for i, r in enumerate(R[n]) if r and "WORD" not in r["content"] and r["is_error"]]
    if w: print("\n%s, first refusal: %s\n   %s" % (n, w[0][0], w[0][1]))
