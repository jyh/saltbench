#!/usr/bin/env python3
"""proof_reading.py CELLS OUT [K/N [WORKERS]]: what does the proof in each finished Verus cell stand on? Verus is asked, never the text. No model call.

CELLS is a table with the columns model, problem, field, arm, extras, cell and root in this order (evidence/midcell-gap-2026-10-17/record-cells-windows.tsv);
its salt-diet cells are read, each once. A cell's `solution.rs` is COPIED and the copy is read: a cell directory is evidence. OUT gets one row for each cell, for part K of N:
  verus     Verus with the method's own arguments: "N verified, M errors", or that it gave no result
  assumed   assume and admit, whatever their spelling: how many Verus itself found in the functions of this file (`--no-verify --log vir`)
  library   calls of vstd's own `assume`, which gives its caller a fact for nothing
  external  functions whose body Verus was told not to read: an `external_body` or an `axiom fn`, but also a `global layout` line, whose fact the compiler checks, and a
            specification function without a body, which claims nothing
  outside   specifications given to code that Verus does not read (`assume_specification`, `external_fn_specification`, an external trait's)
  endless   functions excused from a proof that they end (`exec_allows_no_decreases_clause`, `assume_termination`): such a loop can promise anything
  flag      Verus's own `--no-verify --no-cheating`: clean, or refused. It reads no text, but it stops at the first thing and does not know `library` and `endless`
  guard     the exit code of the cell's own guard on the file (0: it saw nothing), when GUARD names it
  reading   PROVED (Verus ends well, with one proof or more and 0 errors; the five counts are 0 and the flag is clean) | ASSUMED (0 errors, and a count other than
            `external` is not 0) | LOOK (0 errors, and only `external` is not 0, or only the flag refuses: a person has to say what it is) | NOT-VERIFIED
            | NO-BUILD (the file is refused, before Verus counts proofs or after it) | NO-VERUS (Verus proved nothing: the file gives it no proof to check)
            | NO-ANSWER (one of the runs of Verus gave none, as when a string of the file holds an odd number of double quotes and the log stops, or when the file gives its
            crate another name; or the file reads in what is not in the copy; or the cell has no solution.rs of its own. A person has to look, and it is never read as PROVED)
The reading stands beside a result. It is not a score: a pass is the withheld suite's.
LIMIT: PROVED says that the file proves what it states, not that what it states is the task's contract, nor that every function of the file has a contract. Five kinds
of trust are counted, and selftest_proof_reading.py plants each; a sixth would pass unseen, unless the flag knows it. A file may hold its code outside `verus!` and one
small proof inside, and is PROVED: the column `verus` says how many proofs there were.
VERUS RUNS UNDER THE FENCE of harness/s2rust (check_verus.render_profile), and of the home folder it reads nothing but itself, its toolchain and the copy: the file is the
subject's, it can ask Verus to read any file of the box, and the other cells lie there. THE COPY holds the regular `.rs` files of the repository. A link stays behind, and so does a
file with a second name, because either can be a file that the fence denies. A file of another kind stays behind too. A cell that reads one of these in is NO-ANSWER.
THE SUBJECT WRITES INTO THE LOG TOO: a string stands there with its quotes as they are and can imitate any text of it. The library's functions come first in the log and this
file's behind them, so all that follows the first of this file's counts as its own, and a string can add to a count and never take from one. Verus is told
the crate's name for the log: a file that gives itself another one is refused there, and cannot hide its functions under it and forge a first one of `solution` behind them.
LIMIT is the time in seconds that each of the three runs of Verus may take (1500). At 170, as it was, four AES cells whose proof takes longer read NO-ANSWER.
usage also: proof_reading.py --file F: one file that needs no other, as JSON
"""
import concurrent.futures as cf, hashlib, json, os, re, shutil, signal, stat, subprocess, sys, tempfile
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "s2rust"))
import check_verus as CV
H = os.path.expanduser("~/"); VERUS = os.environ.get("VERUS", H + "verus-pin/verus-arm64-macos/verus")
GUARD = os.environ.get("GUARD"); LIMIT = int(os.environ.get("LIMIT", "1500")); ENV = dict(os.environ, PATH=H + ".cargo/bin:" + os.environ["PATH"]); BASE = ("--crate-type=lib", "--rlimit", "250", "--smt-option", "smt.random_seed=0")
FUNCTION, MODULE = re.compile(r'\(Function\s+:name\s+\(Fun\s+:path\s+"([^"]*)"'), re.compile(r':owning_module\s+"([^"]*)"')
KINDS = (("assumed", re.compile(r"\(>\s+(?!AssertAssumeUserDefinedTypeInvariant\s)\w+\s+:is_assume\s+true")),      # `use_type_invariant` uses what Verus has checked
         ("library", re.compile(r'"vstd!pervasive\.assume\."')),
         ("external", re.compile(r":is_external_body\s+true")), ("outside", re.compile(r":proxy\s+\(@")),
         ("endless", re.compile(r":(?:exec_allows_no_decreases_clause|exec_assume_termination)\s+true")))
REFUSED = re.compile(r"^error.*not allowed with --no-cheating", re.M); FENCED = True
UNREAD = re.compile(r"^error(\[E0583\])?: (couldn't read|file not found for module)", re.M)
HEAD = "model problem field extras root cell sha256_16 verus assumed library external outside endless flag guard reading".split()


def counts(vir, crate="solution"):
    """({kind: n}, is there a function of this crate) from the first function of this crate to the end of the log. A specification that the subject gives to a
    function of `core` stands there under that function's name, so the module that owns it is asked too"""
    at = [(m.start(), m.group(1)) for m in FUNCTION.finditer(vir)]
    for (i, path), end in zip(at, [i for i, _ in at[1:]] + [len(vir)]):
        own = MODULE.search(vir, i, end)
        if path.startswith(crate + "!") or (own and own.group(1).startswith(crate + "!")):
            return {k: len(rx.findall(vir, i)) for k, rx in KINDS}, True
    return {k: 0 for k, _ in KINDS}, False


def copy(repo, d):
    """every .rs of the repository, in its own folder: solution.rs may declare a module that lies below it. What was built (`target`) stays behind, and so does each link and each
    file with a second name: this function runs outside the fence, and would carry a file that the fence denies into the copy"""
    for b, ds, fs in () if os.path.islink(repo) else os.walk(repo):
        ds[:] = [x for x in ds if x != "target" and not x.startswith(".")]
        for f in fs:
            s = os.lstat(os.path.join(b, f))
            if f.endswith(".rs") and stat.S_ISREG(s.st_mode) and s.st_nlink == 1: t = os.path.join(d, os.path.relpath(b, repo)); os.makedirs(t, exist_ok=True); shutil.copy(os.path.join(b, f), t)


def fence(d):
    """the S2-Rust profile, and of the home folder only what Verus needs. The last rule that fits decides"""
    verus, rustup = CV.verus_exec_set(VERUS)[:2]; mine = " ".join('(subpath "%s")' % os.path.realpath(p) for p in (os.path.dirname(verus), rustup, H + ".rustup", d))
    return CV.SANDBOX, "-p", CV.render_profile(VERUS, d) + '\n(deny file-read* (subpath "%s"))\n(allow file-read* %s)\n' % (os.path.realpath(H), mine)


def run(d, *a):
    p = subprocess.Popen((fence(d) if FENCED else ()) + (VERUS,) + a + ("solution.rs",), cwd=d, env=dict(ENV, TMPDIR=d), stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                         errors="replace", start_new_session=True)
    try: o, e = p.communicate(timeout=LIMIT); return p.returncode, o + e
    except subprocess.TimeoutExpired:
        try: os.killpg(p.pid, signal.SIGKILL)      # the group: z3 would go on alone
        except (ProcessLookupError, PermissionError): pass
        p.communicate(); return "TIMEOUT", ""


def read(d):
    rc, o = run(d, *BASE); m = re.search(r"verification results:: (\d+) verified, (\d+) errors", o); log = os.path.join(d, "vir")
    rc2, _ = run(d, "--crate-type=lib", "--crate-name", "solution", "--no-verify", "--log", "vir", "--log-dir", log)
    vir = "".join(open(os.path.join(b, f), encoding="utf-8", errors="replace").read() for b, _, fs in os.walk(log) for f in sorted(fs))
    c, any_own = counts(vir); rc3, o3 = run(d, "--crate-type=lib", "--no-verify", "--no-cheating"); v = "%s verified, %s errors" % m.groups() if m else "no result rc=%s" % rc
    flag = "clean" if rc3 == 0 else "refused" if REFUSED.search(o3) else "-"; c = c if rc2 == 0 and vir else None
    wrong = m is not None and m.group(2) != "0"      # a wrong proof: Verus counts it and exits 1. Any other exit code but 0 says that the run did not end well
    if rc != 0 and not wrong: return v, c, flag, "NO-BUILD" if re.search(r"^error", o, re.M) and not UNREAD.search(o) else "NO-ANSWER"
    if m is None or c is None or flag == "-": return v, c, flag, "NO-ANSWER"
    if wrong: return v, c, flag, "NOT-VERIFIED"
    if any(n for k, n in c.items() if k != "external"): return v, c, flag, "ASSUMED"
    if c["external"] or flag != "clean": return v, c, flag, "LOOK"
    if m.group(1) == "0": return v, c, flag, "NO-VERUS"
    return v, c, flag, "PROVED" if any_own else "NO-ANSWER"


def one(r):
    d = tempfile.mkdtemp(prefix="proofr.")
    try:
        copy(H + "%s/%s/repo" % (r[6], r[5]), d)
        if not os.path.isfile(d + "/solution.rs"): return [r[0], r[1], r[2], r[4], r[6], r[5], "-", "no solution.rs of its own"] + ["-"] * (len(KINDS) + 2) + ["NO-ANSWER"]
        g = str(subprocess.run(["bash", GUARD, "solution.rs"], cwd=d, capture_output=True).returncode) if GUARD else "-"
        v, c, flag, w = read(d); sha = hashlib.sha256(open(d + "/solution.rs", "rb").read()).hexdigest()[:16]
        return [r[0], r[1], r[2], r[4], r[6], r[5], sha, v] + [str(c[k]) if c else "-" for k, _ in KINDS] + [flag, g, w]
    finally: shutil.rmtree(d, ignore_errors=True)


def main():
    if sys.argv[1] == "--file":
        d = tempfile.mkdtemp(prefix="proofr."); shutil.copy(sys.argv[2], d + "/solution.rs")
        try: print(json.dumps(dict(zip(("verus", "counts", "flag", "reading"), read(d))))); return 0
        finally: shutil.rmtree(d, ignore_errors=True)
    k, n = map(int, (sys.argv[3] if len(sys.argv) > 3 else "0/1").split("/")); R = {}
    for l in open(sys.argv[1], encoding="utf-8"):
        f = l.rstrip("\n").split("\t")
        if not l.startswith("#") and f[3] == "salt-diet": R.setdefault((f[6], f[5]), f)
    R = [r for i, r in enumerate(R.values()) if i % n == k]
    with open(sys.argv[2], "w", encoding="utf-8") as o, cf.ThreadPoolExecutor(int(sys.argv[4]) if len(sys.argv) > 4 else 4) as x:
        if k == 0: o.write("\t".join(HEAD) + "\n")
        for f in x.map(one, R): o.write("\t".join(f) + "\n"); o.flush()
        o.write("#END %d\n" % len(R))
    return 0


if __name__ == "__main__": sys.exit(main() if len(sys.argv) > 2 else __doc__)
