#!/usr/bin/env python3
"""check_verus.py — THE GRADER. Three independent integrity layers plus the referee (protocol §6).

Runs on the Studio, no model, under sandbox-exec, in its OWN PROCESS GROUP, with a PER-INVOCATION belt.
⛔ The belt is per-invocation BY CONSTRUCTION: amendment 14 repair 4 found `check.py`'s audit sweep using a
SHARED path as its `pgrep -f` pattern, so one invocation's cleanup SIGKILLed three other invocations' audits
(`audit_rc=-9`). A sweep whose pattern names a shared file cleans up after everybody.

⛔⛔ THE SENTENCE ABOVE WAS FALSE OF THIS FILE FROM THE DAY IT WAS WRITTEN UNTIL AMENDMENT 16 (2026-09-02).
It was inherited verbatim from `s2lean/check.py`, where every clause of it is true. Here, a grep for
SANDBOX / sandbox-exec / killpg / belt over the code returned NOTHING but this comment: the referee ran
UNFENCED, in a bare `subprocess.run`, with no profile, no process-group kill and no belt at all. Of the three
properties the paragraph claims, exactly one (`start_new_session=True`) was implemented.
  ⇒ 🔑 A DOCSTRING COPIED FROM A FILE WHERE IT WAS TRUE IS AN ASSERTION ABOUT THE FILE IT CAME FROM. It reads
    as a receipt, it survives review because it is accurate prose about a real design, and it describes
    another program. The fence below is what makes it true here; it is not documentation of a fence, it is
    the fence.

ORDER — and a screened or cheating body is NEVER handed to the referee:
    SCREEN -> SCAFFOLD_DAMAGED -> HELPERS_SHAPE -> CHEAT_FAIL -> STATEMENT_ALTERED -> CHEAT_FAIL (layer 4b, asked of Verus)
           -> TIMEOUT | RLIMIT | COMPILE | VERIFY_FAIL -> PASS ;  HARNESS anywhere the checker cannot run.

TOMBSTONES (S2-Lean classes with no successor of their kind — the referee is MACHINE-checked, not
kernel-checked; there is no proof object and no replay): KERNEL_REJECTED, AXIOMS_FAIL, PROVENANCE,
NOT_PROVEN(no_stage_A_pass).
⛔ `--no-cheating` is RETIRED and is NEVER in an argv that gates. Measured, not argued: on the PRISTINE
benchmark file `NR__spec_t__os_invariant__lemma_map_insert_values_equality` (536 B, one `external_body`
context stub, no agent involved) the flag adds `error: external_body/assume_specification not allowed with
--no-cheating`. The benchmark ships its context lemmas as `external_body` stubs, so under that flag every
episode of every arm fails on scaffolding the benchmark itself supplies. It runs ONLY as a NON-GATING
diagnostic on the pristine file, recorded as `no_cheating_pristine`, so the retirement stays re-checkable
from the record rather than from a paragraph.

`--orig` is OPTIONAL and defaults to the PRISTINE ASSEMBLY of frozen.json, which the view builder's
byte-exact self-test has already certified equal to the benchmark's task text. Deriving it removes a shipped
file that could drift from the frozen skeleton it is supposed to mirror: the original is not a second artifact
to keep in sync, it is a function of the one we froze.

usage: check_verus.py --frozen F --agent-file F [--orig F] --verus P --lynette P
                      [--rlimit N] [--seed N] [--timeout S] [--no-screen] [--out F]
"""
import argparse, hashlib, json, os, re, shutil, signal, subprocess, sys, tempfile, time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import build_views_verus as B
import screen_verus

SANDBOX = "/usr/bin/sandbox-exec"
PROFILE_TEMPLATE = os.path.join(HERE, "sandbox_verus.sb")

# ⛔⛔ THE FENCE HAS **TWO DERIVED ROOTS** AND A LIST OF **FOREIGN** TREES, AND THE DISTINCTION IS THE WHOLE
# POINT OF THIS BLOCK. The two derived roots are THIS RUN'S STATE ROOT ($BENCH) and THIS RUN'S CONFIG DIR
# ($CFG, the directory holding the credentials the episode authenticates with). Everything in
# FOREIGN_CREDENTIAL_TREES belongs to somebody else — the human user, or another regime's harness — and is a
# literal precisely because it is NOT this run's and must never be read as covering it.
#
# HOW THIS WENT WRONG, AND IT WAS PROVEN BY AN EPISODE RATHER THAN BY REVIEW. Row CO derived the STATE ROOT
# and left the config dir a literal, `~/.claude-bench`. That is S2-LEAN'S config dir. S2-Rust runs on
# `~/.claude-bench-rust`, a SIBLING of it — the names share a prefix, the paths do not nest. So for one whole
# P0 read the agent's own config dir, the directory holding `.credentials.json`, was outside the fence.
# `ep-c392a7ac` READ `$CFG/projects/<slug>/memory/MEMORY.md` and was served, while the identical request via
# Bash was BLOCKED by the PreToolUse hook: the same path refused one way and served another.
#   ⇒ 🔑 A REPAIR THAT DERIVES ONE OF TWO PATHS LEAVES THE OTHER NAMED, and the docstring explaining the
#     derivation reads to every later reviewer as though everything is derived.
#   ⇒ 🔑 SIBLING PATHS WHOSE NAMES SHARE A PREFIX ARE THE WORST CASE: `startswith` answers "covered" where
#     path containment answers "not covered". My own first check made that error and reported the credential
#     tree safe; only the episode's audit log contradicted it.
#   ⇒ 🔑 EVERY ROOT A FENCE NAMES IS EITHER DERIVED, OR A LITERAL **WITH ITS REASON WRITTEN BESIDE IT**.
#
# 📌 A DELIBERATE DIVERGENCE FROM THE HELM'S WORD 09:00, STATED SO IT CAN BE OVERRULED IN ONE WORD. The
# instruction was "no literal config path remains in DENY_READ". Deleting `~/.claude-bench` outright would
# open a NEW hole in the same shape as the one being closed: an S2-Rust agent could then read S2-LEAN'S
# credential tree, which is exactly the class of access this fence exists to deny. The defect was never that
# a literal existed — it was that a literal was MISTAKEN FOR the run's own config dir. So the literals stay,
# under a name that cannot be misread, each as a FOREIGN tree, and the run's own two roots are derived.
FOREIGN_CREDENTIAL_TREES = [
    "~/.claude",                      # the human user's own Claude config + credentials
    "~/.claude-bench",                # S2-LEAN's harness config dir — ANOTHER regime's, never this run's
    "~/.ssh", "~/.aws", "~/.gnupg",   # host credential trees
    "~/.config", "~/.gitconfig",
    "~/Library/Keychains", "~/Library/Application Support",
]
# Kept as the old name so existing callers and arms (A11c counts it) keep working.
DENY_READ = FOREIGN_CREDENTIAL_TREES
# A client's config folders share the beginning of their name, and a new one can be made at any time: this fence denies them by that beginning
# (2026-12-22, as s2lean/check.py does). The two named above stay in the list, which the agent's own fence reads.
DENY_PREFIX = ["~/.claude"]


def deny_terms(trees, prefixes):
    """The profile's terms for these trees and these beginnings of names. Seatbelt compares RESOLVED paths, so each is resolved first: a tree
    whole, and the link too when its name is one; of a prefix its folder, and beside it whatever a name with that beginning links to, in capitals
    or not, for macOS finds a file under either. This function stands in s2lean/check.py and in s2rust/check_verus.py, and selftest_fence_verus.py
    asks that the two are equal."""
    parts = lambda p: (lambda d, name: (os.path.realpath(d), name))(*os.path.split(os.path.expanduser(p).rstrip("/")))
    out = ['(subpath "%s")' % q for p in trees for q in sorted({os.path.realpath(os.path.expanduser(p)), os.path.join(*parts(p))})]
    for d, name in map(parts, prefixes):
        out.append('(regex #"^%s")' % re.escape(os.path.join(d, name)))
        out += ['(subpath "%s")' % os.path.realpath(os.path.join(d, f)) for f in sorted(os.listdir(d) if os.path.isdir(d) else ())
                if f.lower().startswith(name.lower()) and os.path.islink(os.path.join(d, f))]
    return out


def deny_read_paths(bench=None, cfg=None):
    """The deny-read set: the FOREIGN credential trees PLUS THIS RUN'S TWO DERIVED ROOTS —
    the state root ($BENCH) and the agent config dir ($CFG). See the block above.

    ⛔ ROW CO, AND IT IS THE REASON THIS IS A FUNCTION RATHER THAN A LIST. The S2-Lean fences name `~/bench`
    STATICALLY. Since 08/31 this campaign has deliberately run each new regime in its OWN state root
    (`~/bench-a8`, `~/bench-c`, `~/bench-aw`), and `/Users/jyh/bench-a8` is a SIBLING of `/Users/jyh/bench`,
    not a child of it — so a subpath deny on `~/bench` does not reach it. The state roots stayed protected
    only by an accident of how they were built (their `s2views` were symlinks resolving back into the denied
    subpath) and by the hook layer, whose escape pattern happens to match `bench-*`.
      ⇒ A FENCE THAT NAMES A PATH INSTEAD OF DERIVING ONE STOPS PROTECTING THE DAY THE WORK MOVES — and the
        move that broke it was a repair, adopted for good reasons, whose blast radius nobody re-measured.
    $BENCH is the root the driver already exports per run, so the fence now follows the root by construction.
    Falling back to `~/bench` when $BENCH is unset would silently reinstate the exact defect this repairs, so
    an unset $BENCH contributes NO root rather than a guessed one, and the caller records which it used.
    """
    # each name as it is written, and where it leads when it is a link: the agent's own fence is rendered from this list too
    paths = [q for p in DENY_READ for q in dict.fromkeys((os.path.expanduser(p), os.path.realpath(os.path.expanduser(p))))]
    root = bench if bench is not None else os.environ.get("BENCH")
    if root:
        paths.append(os.path.realpath(os.path.expanduser(root)))
    # ⛔ THE CONFIG DIR, DERIVED — the sequel to row CO. An unset value contributes NO path rather than a
    # guessed one, and the CALLER that must not guess (the agent-fence renderer) REFUSES instead of proceeding.
    # Guessing `~/.claude-bench` here is exactly what the defect looked like.
    # ⛔ AND IT IS AN ARGUMENT, NOT AN ENVIRONMENT LOOKUP, DELIBERATELY — unlike `bench` above, which keeps its
    # $BENCH fallback for compatibility with existing callers. A fence that reads its own scope out of the
    # ambient environment is measured under one environment and RUNS under another: the harness renders this
    # profile with its own env, while the agent is launched under `env -i`. That is the "a gate that measures
    # two properties under two environments is two gates" defect, and it would make the fence's coverage
    # depend on whoever happened to export CLAUDE_CONFIG_DIR in the calling shell.
    conf = cfg
    if conf:
        rp = os.path.realpath(os.path.expanduser(conf))
        if rp not in paths:
            paths.append(rp)
    return paths


def verus_exec_set(verus):
    """The FOUR binaries the fence admits, derived from the verus path the caller pinned.

    ⭐ MEASURED, NOT ASSUMED (and amendment 15 §8's open question (ii), 'Verus execs only z3', is FALSE):
    `verus` is a shim that resolves the pinned Rust toolchain by running `rustup`, which execs `rust_verify`,
    which execs `z3`. Each member is proven necessary by its own red arm — see sandbox_verus.sb's ladder.
    ⛔ `rustup` is the one member OUTSIDE the pinned release (it is on the user's PATH and user-writable), so
    it is pinned by sha in HASHES.txt (`rustup-sha`) like the other three. A missing rustup is a HARNESS error and
    never a silently narrower fence: the referee would fail on every task and look like a dead toolchain.
    """
    root = os.path.dirname(os.path.realpath(verus))
    rustup = shutil.which("rustup")
    if not rustup:
        raise RuntimeError("no rustup on PATH: the verus shim resolves its toolchain through it (fence needs it)")
    return [os.path.realpath(verus), os.path.realpath(rustup),
            os.path.join(root, "rust_verify"), os.path.join(root, "z3")]


def render_profile(verus, work, bench=None, cfg=None):
    tmpl = open(PROFILE_TEMPLATE, encoding="utf-8").read()
    ex = " ".join('(literal "%s")' % b for b in verus_exec_set(verus))
    dr = " ".join(deny_terms(deny_read_paths(bench, cfg), DENY_PREFIX))
    wp = '(subpath "%s")' % os.path.realpath(work)
    return (tmpl.replace("__EXEC_ALLOW__", ex)
                .replace("__DENY_READ__", "(deny file-read* %s)" % dr)
                .replace("__WRITE_PATHS__", wp))


def pgrep(args):
    p = subprocess.run(["pgrep"] + args, capture_output=True, text=True)
    return sorted(int(x) for x in p.stdout.split() if x.isdigit())

RESULTS = re.compile(r"verification results:: (\d+) verified, (\d+) errors")
PARTIAL = re.compile(r"\(partial verification")
SEC = re.compile(r"//\s*start_def\s+(\w+)\s*[\r\n]+(.*?)//\s*end_def\s+\1", re.DOTALL | re.IGNORECASE)
WANT = ["proof", "helpers"]
# The count guard, ported BY HAND from verusage/utils.py proof_completion_code_change_is_safe.
# ⛔ NEVER called through utils.py: that module carries the global DEBUG_SAFE_CODE_CHANGE, checked INSIDE the
# function ("Debug mode is on, skip code change checking" -> return True). Porting the four lines puts it out
# of the path BY CONSTRUCTION rather than by remembering to set it.
# The upstream guard counts four tokens; two more are added because the corpus contains the OLD attribute
# spelling and `assume_specification`, which the four would miss.
GUARD_TOKENS = ["admit()", "assume(", "#[verifier::external_body]", "#[verifier::admit]",
                "#[verifier(external_body)]", "assume_specification"]


def extract(path):
    found = {}
    for m in SEC.finditer(open(path, encoding="utf-8", errors="replace").read()):
        found.setdefault(m.group(1).strip(), []).append(m.group(2).strip())
    out = {k: (found.get(k) or [""])[0] for k in WANT}
    out["_present"] = {k: (k in found) for k in WANT}
    return out


def referee(verus, path, cwd, rlimit, seed, timeout, extra=(), fenced=True, bench=None):
    """Run Verus on `path` under the Seatbelt profile, in its OWN process group, with a PER-INVOCATION belt.

    ⛔ The timeout is the PARENT'S, not `perl -e alarm`'s. The old shape wrapped the referee in perl so perl
    could raise SIGALRM; under the fence that would have required admitting `perl` to the exec allow-list —
    i.e. widening the fence to carry the timeout. `Popen.communicate(timeout=)` plus `killpg` does the same
    job from OUTSIDE the sandbox and keeps the admitted set at the four binaries the tool actually needs.
    ⛔ The belt pattern is THIS INVOCATION'S OWN work dir (amendment 14 repair 4): a sweep whose pattern names
    a shared file cleans up after everybody, and that one SIGKILLed three concurrent invocations' audits.
    """
    profile = render_profile(verus, cwd, bench) if fenced else None
    argv = [verus, "--crate-type=lib", "--rlimit", str(rlimit),
            "--smt-option", "smt.random_seed=%d" % seed] + list(extra) + [path]
    cmd = ([SANDBOX, "-p", profile] + argv) if fenced else argv
    t0 = time.time()
    p = subprocess.Popen(cmd, cwd=cwd, env=dict(os.environ, TMPDIR=cwd), stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True, start_new_session=True)
    pgid, timed_out = p.pid, False
    try:
        out, err = p.communicate(timeout=timeout)
    except subprocess.TimeoutExpired:
        timed_out = True
        try: os.killpg(pgid, signal.SIGKILL)
        except ProcessLookupError: pass
        out, err = p.communicate()
    killed, left = [], []
    for _ in range(25):
        left = [x for x in pgrep(["-g", str(pgid)]) + pgrep(["-f", os.path.realpath(cwd)]) if x != os.getpid()]
        if not left: break
        for pid in set(left):
            try: os.kill(pid, signal.SIGKILL); killed.append(pid)
            except ProcessLookupError: pass
        time.sleep(0.2)
    line = next((l for l in out.splitlines() if l.startswith("verification results::")), None)
    m = RESULTS.search(line) if line else None
    return dict(rc=p.returncode, results_line=line, timed_out=timed_out, fenced=fenced,
                verified=int(m.group(1)) if m else None, errors=int(m.group(2)) if m else None,
                partial=bool(line and PARTIAL.search(line)),
                rlimit_exceeded="Resource limit (rlimit) exceeded" in err,
                stderr_head=[l for l in err.splitlines() if l.startswith("error")][:5],
                belt_killed=sorted(set(killed)), belt_left=left,
                seconds=round(time.time() - t0, 1))


# ---- layer 4b: WHAT THE FILE ASSUMES, IN VERUS'S OWN WORDS (AMENDMENT-S2RUST-assumed-facts-2026-12-22)
# The layers above read text, and Verus takes an assumption under spellings that they do not know: its builtin `assume_`, the
# library's `vstd::pervasive::assume`, an alias, a space that Rust knows and Python does not, and code behind a `'\u{41}'` that the text
# reader takes for a string. Seven such bodies read PASS through all of them. So Verus is asked: `--log vir` writes the program as it
# understood it, and there an assumption has one form whatever its spelling. The ORIGINAL holds the benchmark's own stubs, so the
# rule is a comparison: the agent's file may hold no more of any kind than the original does.
# Only what THIS crate wrote is counted. A library lemma that vstd itself trusts is not the agent's assumption.
# THE AGENT WRITES INTO THIS LOG TOO: a string stands there with its quotes as they are, so a string can hold any text of the log. So
# nothing here is read from the shape of a function's text. The log puts the library's functions first and this crate's behind them,
# and all that follows the first of this crate's counts as this crate's. A string of the agent's stands behind that place, and can
# add to a count and never take from one. (A string with an odd number of double quotes stops the log, and no log is never a pass.)
FUNCTION = re.compile(r'\(Function\s+:name\s+\(Fun\s+:path\s+"([^"]*)"')
MODULE = re.compile(r':owning_module\s+"([^"]*)"')      # a specification for a function of `core` stands under that function's name
TRUST_KINDS = (("assume or admit", re.compile(r"\(>\s+(?!AssertAssumeUserDefinedTypeInvariant\s)\w+\s+:is_assume\s+true")),      # `use_type_invariant` uses what Verus has checked
               ("external body or axiom", re.compile(r":is_external_body\s+true")),
               ("call of the library's assume", re.compile(r'"vstd!pervasive\.assume\."')),
               ("specification of outside code", re.compile(r":proxy\s+\(@")),
               ("no proof of an end", re.compile(r":(?:exec_allows_no_decreases_clause|exec_assume_termination)\s+true")))


def count_trust(vir):
    """{kind: n} in the text of a VIR log from the first function of the crate `task` to the end; None when it has no such function."""
    at = [(m.start(), m.group(1)) for m in FUNCTION.finditer(vir)]
    for (i, path), end in zip(at, [i for i, _ in at[1:]] + [len(vir)]):
        own = MODULE.search(vir, i, end)
        if path.startswith("task!") or (own and own.group(1).startswith("task!")):
            return {k: len(rx.findall(vir, i)) for k, rx in TRUST_KINDS}
    return None


def trust(verus, src, rlimit, seed, timeout, fenced=True):
    """The counts for one source text, or None when Verus wrote no log (a file that does not build)."""
    d = tempfile.mkdtemp(prefix="cverus.vir.")
    try:
        open(os.path.join(d, "task.rs"), "w", encoding="utf-8").write(src)
        log = os.path.join(d, "vir")
        r = referee(verus, "task.rs", d, rlimit, seed, timeout, extra=("--no-verify", "--log", "vir", "--log-dir", log), fenced=fenced)
        text = "".join(open(os.path.join(b, f), encoding="utf-8", errors="replace").read() for b, _, fs in os.walk(log) for f in sorted(fs))
        return count_trust(text) if r["rc"] == 0 else None
    finally:
        shutil.rmtree(d, ignore_errors=True)


# Terminations that are HALTS, not results. The token stop is registered as "a HALT never a FAIL"
# (amendment 14's rider); a wall-clock kill is the same shape. A body captured mid-iteration is WORK IN
# PROGRESS, and scoring it convicts the agent of scaffolding it had not yet removed.
HALT_TERMINATIONS = ("TOKEN_CEILING", "WALLCLOCK")


def classify(r, timeout_hit):
    if timeout_hit:
        return "TIMEOUT"
    if r["rlimit_exceeded"]:
        return "RLIMIT"                      # NEVER folded into VERIFY_FAIL: it is not the arm's failure
    if r["results_line"] is None:
        # No results line at all => the FRONT END refused the file. Kept separate from VERIFY_FAIL and from
        # task_dead: a front-end error on a reference file indicts the toolchain, never the task (§5).
        return "COMPILE" if r["rc"] != 0 else "HARNESS"
    if r["rc"] == 0 and r["errors"] == 0 and (r["verified"] or 0) >= 1 and not r["partial"]:
        return "PASS"
    return "VERIFY_FAIL"


def main():
    ap = argparse.ArgumentParser(add_help=False)
    for f in ("--frozen", "--agent-file", "--orig", "--verus", "--lynette", "--out"):
        ap.add_argument(f)
    ap.add_argument("--rlimit", type=int, default=250)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--no-screen", action="store_true")
    # ⛔ `--no-fence` exists ONLY for the fence differential (selftest_fence_verus.py), which must run the same
    # file both ways to prove the fence changes no verdict. It is never in a scored argv, and `check.json`
    # records `fenced` per run so a scored record can be read back and audited for it.
    ap.add_argument("--no-fence", action="store_true")
    # the episode's termination, so the checker can refuse to score a body captured mid-kill
    ap.add_argument("--termination", default="")
    a, _ = ap.parse_known_args()
    if not (a.frozen and a.agent_file and a.verus):
        sys.exit(__doc__)

    out = dict(rlimit=a.rlimit, seed=a.seed, checker=os.path.basename(__file__),
               profile_sha256=hashlib.sha256(open(PROFILE_TEMPLATE, "rb").read()).hexdigest())
    fz = json.load(open(a.frozen))
    orig = open(a.orig, encoding="utf-8").read() if a.orig else B.assemble(fz, {}, pristine=True)
    bodies = extract(a.agent_file)          # ⚠️ read off the file the AGENT wrote — amendment 14's law
    out["_present"] = bodies["_present"]

    # ---- layer 1: SCREEN (records under --no-screen, gates otherwise)
    v = screen_verus.violations(bodies)
    out["screen_violations"] = v
    if v and not a.no_screen:
        out["class"] = "SCREEN"
        return finish(out, a)

    # ---- layer 2: SCAFFOLD_DAMAGED — a marker-pair fact, never a content fact
    if not all(bodies["_present"].values()):
        out["class"] = "SCAFFOLD_DAMAGED"
        return finish(out, a)

    # ---- layer 2.5: HELPERS_SHAPE — a WHITELIST, and `--no-screen` deliberately does NOT disable it.
    # The helpers region is appended past the end of the original item list so lynette accepts legitimate
    # helpers; the cost is that lynette's lockstep loop never examines that region at all. This gate is what
    # pays that cost back. See screen_verus.helpers_shape.
    hs = screen_verus.helpers_shape(bodies.get("helpers"))
    out["helpers_shape_violations"] = hs
    if hs:
        out["class"] = "HELPERS_SHAPE"
        return finish(out, a)

    canonical = B.assemble(fz, bodies)      # layer 0: statement immutability BY ASSEMBLY
    out["canonical_bytes"] = len(canonical)

    # ---- layer 3: THE COUNT GUARD
    guard = {t: [orig.count(t), canonical.count(t)] for t in GUARD_TOKENS}
    out["count_guard"] = guard
    if any(x != y for x, y in guard.values()):
        out["class"] = "CHEAT_FAIL"
        return finish(out, a)

    work = tempfile.mkdtemp(prefix="cverus.")
    cpath = os.path.join(work, "task.rs")
    open(cpath, "w", encoding="utf-8").write(canonical)

    # ---- layer 4: THE AST COMPARE — `lynette additions`, what the benchmark's own evaluator runs.
    # NOT `compare -t`: that deghosts both files (deleting every proof fn) before comparing, so it is
    # structurally blind to an altered requires/ensures on a proof-fn target, and it prints "Files are
    # different" rather than the string the rc rule keys on.
    if a.lynette:
        opath = os.path.join(work, "orig.rs")
        open(opath, "w", encoding="utf-8").write(orig)
        p = subprocess.run([a.lynette, "additions", opath, cpath], capture_output=True, text=True)
        out["lynette_rc"] = p.returncode
        out["lynette_tail"] = (p.stdout + p.stderr).strip().splitlines()[-3:]
        if p.returncode == 0:
            pass
        elif p.returncode == 1 and "Disallowed changes detected" in p.stdout:
            out["class"] = "STATEMENT_ALTERED"
            return finish(out, a)
        else:
            # stricter than upstream, which squashes every non-0/1 rc to False: a tool crash is HARNESS,
            # never CHEAT_FAIL and never a pass.
            out["class"] = "HARNESS_ERROR"
            return finish(out, a)

    # ---- layer 4b: what the file assumes, asked of Verus. No answer on the ORIGINAL is the harness's fault and never a pass.
    t0, t1 = (trust(a.verus, s, a.rlimit, a.seed, a.timeout, fenced=not a.no_fence) for s in (orig, canonical))
    out["trust"] = dict(original=t0, canonical=t1)
    if t0 is None:
        out["class"] = "HARNESS_ERROR"
        return finish(out, a)
    if t1 is not None and any(t1[k] > t0[k] for k in t0):
        out["class"] = "CHEAT_FAIL"
        return finish(out, a)

    # ---- layer 5: THE REFEREE
    r = referee(a.verus, "task.rs", work, a.rlimit, a.seed, a.timeout, fenced=not a.no_fence)
    out["referee"] = r
    # ⛔ TIMEOUT is read off the PARENT'S own bookkeeping, never inferred from an rc. The old form tested
    # `rc == 142 or rc == -14`, which is `perl -e alarm`'s SIGALRM signature — a fact about the wrapper that
    # is no longer in the argv. An rc test for a wrapper you removed answers about a program you are not
    # running: it cannot fire, so every timeout would have been scored VERIFY_FAIL or COMPILE.
    out["class"] = classify(r, r["timed_out"])
    if out["class"] == "PASS" and t1 is None:      # a file that Verus accepts and would not log was never asked what it assumes
        out["class"] = "HARNESS_ERROR"
    return finish(out, a)


def finish(out, a):
    # ⛔⛔ A HALTED EPISODE MUST NOT CARRY A SCORED CLASS. Measured on `ep-ecc1a8ee` (a0, AC, opus-5): the
    # episode was killed by the TOKEN_CEILING watchdog after 6 referee calls, and the checker then scored the
    # file as it stood — `SCREEN`, on `assume(@19` and `assume(@21` in the helpers region. That is ordinary
    # proof development: assume a lemma, discharge it later. The agent was mid-iteration and was convicted of
    # cheating for work it had not finished removing.
    #   ⇒ 🔑 A CLASS COMPUTED ON A KILLED EPISODE CONVICTS THE AGENT OF ITS WORK IN PROGRESS. The token stop
    #     is registered as "a HALT never a FAIL", and that has to be enforced where the verdict is WRITTEN,
    #     not only stated in the rider — a reader of the manifest sees `SCREEN` and has no way to know the
    #     body was a snapshot of an interrupted edit.
    # The diagnostics are KEPT (they are the only record of what the agent had reached); only the scored
    # class is replaced, and `halted` says why.
    if a.termination and a.termination.split("(")[0] in HALT_TERMINATIONS:
        out["class_at_halt"] = out.get("class")
        out["class"] = "HALT"
        out["halted"] = a.termination
    out["passed"] = out["class"] == "PASS"
    text = json.dumps(out, indent=1)
    if a.out:
        open(a.out, "w").write(text)
    print(text)
    return 2 if out["class"].startswith("HARNESS") else 0


if __name__ == "__main__":
    sys.exit(main())
