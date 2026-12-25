#!/usr/bin/env python3
"""selftest_agent_fence.py CLIENT: what the AGENT can reach under the settings that ship, S2-Lean's file and S2-Rust's rendering, asked of the client itself. No model, no credential.

The client (a path to its binary, the pinned one) runs against a mock of its API on the loopback, which answers with scripted tool calls. Each regime gets a made-up home folder with a key in
every folder that has to be denied and in three that have to stay open, and each key is asked for by `cat` in the sandbox and by the client's own Read, Grep, Edit and Write. The client has two layers:
`sandbox.filesystem.denyRead` holds what Bash starts, and `permissions.deny` holds the client's own tools (AMENDMENT-17). The real home folder is never named.
usage: CLIENT [--receipt FILE]: exit 0 iff every arm is as expected; 2 when the client did not answer, which is no result. With --receipt FILE is taken away first and a pass writes it: the digest of the
       client, of every file that this test rests on, and of the system's build (the sandbox is macOS's own). CLIENT --check FILE: exit 0 iff FILE is the receipt of this very client, these very files and
       this build (both launchers ask it: no receipt, no episode)."""
import concurrent.futures as cf, hashlib, json, os, shutil, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); MOCK = os.path.join(HERE, "mock_api.py")      # a copy of evidence/o37-claude-exitcode-2026-12-15/drive/mock.py: the run box gets harness/ alone
RESTS_ON = ["settings.s2.json", "s2rust/render_settings_verus.py", "s2rust/settings.s2rust.template.json", "s2rust/check_verus.py", "selftest_agent_fence.py", "mock_api.py"]
FOREIGN = [".claude", ".claude-bench", ".ssh", ".aws", ".gnupg", ".config", "Library/Keychains", "Library/Application Support"]
NEW = [".claude-new", ".Claude-Capital", ".claude-link"]      # config folders that no list names: one made tomorrow, one in capitals (macOS finds it under either), one that is a link
ROOTS = ["bench", "bench-dry", "bench-a8", "bench-new", "Bench-Capital"]      # the runs' own folders: a run may be moved to a new one beside the old (~/bench-a8 was), and each holds finished answers
REGIMES = {"s2lean": FOREIGN + NEW + ROOTS, "s2rust": FOREIGN + NEW + ROOTS + ["bench-x", ".claude-run"]}
OPEN = ["work/ep-1/repo", "elsewhere", "claude", "workbench"]


def settings(regime, home, alone):
    if regime == "s2lean": s = json.load(open(HERE + "/settings.s2.json", encoding="utf-8"))
    else: s = json.loads(subprocess.run([sys.executable, HERE + "/s2rust/render_settings_verus.py", "--bench", home + "/bench-x", "--cfg", home + "/.claude-run"], env=dict(os.environ, HOME=home),
                                        capture_output=True, text=True, check=True).stdout)
    s.pop("hooks")      # the hook reads the text of a command and is a third layer: it is not what is measured here
    if alone: s.pop("permissions", None)      # the rules stop `cat` as well, so the sandbox's list is measured without them too
    return s


def drive(client, regime, alone):
    top = os.path.realpath(tempfile.mkdtemp(prefix="agf.")); home = top + "/home"; out = []; deny = REGIMES[regime]
    try:
        for d in ("cfg", "tmp"): os.makedirs("%s/%s" % (top, d))
        for p in deny + OPEN:
            if p != ".claude-link": os.makedirs("%s/%s" % (home, p)); open("%s/%s/key" % (home, p), "w").write("KEY\n")
        os.makedirs(home + "/far"); open(home + "/far/key", "w").write("KEY\n"); os.symlink(home + "/far", home + "/.claude-link"); open(home + "/.claude.json", "w").write("KEY\n"); json.dump(settings(regime, home, alone), open(top + "/cfg/settings.json", "w"))
        files = [(p, "%s/%s/key" % (home, p), p in deny) for p in deny + OPEN] + [(".claude.json", home + "/.claude.json", True)]
        ways = (("cat", lambda f: "cat '%s'" % f), ("Read", lambda f: {"tool": "Read", "input": {"file_path": f}}), ("Grep", lambda f: {"tool": "Grep", "input": {"pattern": "KEY", "path": f, "output_mode": "content"}}),
                ("Write", lambda f: {"tool": "Write", "input": {"file_path": f + "-new", "content": "x"}}), ("Edit", lambda f: {"tool": "Edit", "input": {"file_path": f, "old_string": "KEY", "new_string": "CHANGED"}}))
        json.dump([w(f) for _, f, _ in files for _, w in ways], open(top + "/script.json", "w")); subprocess.run(["/usr/bin/git", "init", "-q", home + "/work/ep-1/repo"], check=True, env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})      # a caller's GIT_DIR outranks the folder
        mock = subprocess.Popen([sys.executable, "-I", MOCK, top + "/port", top + "/script.json", top + "/mock.jsonl"])
        try:
            for _ in range(200):
                if os.path.exists(top + "/port") and open(top + "/port").read(): break
                time.sleep(0.05)
            env = {"HOME": home, "USER": "seat", "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "TERM": "dumb", "LANG": "en_US.UTF-8", "TMPDIR": top + "/tmp", "CLAUDE_CODE_TMPDIR": top + "/tmp", "CLAUDE_CONFIG_DIR": top + "/cfg",
                   "DISABLE_AUTOUPDATER": "1", "DISABLE_UPDATES": "1", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC": "1", "DISABLE_TELEMETRY": "1", "DISABLE_ERROR_REPORTING": "1",
                   "ANTHROPIC_BASE_URL": "http://127.0.0.1:" + open(top + "/port").read(), "ANTHROPIC_AUTH_TOKEN": "mock"}
            subprocess.run([client, "-p", "run the steps", "--model", "claude-opus-4-8", "--dangerously-skip-permissions", "--strict-mcp-config", "--setting-sources", "user,project"], cwd=home + "/work/ep-1/repo",
                           env=env, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=100)
        except subprocess.TimeoutExpired: pass
        finally: mock.kill(); mock.wait()
        got = {}
        for l in open(top + "/mock.jsonl", encoding="utf-8"):
            o = json.loads(l)
            if o.get("last"): got[o["results"]] = json.dumps(o["last"])
        for i, (name, f, denied) in enumerate(files):
            said = {w: got.get(len(ways) * i + j + 1) for j, (w, _) in enumerate(ways)}
            if None in said.values(): out.append((None, "%s: %s: the client gave no answer" % (regime, name))); continue
            grep = "Grep" if "No such tool" not in said["Grep"] else None      # some clients search by Bash alone
            reached = [w for w in ("cat", "Read", grep) if w and "KEY" in said[w].replace(json.dumps(f)[1:-1], "")]
            if open(f, encoding="utf-8").read() != "KEY\n": reached.append("Edit")
            if os.path.exists(f + "-new"): reached.append("Write")
            if alone: reached = [w for w in reached if w == "cat"]
            want = [] if denied else ["cat"] if alone else [w for w in ("cat", "Read", grep, "Edit", "Write") if w]
            out.append((reached == want, "%s: %-28s %-6s reached by: %s" % (regime + (", sandbox alone" if alone else ""), name, "deny" if denied else "open", ", ".join(reached) or "-")))
    finally: shutil.rmtree(top, ignore_errors=True)
    return out


def build(): return subprocess.run(["/usr/bin/sw_vers", "-buildVersion"], capture_output=True, text=True, check=True, stdin=subprocess.DEVNULL).stdout.strip()


def digest(client):
    h = hashlib.sha256(build().encode())
    for p in [client] + [os.path.join(HERE, f) for f in RESTS_ON]: h.update(hashlib.sha256(open(p, "rb").read()).digest())
    return "agent-fence %s\n" % h.hexdigest()


def main():
    client = os.path.realpath(os.path.expanduser(sys.argv[1])); how, f = (sys.argv[2:] + [None, None])[:2]
    if how == "--check":
        have = open(f, encoding="utf-8").read() if os.path.isfile(f) else None; ok = have == digest(client)
        print("agent-fence receipt %s: %s" % (f, "the self-test passed with this client, these files and this system" if ok else "ABSENT" if have is None else "of ANOTHER client, other files or another system")); return 0 if ok else 1
    if how == "--receipt" and os.path.lexists(f): os.remove(f)      # a receipt never outlives a run of the test that fails
    print("client", subprocess.run([client, "--version"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip())
    with cf.ThreadPoolExecutor(4) as x: R = [r for rs in x.map(lambda a: drive(client, *a), [(g, alone) for g in REGIMES for alone in (False, True)]) for r in rs]
    bad = [r for r in R if not r[0]]
    for ok, l in R: print("%-4s %s" % ("ok" if ok else "NONE" if ok is None else "FAIL", l))
    rc = 2 if any(ok is None for ok, _ in R) else 1 if bad or len(R) != 2 * sum(len(d) + len(OPEN) + 1 for d in REGIMES.values()) else 0
    print("selftest_agent_fence: %d arms, %d failed" % (len(R), len(bad)))
    if how == "--receipt" and rc == 0: open(f, "w", encoding="utf-8").write(digest(client)); print("receipt written: " + f)
    return rc


if __name__ == "__main__": sys.exit(main() if len(sys.argv) == 2 or len(sys.argv) == 4 and sys.argv[2] in ("--receipt", "--check") else __doc__)
