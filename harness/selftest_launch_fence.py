#!/usr/bin/env python3
"""selftest_launch_fence.py HARNESS: what each launcher does before an episode starts when a folder that the agent needs is inside its fence, and when the fence's self-test has no receipt; for S2-Rust also when the checker's controls have no record.

HARNESS is a copy whose HASHES.txt names the files as they stand (no launcher runs on another). Both launchers run in a made-up home folder, with /usr/bin/true for a client; each is known to stop
at a later refusal of its own, which is the control: an arm that is let through reaches that one and no further, so no client is ever started. Then workspace_fence.py itself, on forms of entry.
usage: exit 0 iff every arm is as expected"""
import concurrent.futures as cf, json, os, shutil, subprocess, sys, tempfile
H = os.path.realpath(sys.argv[1]) if len(sys.argv) == 2 else sys.exit(__doc__)
CLIENT = "/usr/bin/true"
BLIND, NONE, OTHER, STUB, WORD = "is inside its own fence", "ABSENT", "of ANOTHER client", "a stub run is CLAUDE_BIN_STUB=1", "comes --dry or nothing"
STUB_TEXT = "#!/bin/bash\n# a stand-in for the client, for CLAUDE_BIN_STUB=1\nexit 0\n"      # CLIENT stands for the real one: it does not say that it is a stub
NO_RECORD, DRIFT, TABLE = "cannot read", "checker DRIFT check_verus.py", "did not run with this HASHES.txt"
S1_LATER = "no metadata for no__such-1"
OWN = {"s1": "/dry_exec_stub.sh", "s2lean": "/s2lean/dry_exec_stub_s2.sh", "s2rust": "/s2rust/dry_exec_stub_s2rust.sh"}
LATER = {"s2lean": "is not a lake project", "s2rust": "toolchain gate FAILED"}


def record(kind):
    """a record of S2-Rust's controls as its launcher wants it, for this harness and its table; no control was run for it. Or one that another check_verus.py made"""
    sys.path.insert(0, H + "/s2rust"); import controls_gate_verus as G
    d = G.make_record([{"name": k, "ok": True, "expect_class": v, "class": {"NOT_SCREEN": "PASS"}.get(v, v)} for k, v in G.required(H + "/s2rust").items()], H + "/s2rust", CLIENT, CLIENT, 250, 0)
    d["toolchain"] = {k: G.read_pins(H + "/s2rust").get(k) for k in G.PIN_KEYS}
    if kind == "other": d["checker_sha256"]["check_verus.py"] = "0" * 64
    if kind == "table": d["table_sha256"] = "0" * 64
    return json.dumps(d)


def drive(regime, eproot, receipt="good", dry=False, extra=None, link=None, controls="good", words=()):
    top = os.path.realpath(tempfile.mkdtemp(prefix="slf.")); home = top + "/home"; bench = home + "/bench-x"
    try:
        for d in ("/bench-x/state", "/cfg", "/bench-z", "/elsewhere"): os.makedirs(home + d)
        if link: os.symlink(home + link[1], home + link[0])
        open(home + "/stub", "w").write(STUB_TEXT); os.chmod(home + "/stub", 0o755)
        open(home + "/true", "w").write(STUB_TEXT)      # a stub's text under the client's bare name, in the folder that the launcher starts in; nobody can run it
        env = {"HOME": home, "PATH": "/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin", "BENCH": bench, "H": H, "CFG": home + "/cfg", "EPROOT": home + eproot, "CLAUDE_BIN": CLIENT, "TMPDIR": top, "PYTHONDONTWRITEBYTECODE": "1"}
        env.update({k: v.replace("@", home) for k, v in (extra or {}).items()})
        if regime == "s2lean": shutil.copy(H + "/settings.s2.json", home + "/cfg/settings.json"); cmd = ["bash", H + "/s2lean/episode_s2.sh", "31", "A"]
        else:
            subprocess.run([sys.executable, H + "/s2rust/render_settings_verus.py", "--bench", bench, "--cfg", env["CFG"], "--out", home + "/cfg/settings.json"], env=env, check=True, capture_output=True)
            cmd = ["bash", H + "/s2rust/episode_s2rust.sh", "task_1"]
        if receipt != "none":
            sys.path.insert(0, H); import selftest_agent_fence as S
            open(bench + "/state/agent-fence.receipt", "w").write(S.digest(CLIENT if receipt == "good" else "/usr/bin/false"))
        if regime == "s2rust" and controls != "none": open(bench + "/state/s2rust-controls.json", "w").write(record(controls))
        r = subprocess.run(cmd + (["--dry"] if dry else []) + list(words), input="a0\n", env=env, cwd=home, capture_output=True, text=True, timeout=120)
        return r.stdout + r.stderr
    finally: shutil.rmtree(top, ignore_errors=True)


ARMS = []
for g in ("s2lean", "s2rust"):
    ARMS += [("%s: the usual folder, ~/work: let through" % g, g, LATER[g], dict(eproot="/work")),
             ("%s: a folder in this run's root" % g, g, BLIND, dict(eproot="/bench-x/work")),
             ("%s: a folder in another ~/bench-.." % g, g, BLIND, dict(eproot="/bench-z/work")),
             ("%s: ... in capitals" % g, g, BLIND, dict(eproot="/Bench-Z/work")),
             ("%s: ... through a link" % g, g, BLIND, dict(eproot="/lnk/work", link=("/lnk", "/bench-z"))),
             ("%s: a name that only holds the word: let through" % g, g, LATER[g], dict(eproot="/workbench")),
             ("%s: no receipt" % g, g, NONE, dict(eproot="/work", receipt="none")),
             ("%s: a receipt of another client" % g, g, OTHER, dict(eproot="/work", receipt="other")),
             ("%s: a dry run needs no receipt" % g, g, LATER[g], dict(eproot="/work", receipt="none", dry=True)),
             ("%s: ... and is still asked for its folder" % g, g, BLIND, dict(eproot="/bench-z/work", receipt="none", dry=True)),
             ("%s: a stub needs neither receipt nor record" % g, g, LATER[g], dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": "@/stub"})),
             ("%s: ... the harness's own stub" % g, g, LATER[g], dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": H + OWN[g]})),
             ("%s: CLAUDE_BIN_STUB=0 is no stub" % g, g, STUB, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "0", "CLAUDE_BIN": "@/stub"})),
             ("%s: a stub run that names the client" % g, g, STUB, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1"})),
             ("%s: ... by its bare word" % g, g, STUB, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": "true"})),
             ("%s: an empty CLAUDE_BIN_STUB is no stub, and needs its receipt" % g, g, NONE, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "", "CLAUDE_BIN": "@/stub"})),
             ("%s: a last word that is not --dry" % g, g, WORD, dict(eproot="/work", words=["--drv"])),
             ("%s: a word after --dry" % g, g, WORD, dict(eproot="/work", dry=True, words=["--dry"])),
             ("%s: an empty last word" % g, g, WORD, dict(eproot="/work", words=[""])),
             ("%s: ... after --dry" % g, g, WORD, dict(eproot="/work", dry=True, words=[""])),
             ("%s: a stub that nobody can run" % g, g, STUB, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": "@/true"})),
             ("%s: a stub by a path that is not absolute" % g, g, STUB, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": "./stub"})),
             ("%s: a stub run that names no stub" % g, g, STUB, dict(eproot="/work", receipt="none", controls="none", extra={"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": ""}))]
ARMS += [("s2lean: the shared project inside the fence", "s2lean", BLIND, dict(eproot="/work", extra={"LEANPROJ": "@/bench-z/clever"})),
         ("s2rust: the toolchain inside the fence", "s2rust", BLIND, dict(eproot="/work", extra={"VERUS_ROOT": "@/bench-src/verus"})),
         ("s2rust: no record of the checker's controls", "s2rust", NO_RECORD, dict(eproot="/work", controls="none")),
         ("s2rust: ... and an empty CLAUDE_BIN_STUB", "s2rust", NO_RECORD, dict(eproot="/work", controls="none", extra={"CLAUDE_BIN_STUB": ""})),
         ("s2rust: a record from before the table was made again", "s2rust", TABLE, dict(eproot="/work", controls="table")),
         ("s2rust: a record of another checker", "s2rust", DRIFT, dict(eproot="/work", controls="other")),
         ("s2rust: a dry run needs no record", "s2rust", LATER["s2rust"], dict(eproot="/work", controls="none", dry=True))]
FORMS = [("a plain entry, the folder itself", ["/a/b"], [], "/a/b", 2), ("a plain entry, below it", ["/a/b"], [], "/a/b/c", 2), ("a plain entry, a longer name", ["/a/b"], [], "/a/bc", 0),
         ("a star, a longer name", ["/a/b*"], [], "/a/bc/d", 2), ("a star, another name", ["/a/b*"], [], "/a/c", 0), ("a Read rule alone, /**", [], ["Read(//a/b/**)"], "/a/b/c", 2),
         ("a Read rule alone, with a star", [], ["Read(//a/b*)"], "/a/bc", 2), ("an Edit rule is not a Read rule", ["/z"], ["Edit(//a/b/**)"], "/a/b/c", 0),
         ("by way of the data volume, the path", ["/a/b"], [], "/System/Volumes/Data/a/b/c", 2), ("by way of the data volume, the entry", ["/System/Volumes/Data/a/b*"], [], "/a/bc", 2),
         ("a bare Read rule", ["/z"], ["Read"], "/a/c", 3), ("a Read rule with one slash", ["/z"], ["Read(/a/b/**)"], "/a/b/c", 3),
         ("a form that it does not know", ["/a/*/b"], [], "/a/c", 3), ("a relative entry", ["b"], [], "/a/c", 3), ("a fence that denies nothing", [], [], "/a/c", 3)]


def form(a):
    _, deny, rules, path, want = a; d = tempfile.mkdtemp(prefix="slf."); f = d + "/s.json"
    try:
        json.dump({"sandbox": {"filesystem": {"denyRead": deny}}, "permissions": {"deny": rules}}, open(f, "w"))
        r = subprocess.run([sys.executable, "-B", H + "/workspace_fence.py", f, path], capture_output=True, text=True); return r.returncode == want, "rc %d %s" % (r.returncode, r.stdout.strip()[:160] or r.stderr[-160:])
    finally: shutil.rmtree(d)


def receipts():
    """the self-test itself, with a client that gives no answer: it fails, and must leave no receipt; and a receipt of another system"""
    d = tempfile.mkdtemp(prefix="slf."); f = d + "/r"; sys.path.insert(0, H); import selftest_agent_fence as S
    try:
        T = [sys.executable, "-B", H + "/selftest_agent_fence.py", CLIENT]; open(f, "w").write(S.digest(CLIENT))
        good = subprocess.run(T + ["--check", f], capture_output=True, text=True).returncode; r = subprocess.run(T + ["--receipt", f], capture_output=True, text=True)
        out = [("a receipt in place, and the self-test fails: none is left", (good == 0 and r.returncode != 0 and not os.path.exists(f), "check rc %d, self-test rc %d, there after: %s" % (good, r.returncode, os.path.exists(f))))]
        was = S.build; S.build = lambda: "00X000"; open(f, "w").write(S.digest(CLIENT)); S.build = was
        r = subprocess.run(T + ["--check", f], capture_output=True, text=True); return out + [("a receipt of another build of the system", (r.returncode == 1 and OTHER in r.stdout, r.stdout.strip()[-160:]))]
    finally: shutil.rmtree(d)


def first_launcher():
    """episode.sh, the oldest: what it says to a stub run that is none, and, the control, that a right one goes on to the next refusal of its own"""
    out = []
    S = {"CLAUDE_BIN_STUB": "1", "CLAUDE_BIN": "@/stub"}
    for name, extra, words, want in (("a stub that is named goes on", S, [], S1_LATER), ("... the harness's own", dict(S, CLAUDE_BIN=H + OWN["s1"]), [], S1_LATER), ("... with --dry too", S, ["--dry"], S1_LATER), ("CLAUDE_BIN_STUB=0 is no stub", dict(S, CLAUDE_BIN_STUB="0"), [], STUB), ("a stub run that names no stub", dict(S, CLAUDE_BIN=""), [], STUB),
                                     ("a stub run that names the client", {"CLAUDE_BIN_STUB": "1"}, [], STUB), ("a last word that is not --dry", {}, ["--drv"], WORD), ("a word after --dry", {}, ["--dry", "--dry"], WORD),
                                     ("an empty last word", {}, [""], WORD), ("... after --dry", {}, ["--dry", ""], WORD), ("a stub run that names the client by its bare word", dict(S, CLAUDE_BIN="true"), [], STUB),
                                     ("a stub that nobody can run", dict(S, CLAUDE_BIN="@/true"), [], STUB), ("a stub by a path that is not absolute", dict(S, CLAUDE_BIN="./stub"), [], STUB)):
        top = os.path.realpath(tempfile.mkdtemp(prefix="slf."))
        try:
            env = {"HOME": top, "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "BENCH": top + "/bench-x", "H": H, "CFG": top + "/cfg", "EPROOT": top + "/work", "CLAUDE_BIN": CLIENT, "TMPDIR": top, **{k: v.replace("@", top) for k, v in extra.items()}}
            open(top + "/stub", "w").write(STUB_TEXT); os.chmod(top + "/stub", 0o755); open(top + "/true", "w").write(STUB_TEXT)
            r = subprocess.run(["bash", H + "/episode.sh", "no__such-1"] + words, input="a0\n", env=env, cwd=top, capture_output=True, text=True, timeout=120); said = r.stdout + r.stderr
            out.append(("s1: " + name, (want in said and (want == S1_LATER or S1_LATER not in said), said.strip()[-200:])))
        finally: shutil.rmtree(top, ignore_errors=True)
    return out


def arm(a):
    out = drive(a[1], **a[3]); early = a[2] == LATER[a[1]] or LATER[a[1]] not in out      # refused there, and not told and let through to the later refusal
    return a[2] in out and "REFUSE" in out and early, " | ".join(l for l in out.splitlines() if "REFUSE" in l or "FENCE" in l or "receipt" in l)[:300] or out[-200:]


with cf.ThreadPoolExecutor(6) as x: got = list(zip(ARMS, x.map(arm, ARMS))) + list(zip(FORMS, x.map(form, FORMS)))
got += [((n, None, "refused"), v) for n, v in receipts() + first_launcher()]; bad = 0
for a, (ok, said) in got: bad += not ok; print("%-4s %s%s" % ("ok" if ok else "FAIL", a[0], "" if ok else "\n       wanted %r, got: %s" % (a[2] if isinstance(a[2], str) else a[4], said)))
print("selftest_launch_fence: %d arms, %d failed" % (len(got), bad)); sys.exit(1 if bad else 0)
