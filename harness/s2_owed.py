#!/usr/bin/env python3
"""s2_owed.py REGIME PLACE: what an S2 run owes before its first episode, in order, stopping at the first step that is not green. No model, no credential, no episode.

Four amendments of 2026-12-22 (the agent's fence; S2-Lean's screen; the rules told to the agent; S2-Rust's assumed facts) each name something that has to be done again before the next run.
This script asks for all of them. It does the asking alone: it makes no table, ships nothing and authorises no run.
REGIME  s2lean | s2rust
PLACE   seat  before the harness is shipped: the table, the texts, and for S2-Rust the kit of finished bodies, which never goes to the run box
        box   on the run box, from the shipped harness (this file's own folder), before the first episode
usage:  s2_owed.py REGIME PLACE [--plan] [--client PATH] [--bench DIR] [--cfg DIR] [--verus-root DIR] [--lynette PATH] [--views DIR] [--record FILE] [--logs DIR] [--wall SECONDS]
        --bench is the run's folder, by default the one that holds this harness; --cfg the agent's config folder, by default the launchers' own (~/.claude-bench).
        The first line names both. --plan prints the steps and runs none. --client is the pinned client's binary (box). --views is build_views_verus.py's folder (s2rust; at the seat with its gt/).
        --record (s2rust, seat) is where the kit writes the record of its controls, by default s2rust-controls.json in the views' folder; copy it, and nothing else of that folder's gt/, to state/ in the run's folder.
exit:   0 every step green · 1 a step was not, and nothing after it ran · 2 usage. Stopped by a signal, it ends the step that runs, and is not 0
THE LAUNCHERS KEEP THEIR OWN REFUSALS (their pins, the fence's receipt, the controls' record, the smoke). A green here replaces none of them."""
import argparse, hashlib, os, re, signal, subprocess, sys, tempfile, time
H = os.path.dirname(os.path.abspath(__file__)); HOME = os.path.expanduser("~")
KINDS = (".py", ".sh", ".md", ".template", ".lean", ".sb", ".json")
NO_ROW = {"hashes.sh": "makes the table", "contamination.py": "the first stage's, at the seat", "fetch_problem_statements.py": "the first stage's, at the seat",
          "TASKLIST.json": "sync_studio.sh lays it beside", "IMAGE-DIGESTS.json": "sync_studio.sh lays it beside"}
NOT_OURS = ["BASH_ENV", "ENV", "BENCH", "CFG", "VIEWS", "EPROOT", "LEANPROJ", "CLAUDE_BIN", "CLAUDE_BIN_STUB", "CLAUDE_CONFIG_DIR", "DRY_RUN", "MODEL", "MAX_TURNS"]      # a caller's run variables reach no step
CONFIG = "what else lies in the config folder: a launcher refuses a CLAUDE.md, a hook, a skill or an old session there, at each episode"
NOT_ASKED = {"s2lean": [CONFIG, "this box's shared project (its pins, its build, its links, its .git), the rows of the views, and a solution that lies in the run's folder: the launcher asks, in the dry or at the first episode",
                        "a run-shaped dry: DRY_RUN=1 with s2lean/run_s2_stage0.sh, which calls it a part of its gate; no step here is one", "the smoke: five episodes with a model (s2lean/smoke_s2.sh); run_s2_stage0.sh refuses without it", "the controls themselves: s2lean/s2_controls.sh with a kit made at the seat; here their record is read"],
             "s2rust": [CONFIG, "gt_pass_verus.py over the drawn tasks"]}


def pins(a):
    """every file that HASHES.txt names has its bytes, and every file in the harness's own folder, arms/, s2lean/ and s2rust/ has a row, one that begins the line as the launchers want it (not the folders below them, nor the rows of three fields)"""
    table = os.path.join(H, "HASHES.txt")
    if not os.path.isfile(table): return ["there is no HASHES.txt"]
    rows = [l.split() for l in open(table, encoding="utf-8") if l.strip() and l[0] not in "# \t"]; two = {}; bad = []
    for r in rows:
        if len(r) != 2: continue
        if r[0] in two: bad.append("%s has two rows" % r[0])
        two[r[0]] = r[1]
    for k, v in sorted(two.items()):
        if k == "problem_statements.json" or not k.endswith(KINDS): continue
        if not re.fullmatch(r"[0-9a-f]{64}", v): bad.append("%s: its value is no digest" % k); continue
        f = os.path.join(H, "settings.bench.json" if k == "settings.json" else k)
        if not os.path.isfile(f): bad.append("%s is not there" % k)
        elif hashlib.sha256(open(f, "rb").read()).hexdigest() != v: bad.append("%s differs" % k)
    for d in ("", "arms", "s2lean", "s2rust"):
        for n in sorted(os.listdir(os.path.join(H, d))) if os.path.isdir(os.path.join(H, d)) else []:
            k = os.path.join(d, n)
            seen = not n.startswith(".") and not n.endswith(".pyc") and not (d == "s2rust" and n.startswith("HASHES")) if d in ("s2lean", "s2rust") else n.endswith(KINDS)      # there the launchers take every file, of any kind
            if seen and os.path.isfile(os.path.join(H, k)) and k not in two and k not in NO_ROW: bad.append("%s has no row" % k)
    return bad + (["make the table again at the seat (hashes.sh), commit, ship"] if bad else [])


def folders(a):
    """the run's folder (box) and the views (s2rust) are there: a leak check of a folder that is not there finds nothing"""
    return ["%s is not a folder" % d for d in ([a.bench] if a.place == "box" else []) + ([a.views] if a.regime == "s2rust" else []) if not os.path.isdir(d)]


def settings(a):
    """the config folder's settings.json is the pinned settings.s2.json: no sync script puts it there"""
    want = [l.split()[1] for l in open(os.path.join(H, "HASHES.txt"), encoding="utf-8") if l.startswith("settings.s2.json ")]; f = os.path.join(a.cfg, "settings.json")
    if not os.path.isfile(f): return ["%s is not there" % f]
    return [] if hashlib.sha256(open(f, "rb").read()).hexdigest() in want else ["%s is not the pinned settings.s2.json: copy the harness's over it" % f]


def client(a):
    want = [l.split()[1] for l in open(os.path.join(H, "HASHES.txt"), encoding="utf-8") if l.startswith("claude-version ")]
    try: got = subprocess.run([a.client, "--version"], capture_output=True, text=True, timeout=60).stdout.split()[:1]
    except (OSError, subprocess.TimeoutExpired) as e: return ["%s: %s" % (a.client, e)]
    return [] if len(want) == 1 and got == want else ["%s says %s, pinned %s" % (a.client, got, want)]


def steps(a):
    py = lambda f, *x: [sys.executable, os.path.join(H, f), *x]
    sh = lambda f, *x: ["bash", os.path.join(H, f), *x]
    verus = os.path.join(a.verus_root, "verus"); env = {"VERUS_ROOT": a.verus_root, "LYNETTE_BIN": a.lynette, "HASHES": os.path.join(H, "HASHES.txt"), "VIEWS_SRC": a.views or "", "H": H}
    if a.regime == "s2rust": env["PATH"] = os.path.join(HOME, ".cargo/bin") + ":" + os.environ.get("PATH", "/usr/bin:/bin")      # the launcher and the toolchain's smoke put it there too: verus asks rustup
    first = [("the table names every file as it stands", pins)]
    told = {"s2lean": [("the screen's own test", py("s2lean/screen.py", "--selftest")), ("the agent is told what the screen refuses", py("s2lean/selftest_prompt_coverage.py"))],
            "s2rust": [("the agent is told what the checker refuses", py("s2rust/selftest_prompt_coverage.py")), ("the settings as rendered", py("s2rust/selftest_settings_verus.py"))]}[a.regime]
    if a.place == "box" or a.regime == "s2rust": first.append(("the folders are there", folders))
    if a.place == "seat":
        return first + told + ([("the kit of finished bodies (the controls)", py("s2rust/selftest_check_verus.py", a.views, verus, a.lynette, "--record=" + a.record))] if a.regime == "s2rust" else []), env
    fence = [("each launcher refuses a blind agent and a missing receipt", py("selftest_launch_fence.py", H)),
             ("the agent's fence, by the pinned client; writes the receipt", py("selftest_agent_fence.py", a.client, "--receipt", os.path.join(a.bench, "state", "agent-fence.receipt")))]
    first.append(("the client is the pinned one", client))
    if a.regime == "s2lean":
        return first + [("the agent's settings, in its config folder", settings)] + told + [("the launcher refuses ground truth, on planted layouts", sh("s2lean/selftest_gt_refusal.sh", H))] + fence + [
            ("the controls' record is this checker's, stage %s" % s, py("s2lean/controls_gate.py", os.path.join(a.bench, "state", "s2-controls.json"), os.path.join(H, "s2lean"), "--stage", s)) for s in "ABC"], env
    return first + [("the toolchain is the pinned one", sh("s2rust/smoke_toolchain_verus.sh")),
        ("the agent's settings, in its config folder", py("s2rust/render_settings_verus.py", "--check", os.path.join(a.cfg, "settings.json"), "--bench", a.bench, "--cfg", a.cfg))] + told + [
        ("the checker's fence", py("s2rust/selftest_fence_verus.py", "--verus", verus)), ("the agent's one command", sh("s2rust/selftest_rt_verus.sh", verus))] + fence + [
        ("no finished body lies in the run's folder", py("s2rust/gt_leak_check.py", a.bench)), ("nor in the views", py("s2rust/gt_leak_check.py", a.views)),
        ("the controls' record is this checker's", py("s2rust/controls_gate_verus.py", os.path.join(a.bench, "state", "s2rust-controls.json"), os.path.join(H, "s2rust"))), ("the run-shaped dry", sh("s2rust/selftest_dry_s2rust.sh"))], env


def run(what, env, log, wall):
    """(green, words)"""
    with open(log, "w") as f:
        p = subprocess.Popen(what, stdout=f, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True, env=dict({k: v for k, v in os.environ.items() if k not in NOT_OURS}, PYTHONDONTWRITEBYTECODE="1", **env))
        try: rc = p.wait(wall)
        except subprocess.TimeoutExpired: rc = "none, over %d s" % wall
        finally:      # a signal that ends this script comes here too (see main)
            try: os.killpg(p.pid, signal.SIGKILL)      # what it left behind, too
            except (ProcessLookupError, PermissionError): pass
            p.wait()
    return rc == 0, ["rc %s · %s" % (rc, log)] + ["  " + l[:300] for l in open(log, errors="replace").read().splitlines()[-6:]]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("regime", choices=["s2lean", "s2rust"]); ap.add_argument("place", choices=["seat", "box"]); ap.add_argument("--plan", action="store_true")
    ap.add_argument("--client"); ap.add_argument("--bench", default=os.path.dirname(H)); ap.add_argument("--cfg", default=HOME + "/.claude-bench"); ap.add_argument("--verus-root", default=HOME + "/verus-pin/verus-arm64-macos")
    ap.add_argument("--lynette", default=HOME + "/verus-pin/lynette"); ap.add_argument("--views"); ap.add_argument("--record"); ap.add_argument("--logs"); ap.add_argument("--wall", type=int, default=3600)
    a = ap.parse_args()
    a.bench, a.cfg = os.path.abspath(a.bench), os.path.abspath(a.cfg)
    if a.place == "box" and not a.client: ap.error("box wants --client PATH, the pinned client's binary")
    if a.regime == "s2rust" and not a.views: ap.error("s2rust wants --views DIR")
    if a.record and (a.regime, a.place) != ("s2rust", "seat"): ap.error("--record is for s2rust seat, which writes it")
    a.record = os.path.abspath(a.record or os.path.join(a.views or "", "s2rust-controls.json"))
    for s in (signal.SIGTERM, signal.SIGHUP):
        if signal.getsignal(s) != signal.SIG_IGN: signal.signal(s, lambda n, _: sys.exit(128 + n))      # as Ctrl-C: an exception, so that run() ends its step; what nohup has shut out stays out
    todo, env = steps(a); logs = a.logs or (None if a.plan else tempfile.mkdtemp(prefix="s2owed.")); n = len(todo)
    if logs: os.makedirs(logs, exist_ok=True)
    print("S2 OWED %s %s: %d steps, harness %s, run folder %s, config folder %s" % (a.regime, a.place, n, H, a.bench, a.cfg), flush=True)
    for i, (name, what) in enumerate(todo, 1):
        if a.plan: print("PLAN %d/%d %s: %s" % (i, n, name, what.__doc__ or what.__name__ if callable(what) else " ".join(what))); continue
        t = time.time()
        if callable(what): words = what(a); ok = not words
        else: ok, words = run(what, env, os.path.join(logs, "%02d.log" % i), a.wall)
        print("%s %d/%d %s (%d s)" % ("GREEN" if ok else "RED  ", i, n, name, time.time() - t), flush=True)
        if not ok:
            print("\n".join("    " + w for w in words[:40])); print("STOPPED at %d of %d: %d not run" % (i, n, n - i)); return 1
    for w in NOT_ASKED[a.regime]: print("NOT ASKED HERE: " + w)
    if (a.regime, a.place) == ("s2rust", "seat"): print("TO SHIP%s: %s, as state/s2rust-controls.json in the run's folder" % (" LATER" if a.plan else "", a.record))
    print("PLAN ONLY: nothing was run" if a.plan else "ALL %d GREEN" % n); return 0


if __name__ == "__main__": sys.exit(main())
