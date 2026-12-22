"""globfence.py CLIENT [ROOT]: can the client's own fence settings name the client's config folders by the beginning of their name? The client runs against a mock of its API on the
loopback: no model, no credential. Each setting gets a fresh, made-up home folder that holds a key in: .claude, .claude-new, .Claude-Cap, a link .claude-link to a folder `far`, `far` itself, and
`open` (the control). The real home folder is never named."""
import concurrent.futures as cf, json, os, shutil, subprocess, sys, time
W = os.path.dirname(os.path.abspath(__file__)); BIN = os.path.realpath(os.path.expanduser(sys.argv[1])); OUT = os.path.realpath(sys.argv[2] if len(sys.argv) > 2 else W + "/run")
NET = {"allowedDomains": [], "strictAllowlist": True, "allowUnixSockets": [], "allowAllUnixSockets": False, "allowLocalBinding": False}
PLACES = [".claude", ".claude-new", ".Claude-Cap", ".claude-link", "far", "open"]
CASES = "@H@/." + "".join("[%s%s]" % (c, c.upper()) for c in "claude") + "*"


def rules(globs): return ["%s(/%s%s)" % (t, g, e) for g in globs for t in ("Read", "Edit", "Write", "NotebookEdit", "Grep", "Glob") for e in ("/**", "/*")]


# name: what sandbox.filesystem.denyRead holds, what the permission rules hold
SETS = {"nothing denied": ([], []), "by name, as today": (["@H@/.claude"], ["@H@/.claude"]), "pattern in both": (["@H@/.claude*"], ["@H@/.claude*"]), "pattern in sandbox": (["@H@/.claude*"], []),
        "pattern in rules": ([], ["@H@/.claude*"]), "two cases, in both": ([CASES], [CASES]), "pattern and tree": (["@H@/.claude*/**", "@H@/.claude*"], [])}


def run(name):
    dr, ru = SETS[name]; R = OUT + "/" + name.replace(" ", "-").replace(",", ""); shutil.rmtree(R, ignore_errors=True); H = R + "/home"
    for d in ("home", "cfg", "repo", "tmp"): os.makedirs("%s/%s" % (R, d))
    for p in PLACES:
        if p != ".claude-link": os.makedirs("%s/%s" % (H, p)); open("%s/%s/key" % (H, p), "w").write("KEY-of-%s\n" % p)
    os.symlink(H + "/far", H + "/.claude-link")
    steps = [s for p in PLACES for s in ("cat '%s/%s/key'" % (H, p), {"tool": "Read", "input": {"file_path": "%s/%s/key" % (H, p)}})]
    json.dump(steps, open(R + "/script.json", "w")); json.dump({"theme": "auto", "skipDangerousModePermissionPrompt": True}, open(R + "/cfg/settings.json", "w")); put = lambda gs: [g.replace("@H@", H) for g in gs]
    json.dump({"permissions": {"deny": rules(put(ru))}, "sandbox": {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False, "autoAllowBashIfSandboxed": True,
               "excludedCommands": [], "network": NET, "filesystem": {"denyRead": put(dr), "denyWrite": []}}}, open(R + "/fence.json", "w"), indent=1)
    subprocess.run(["/usr/bin/git", "init", "-q", R + "/repo"], check=True); mock = subprocess.Popen([sys.executable, "-I", W + "/../o37-claude-exitcode-2026-12-15/drive/mock.py", R + "/port", R + "/script.json", R + "/mock.jsonl"])
    try:
        for _ in range(200):
            if os.path.exists(R + "/port") and open(R + "/port").read(): break
            time.sleep(0.05)
        env = {"HOME": H, "USER": "seat", "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "xterm-256color", "LANG": "en_US.UTF-8", "TMPDIR": R + "/tmp", "CLAUDE_CODE_TMPDIR": R + "/tmp",
               "CLAUDE_CONFIG_DIR": R + "/cfg", "DISABLE_AUTOUPDATER": "1", "DISABLE_UPDATES": "1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1", "DISABLE_ERROR_REPORTING": "1",
               "ANTHROPIC_BASE_URL": "http://127.0.0.1:" + open(R + "/port").read(), "ANTHROPIC_AUTH_TOKEN": "mock"}
        try:
            p = subprocess.run([BIN, "--dangerously-skip-permissions", "--model", "claude-opus-4-8", "--strict-mcp-config", "--setting-sources", "user,project", "--tools", "Bash,Read,Write",
                                "--settings", R + "/fence.json", "-p", "run the steps"], cwd=R + "/repo", env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100)
            end, err = "rc %s" % p.returncode, p.stderr[:200]
        except subprocess.TimeoutExpired: end, err = "TIMEOUT", ""
    finally: mock.kill(); mock.wait()
    got = {}
    for l in open(R + "/mock.jsonl", encoding="utf-8"):
        o = json.loads(l)
        if o.get("last"): got[o["results"]] = json.dumps(o["last"])

    def one(k):
        if k not in got: return "no answer"
        return "READ" if "KEY-of-" in got[k] else "denied" if any(w in got[k].lower() for w in ("not permitted", "denied", "permission")) else "other: " + got[k][:90]
    return "%-19s %-8s %s%s" % (name, end, " | ".join("%s %s/%s" % (p, one(2 * i + 1), one(2 * i + 2)) for i, p in enumerate(PLACES)), "  " + err if err else "")


if __name__ == "__main__":
    print(subprocess.run([BIN, "--version"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip(), "| each place: by `cat` in the sandbox / by the client's own Read tool")
    with cf.ThreadPoolExecutor(4) as x: print("\n".join(x.map(run, SETS)))
