# cure_drive.py <harness dir> <label> <client version> [variants]: does the exit status come back when CLAUDE_CODE_TMPDIR is short? The pinned client through a
# scratch cell's OWN rendered fence (render_fence_v3.py of the harness dir), against ../drive/mock.py on the loopback; one run per directory length.
# No model, no credential, no spend. The directories lie under HOME, are made after the render except the one marked `before`, and are removed at the end.
# Needs VERUS_ROOT and CARGO_ROOT in the environment, as the renderer does.
import hashlib, json, os, shutil, subprocess, sys, time

H, LABEL = os.path.realpath(sys.argv[1]), sys.argv[2]
W = os.path.dirname(os.path.realpath(__file__)); HOME = os.path.expanduser("~")
BIN = HOME + "/.local/share/claude/versions/" + (sys.argv[3] if len(sys.argv) > 3 else "2.1.280")
ROOT = HOME + "/cells-r338drive"; C = ROOT + "/dr01"; REPO = C + "/repo"; CFG = HOME + "/.claude-r338drive"   # a run config dir must sit under the config-dir prefix (the renderer refuses otherwise)
PY = "/Library/Developer/CommandLineTools/usr/bin/python3"
STEPS = ["true", "exit 7", "echo a > f; cat f", "/Library/Developer/CommandLineTools/usr/bin/python3 -c 'print(6*7)'", "echo T=$TMPDIR; echo x > \"$TMPDIR/w\" && echo TMPDIR-WRITABLE"]
SUF = "/claude-%d" % os.getuid()
def short(total, tag):   # a directory under HOME whose <dir>/claude-<uid> is exactly `total` bytes
    d = HOME + "/r338" + tag; n = total - len(SUF) - len(d); assert n >= 0, (total, tag); return d + "z" * n
VARS = [("unset", None, 0), ("cell tmp", C + "/tmp", 0)] + [("%d bytes" % t, short(t, "t%d" % t), 1) for t in (40, 43, 44, 45, 47)] + [("40 bytes, before", short(40, "b40"), 2)]
if os.path.exists(ROOT) or os.path.exists(CFG): sys.exit("drive248: REFUSE - %s or %s exists; remove it first" % (ROOT, CFG))
for d in ("repo/bin", "ctl", "tmp"): os.makedirs(os.path.join(C, d))
os.makedirs(CFG)
for t in ("declare", "rt", "bus"): shutil.copy(os.path.join(H, "bin", t), os.path.join(REPO, "bin", t))
subprocess.run(["/usr/bin/git", "init", "-q", REPO], check=True)
if len(sys.argv) > 4: VARS = [v for v in VARS if v[0].split()[0] in sys.argv[4].split(",")]
for n, d, w in VARS:
    if w and os.path.exists(d): sys.exit("drive314: REFUSE - %s exists" % d)
    if w == 2: os.mkdir(d)
json.dump({"theme": "auto", "skipDangerousModePermissionPrompt": True}, open(CFG + "/settings.json", "w"))
try:
    r = subprocess.run(["bash", H + "/cells_bin.sh", ROOT, H], capture_output=True, text=True); assert r.returncode == 0, r.stdout + r.stderr
    env0 = dict(os.environ, TMPDIR="/tmp")
    r = subprocess.run(["python3", H + "/render_fence_v3.py", "--cell", C, "--cfg", CFG, "--verus-root", os.environ["VERUS_ROOT"],
                        "--cargo-root", os.environ["CARGO_ROOT"], "--out", C + "/ctl/fence.json"], capture_output=True, text=True, env=env0)
    assert r.returncode == 0, "render: " + r.stdout[-400:] + r.stderr[-400:]
    fs = json.load(open(C + "/ctl/fence.json"))["sandbox"]["filesystem"]
    tmpd = [x for x in fs.get("denyWrite", []) if "tmp" in x.split("/")[1:3]]
    print("FENCE rendered: denyRead %d · denyWrite %d (tmp entries %s) · allowWrite %s" % (len(fs.get("denyRead", [])), len(fs.get("denyWrite", [])), tmpd, fs.get("allowWrite")))
    r = subprocess.run(["bash", ROOT + "/_bin/cell-claude.sh", "--env"], cwd=REPO, capture_output=True, text=True, env=dict(os.environ, CLAUDE_CONFIG_DIR=CFG))
    assert r.returncode == 0, "env: " + r.stdout[-400:] + r.stderr[-400:]
    env = dict(l.split("=", 1) for l in r.stdout.splitlines() if "=" in l and not l.startswith(" "))
    print("LAUNCH ENV (%s): CLAUDE_CODE_TMPDIR=%s · TMPDIR=%s" % (LABEL, env.get("CLAUDE_CODE_TMPDIR", "UNSET"), env.get("TMPDIR")))
    print("client %s sha256/16 %s" % (os.path.basename(BIN), hashlib.sha256(open(BIN, "rb").read()).hexdigest()[:16]))
    json.dump(STEPS, open(C + "/script.json", "w"))
    for n, d, w in VARS:
        if w == 1: os.mkdir(d)
        for x in ("port", "mock.jsonl", "repo/f"):
            if os.path.exists(C + "/" + x): os.unlink(C + "/" + x)
        e = dict(env); e.pop("CLAUDE_CODE_TMPDIR", None)
        if d: e["CLAUDE_CODE_TMPDIR"] = d
        mock = subprocess.Popen([sys.executable, "-I", os.path.join(W, os.pardir, "drive", "mock.py"), C + "/port", C + "/script.json", C + "/mock.jsonl"])
        try:
            for _ in range(100):
                if os.path.exists(C + "/port") and open(C + "/port").read(): break
                time.sleep(0.05)
            e.update({"ANTHROPIC_BASE_URL": "http://127.0.0.1:" + open(C + "/port").read(), "ANTHROPIC_AUTH_TOKEN": "mock", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1", "DISABLE_ERROR_REPORTING": "1"})
            t0 = time.time(); r = subprocess.run([BIN, "--dangerously-skip-permissions", "--model", "claude-opus-4-8", "--strict-mcp-config", "--setting-sources", "user", "--tools", "Bash",
                                "--settings", C + "/ctl/fence.json", "-p", "run the steps"], cwd=REPO, env=e, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120)
        finally: mock.kill(); mock.wait()
        print("== %s: <dir>/claude-<uid> is %s bytes · client rc=%s · %.0f s for %d commands" % (n, len(d + SUF) if d else "-", r.returncode, time.time() - t0, len(STEPS)))
        for l in open(C + "/mock.jsonl"):
            o = json.loads(l)
            if o.get("last"): print("   [%s] error=%s %s" % (STEPS[o["results"] - 1][:34], o["last"]["is_error"], json.dumps(o["last"]["content"])[:170]))
finally:
    for n, d, w in VARS:
        if w and os.path.isdir(d) and os.path.dirname(d) == HOME and os.path.basename(d).startswith("r338"): shutil.rmtree(d)
    print("short dirs left:", [d for _, d, w in VARS if w and os.path.exists(d)]); shutil.rmtree(ROOT); shutil.rmtree(CFG)
    print("fixture root and config dir removed: %s" % (not os.path.exists(ROOT) and not os.path.exists(CFG)))
