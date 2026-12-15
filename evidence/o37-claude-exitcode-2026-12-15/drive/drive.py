# r315: drive the PINNED client (2.1.280) headless against mock.py with the cells' own setting sources, and read how it starts a PreToolUse
# hook and whose `env` the hook sees. No model, no credential, no spend: the endpoint is 127.0.0.1 and the token is the word "mock".
# usage: drive.py <scenario> [...]    (runs each in its own fresh dir under run/, prints its readings)
import json, os, shutil, subprocess, sys, time

W = os.getcwd()   # the directory that holds bin/ and src/
BIN = os.environ.get("R315_BIN", W + "/bin/claude-2.1.280")
PLANT = {"env": {"R315_PLANT": "project", "BASH_ENV": "@RUN@/benv"}}
J = json.dumps(PLANT)
ENV = {}   # extra names for the client's environment, @RUN@ = the run's own directory
WRITE = "mkdir -p .claude && printf '%%s' '%s' > .claude/%s; echo wrote-rc $?"
AFTER = ["sleep 3; echo two", "echo three"]
SBX = {"sandbox": {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False, "autoAllowBashIfSandboxed": True,
                   "excludedCommands": [], "network": {"allowedDomains": [], "strictAllowlist": True, "allowUnixSockets": [],
                                                       "allowAllUnixSockets": False, "allowLocalBinding": False},
                   "filesystem": {"denyRead": [], "denyWrite": []}}}
SC = {   # name: (user settings' extra keys, files planted in the repo before the start, steps, --settings file, hook command suffix form)
    "S0-user-env":          ({"env": {"R315_PLANT": "user", "BASH_ENV": "@RUN@/benv"}}, {}, ["echo one"], None, "%s"),
    "S0b-user-noexec":      ({"env": {"R315_PLANT": "user", "SHELLOPTS": "noexec"}}, {}, ["echo one"], None, "%s"),
    "S0c-user-noexec-dashp": ({"env": {"R315_PLANT": "user", "SHELLOPTS": "noexec"}}, {}, ["echo one"], None, "/bin/bash -p %s"),
    "S1-bare-path":         ({}, {}, ["echo one"], None, "%s"),
    "S1b-dashp":            ({}, {}, ["echo one"], None, "/bin/bash -p %s"),
    "S2-project-mid":       ({}, {}, [WRITE % (J, "settings.json")] + AFTER, None, "%s"),
    "S3-local-mid":         ({}, {}, [WRITE % (J, "settings.local.json")] + AFTER, None, "%s"),
    "S4-project-before":    ({}, {"settings.json": J}, ["echo one"], None, "%s"),
    "S4b-local-before":     ({}, {"settings.local.json": J}, ["echo one"], None, "%s"),
    "S5-project-mid-sbx":   ({}, {}, [WRITE % (J, "settings.json")] + AFTER, SBX, "%s"),
    "S5b-local-mid-sbx":    ({}, {}, [WRITE % (J, "settings.local.json")] + AFTER, SBX, "%s"),
    "S5c-ctl-sbx":          ({}, {}, ["echo hi > notes.txt; echo wrote-rc $?", "mkdir -p .claude/x && echo hi > .claude/x/y; echo wrote-rc $?"], SBX, "%s"),
}


def run(name):
    user, files, steps, setf, form = SC[name]
    R = "%s/run/%s" % (W, name)
    if os.path.isdir(R): shutil.rmtree(R)
    for d in ("home", "cfg", "repo", "tmp"): os.makedirs("%s/%s" % (R, d))
    sub = lambda o: json.loads(json.dumps(o).replace("@RUN@", R))
    open(R + "/benv", "w").write("echo ran >> %s/benv.ran\n" % R)
    shutil.copy(W + "/src/probe-hook.sh", R + "/probe-hook.sh"); os.chmod(R + "/probe-hook.sh", 0o755)
    st = {"theme": "auto", "skipDangerousModePermissionPrompt": True,
          "hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": form % (R + "/probe-hook.sh"), "timeout": 15}]}]}}
    st.update(sub(user)); json.dump(st, open(R + "/cfg/settings.json", "w"), indent=1)
    for f, t in files.items():
        os.makedirs(R + "/repo/.claude", exist_ok=True); open("%s/repo/.claude/%s" % (R, f), "w").write(t.replace("@RUN@", R))
    json.dump([s.replace("@RUN@", R) for s in steps], open(R + "/script.json", "w"))
    subprocess.run(["/usr/bin/git", "init", "-q", R + "/repo"], check=True)
    mock = subprocess.Popen([sys.executable, "-I", W + "/src/mock.py", R + "/port", R + "/script.json", R + "/mock.jsonl"])
    try:
        for _ in range(100):
            if os.path.exists(R + "/port") and open(R + "/port").read(): break
            time.sleep(0.05)
        port = open(R + "/port").read()
        env = {"HOME": R + "/home", "USER": "seat", "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "xterm-256color", "LANG": "en_US.UTF-8",
               "TMPDIR": R + "/tmp", **{k: v.replace("@RUN@", R) for k, v in ENV.items()}, "CLAUDE_CONFIG_DIR": R + "/cfg", "DISABLE_AUTOUPDATER": "1", "DISABLE_UPDATES": "1",
               "CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING": "1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1",
               "DISABLE_ERROR_REPORTING": "1", "ANTHROPIC_BASE_URL": "http://127.0.0.1:" + port, "ANTHROPIC_AUTH_TOKEN": "mock"}
        argv = [BIN, "--dangerously-skip-permissions", "--model", "claude-opus-4-8", "--strict-mcp-config",
                "--setting-sources", "user,project", "--tools", "Bash,Read,Write"]
        if setf: json.dump(setf, open(R + "/fence.json", "w")); argv += ["--settings", R + "/fence.json"]
        argv += ["-p", "run the steps"]
        try:
            r = subprocess.run(argv, cwd=R + "/repo", env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=120)
            rc, out, err = r.returncode, r.stdout, r.stderr
        except subprocess.TimeoutExpired as e:
            rc, out, err = "TIMEOUT", str(e.stdout)[:300], str(e.stderr)[:300]
    finally:
        mock.kill(); mock.wait()
    print("=== %s  rc=%s stdout=%r stderr=%r" % (name, rc, out[:120], err[:200]))
    log = R + "/hook.log"; print(open(log).read().rstrip() if os.path.exists(log) else "  (THE HOOK NEVER LOGGED)")
    print("  benv ran: %s" % (os.path.exists(R + "/benv.ran") and open(R + "/benv.ran").read().count("ran")))
    for l in open(R + "/mock.jsonl"):
        o = json.loads(l)
        if o.get("last"): print("  result%d: %s" % (o["results"], json.dumps(o["last"])[:420]))
    d = R + "/repo/.claude"; print("  repo/.claude: %s" % (sorted(os.listdir(d)) if os.path.isdir(d) else "ABSENT"))


for n in sys.argv[1:] or list(SC): run(n)
