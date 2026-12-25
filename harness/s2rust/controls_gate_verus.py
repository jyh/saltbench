#!/usr/bin/env python3
"""controls_gate_verus.py — the CHECKER-CONTROLS gate for S2-Rust, read by CONTENT.

⛔ THE DEFECT IT EXISTS TO PREVENT IS NOT HYPOTHETICAL — it was measured live on 2026-09-01 on the S2-Lean
side. The driver gated every scored episode on ONE BOOLEAN (`controls_pass`), and the landed record certified
`screen.py = aa2c9376…` while the screen that would actually score the run was `cc591ca6…`. **The gate was
green against a checker that no longer existed.** ⇒ A GATE THAT READS A SUMMARY CANNOT TELL A RESULT FROM A
MEMORY OF ONE. The cure is to read the CONTENT, in the place the work will happen.

⚖️ THIS IS A PORT, NOT AN EDIT. `s2lean/controls_gate.py` is untouched: amendment 11 §13's stage-C dispatch is
still inside its 09/02 window and must run against the harness frozen at `15cfdc2`. Making that file
substrate-parametric would have been the tidier engineering and the wrong call — SPEND COMPARABILITY ONLY
WHEN A RUN NEEDS IT.

WHAT IT VERIFIES — every clause a refusal, and a refusal is a RESULT:
  1. `controls_pass` is true, `n_ok == n`, and n is the number of rows, no control twice: the summary must agree with itself.
  2. EVERY file that a verdict rests on is in `checker_sha256` with the sha of the LIVE file. This is the clause that catches a record
     certifying a checker that has since changed. The files are DERIVED from the live code (checker_files), not from the record: a
     record that names one of them alone is no record of the checker.
  3. The TOOLCHAIN pins in the record, measured at the binaries that the controls ran on, match the LIVE `HASHES.txt`. ⛔ NEW ON THIS
     SUBSTRATE AND NOT IN THE S2-LEAN GATE: on S2-Lean the referee is a toolchain the harness does not carry; here the referee IS a
     pinned binary and its rlimit and seed are part of the verdict. A controls record taken at a different rlimit certifies nothing
     about this run, and no sha of a .py file would notice. And the table itself is the one that lay there when the controls ran, by its digest: before a run
     HASHES.txt is made again and THEN the controls run again (the amendment of the assumed facts), so a record from before the table is refused.
  4. Every control of the LIVE kit (selftest_check_verus.py: its tables RED, GREEN and OTHER, read and not run) is present, is `ok`,
     was asked for the class that the kit asks for today, and has a class that fits. A row that is none of the kit's is a refusal.
  5. The record is inside a clock (`--max-age-h=H`, default off), and never from the future.
  6. The results block is non-empty and every row carries a class — `controls_pass: true` over ZERO rows is
     the failure mode a boolean cannot express.

2026-12-22: nothing wrote this record and nothing called this gate, and it looked for HASHES.txt in s2rust/, where the table has not been since
amendment 16: it would have refused every record. The kit writes the record now (--record=), with make_record below, and the launcher asks for it.

usage: controls_gate_verus.py <controls.json> <harness s2rust dir> [--max-age-h=H] [--quiet]
       controls_gate_verus.py --selftest
exit 0 PASS · 3 REFUSE · 2 bad args
"""
import ast, datetime, hashlib, json, os, re, shlex, shutil, subprocess, sys, tempfile

PIN_KEYS = ["verus-sha", "rust_verify-sha", "z3-sha", "vstd-sha", "lynette-sha", "verus-rlimit", "verus-seed"]
KIT, CHECKER = "selftest_check_verus.py", "check_verus.py"


def sha_f(p):
    try:
        return hashlib.sha256(open(p, "rb").read()).hexdigest()
    except OSError:
        return None


def checker_files(hdir):
    """The files of this folder that a verdict rests on: the kit, the checker, what they import from here, and each file here that one of them
    names in a string of its own (the fence's text). None when the kit or the checker is not there."""
    here = {f for f in os.listdir(hdir) if os.path.isfile(os.path.join(hdir, f))}
    if not {KIT, CHECKER} <= here:
        return None
    todo, seen = [KIT, CHECKER], set()
    while todo:
        f = todo.pop()
        if f in seen:
            continue
        seen.add(f)
        if not f.endswith(".py"):
            continue
        for n in ast.walk(ast.parse(open(os.path.join(hdir, f), encoding="utf-8").read())):
            names = [a.name.split(".")[0] + ".py" for a in n.names] if isinstance(n, ast.Import) else \
                    [n.module.split(".")[0] + ".py"] if isinstance(n, ast.ImportFrom) and n.module else \
                    [n.value] if isinstance(n, ast.Constant) and isinstance(n.value, str) else []
            todo += [x for x in names if x in here]
    return sorted(seen)


def name_of(kind, extra):
    return "P_" + kind + "".join(x.replace("-", "_").replace("__", "_") for x in extra)


def required(hdir):
    """{control: the class that it is asked for} from the live kit's tables. OTHER holds the arms that have no fixture of their own, each with what it must give."""
    out = {}
    for n in ast.parse(open(os.path.join(hdir, KIT), encoding="utf-8").read()).body:
        if isinstance(n, ast.Assign) and getattr(n.targets[0], "id", None) in ("RED", "GREEN", "OTHER"):
            for r in ast.literal_eval(n.value):
                out[r[0] if len(r) == 2 else name_of(r[1], r[2])] = r[-1]
    return out


def fits(cls, expect):
    """NOT_SCREEN: the checker let the body through and Verus judged it. The three classes that say so are named, so that a class for
    "no answer" (HARNESS, HARNESS_ERROR, TIMEOUT, HALT) and one for another refusal (CHEAT_FAIL) is none of them, today's or a new one"""
    if expect == "NOT_SCREEN":
        return cls in ("PASS", "VERIFY_FAIL", "COMPILE")
    return cls == expect


def state(hdir):
    """what the controls rest on, by content: the checker's files, and the table that lies beside them"""
    return dict({f: sha_f(os.path.join(hdir, f)) for f in checker_files(hdir)}, **{"HASHES.txt": sha_f(os.path.join(hdir, os.pardir, "HASHES.txt"))})


def write_record(path, rows, hdir, verus, lynette, limits, before):
    """The kit's last act: the record at `path`, whole or not at all. `limits`: the pairs of rlimit and seed that the arms ran under, as the checker reported
    them. `before`: state() from before the first arm. A ValueError when no record can be made; then there is none."""
    if len(limits) != 1:
        raise ValueError("no record: the arms ran under %d pairs of rlimit and seed" % len(limits))
    if before != state(hdir):
        raise ValueError("no record: a file of the checker, or HASHES.txt, changed while the arms ran")
    rec = make_record(rows, hdir, verus, lynette, *limits[0])
    with open(path + ".part", "w", encoding="utf-8") as f:
        json.dump(rec, f, indent=1); f.write("\n")
    os.replace(path + ".part", path)
    return rec


def make_record(rows, hdir, verus, lynette, rlimit, seed):
    """What the kit writes. The toolchain is measured at the files that it ran, never copied from HASHES.txt. A ValueError when the arms that ran
    are not the ones that the tables name: such a record would say that the kit is green, and the kit is not whole."""
    asked, ran = sorted(required(hdir)), sorted(str(r["name"]) for r in rows)
    if ran != asked:
        raise ValueError("no record: %d arms ran, and they are not the ones that the tables name (%d): %s" % (len(ran), len(asked), sorted(set(ran) ^ set(asked))[:6]))
    root = os.path.dirname(os.path.realpath(verus)); n_ok = sum(1 for r in rows if r["ok"] is True)
    tool = {"verus-sha": sha_f(verus), "rust_verify-sha": sha_f(os.path.join(root, "rust_verify")), "z3-sha": sha_f(os.path.join(root, "z3")),
            "vstd-sha": sha_f(os.path.join(root, "libvstd.rlib")), "lynette-sha": sha_f(lynette), "verus-rlimit": str(rlimit), "verus-seed": str(seed)}
    return dict(controls_pass=bool(rows) and n_ok == len(rows), n=len(rows), n_ok=n_ok, toolchain=tool, results=rows,
                generated=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                table_sha256=state(hdir)["HASHES.txt"], checker_sha256={f: sha_f(os.path.join(hdir, f)) for f in checker_files(hdir)})


def read_pins(hdir):
    """The toolchain pins, read from the ONE merged table.

    ⛔ `HASHES-S2RUST.txt` is RETIRED (amendment 16): its pins were merged into `HASHES.txt` at the VeruSAGE
    stage-0 regime boundary and the standalone file is gone. Keeping both would have been a checksum defined
    twice — the generator and the verifier must be the same CODE, not the same idea — and this gate is
    precisely the verifier, so it reads what `hashes.sh` now writes.
    📌 The keys read here (`verus-sha`, `z3-sha`, …) are toolchain pins and were NEVER namespaced, so the
    merge did not move them; only the S2-Rust FILE keys gained an `s2rust/` prefix, to avoid colliding with
    `base.md` and `rt.template`, which exist in both halves with different values.
    """
    p = os.path.join(hdir, os.pardir, "HASHES.txt")
    out = {}
    try:
        for line in open(p):
            parts = line.split()
            if len(parts) >= 2 and not line.startswith("#"):
                out[parts[0]] = parts[1]
    except OSError:
        return None
    return out


def gate(cj, hdir, max_age_h=None):
    """(does it pass, the refusals, the notes). Whatever stops the reading is a refusal too: the caller asks for an answer, not for a traceback."""
    try:
        d = json.load(open(cj, encoding="utf-8"))
    except Exception as e:
        return False, ["cannot read %s: %s" % (cj, e)], []
    try:
        return judge(d, hdir, max_age_h)
    except Exception as e:
        return False, ["%s cannot be read through against %s: %s: %s" % (cj, hdir, type(e).__name__, e)], []


def judge(d, hdir, max_age_h):
    ref, note = [], []
    rows = [r for r in d.get("results") or [] if isinstance(r, dict)]
    files = checker_files(hdir)
    if files is None:
        return False, ["%s or %s is not in %s: this is no harness" % (KIT, CHECKER, hdir)], []

    # 1 — the summary must agree with itself
    if d.get("controls_pass") is not True:
        ref.append("controls_pass is not true (%r)" % d.get("controls_pass"))
    n, n_ok = d.get("n"), d.get("n_ok")
    if n is None or n_ok is None:
        ref.append("n / n_ok absent — the record does not say how many controls ran")
    elif not n_ok == n == len(d.get("results") or []):
        ref.append("n_ok %s, n %s and %d rows disagree" % (n_ok, n, len(d.get("results") or [])))

    # 6 — a record over zero rows is not a pass
    if not rows:
        ref.append("the results block is EMPTY — controls_pass over zero rows is not a result")
    if len(rows) != len(d.get("results") or []):
        ref.append("a row in the results is not a control's")
    for r in rows:
        if not str(r.get("class") or "").strip():
            ref.append("control %r carries no class" % r.get("name"))

    # 2 — the checker files, by content, in the place the run will happen
    cs = d.get("checker_sha256") or {}
    if not cs:
        ref.append("checker_sha256 absent — the record does not say WHICH checker produced it")
    for fn in sorted(set(files) | set(cs)):
        want, got = cs.get(fn), sha_f(os.path.join(hdir, fn))
        if want is None:
            ref.append("checker file %s is part of the live checker and not in the record" % fn)
        elif got is None:
            ref.append("checker file %s named in the record is MISSING from %s" % (fn, hdir))
        elif got != want:
            ref.append("checker DRIFT %s: record %s… live %s…" % (fn, str(want)[:12], got[:12]))
        else:
            note.append("checker %s matches (%s…)" % (fn, got[:12]))

    # 3 — the toolchain pins, which on this substrate are part of the verdict
    live = read_pins(hdir)
    rec = d.get("toolchain") or {}
    if live is None:
        ref.append("no HASHES.txt beside %s — cannot verify the toolchain pins" % hdir)
    elif d.get("table_sha256") != state(hdir)["HASHES.txt"]:
        ref.append("the controls did not run with this HASHES.txt: record %s… live %s…; make the record again" % (str(d.get("table_sha256"))[:12], state(hdir)["HASHES.txt"][:12]))
    if live is None:
        pass
    elif not rec:
        ref.append("the record carries no `toolchain` block — a controls record taken at a different "
                   "rlimit/seed/binary certifies nothing about this run")
    else:
        for k in PIN_KEYS:
            if rec.get(k) is None:
                ref.append("toolchain pin %s absent from the record" % k)
            elif k not in live:
                ref.append("toolchain pin %s absent from HASHES.txt" % k)
            elif str(rec[k]) != str(live[k]):
                ref.append("toolchain DRIFT %s: record %r live %r" % (k, rec[k], live[k]))
            else:
                note.append("pin %s matches (%s)" % (k, str(live[k])[:12]))

    # 4 — the live kit's controls, by name, each with the class that the kit asks for today
    by = {}
    for r in rows:
        if r.get("name") in by:
            ref.append("control %s stands twice in the record" % r.get("name"))
        by[r.get("name")] = r
    want = required(hdir)
    if not want:
        ref.append("the kit names no control")
    for name in sorted(set(by) - set(want), key=str):
        ref.append("control %s is none of the kit's" % name)
    for name, exp in sorted(want.items()):
        r = by.get(name)
        if r is None:
            ref.append("required control %s is ABSENT" % name)
            continue
        if r.get("ok") is not True:
            ref.append("required control %s is not ok" % name)
        if r.get("expect_class") != exp:
            ref.append("control %s was asked for %r, the kit asks for %r" % (name, r.get("expect_class"), exp))
        elif not fits(r.get("class"), exp):
            ref.append("control %s class %r does not fit %r" % (name, r.get("class"), exp))

    # 5 — the clock: the record says when it was made, and how long ago that is stands in the notes; a limit only where the caller asks for one
    ts = d.get("generated")
    try:
        t = datetime.datetime.fromisoformat(ts.replace("Z", "+00:00"))
        age = (datetime.datetime.now(datetime.timezone.utc) - t).total_seconds() / 3600
    except Exception as e:
        ref.append("the record has no date that can be read: %r (%s)" % (ts, e))
    else:
        if max_age_h is not None and age > max_age_h:
            ref.append("record is %.1f h old, limit %g h" % (age, max_age_h))
        elif age < -0.1:      # limit or none; it is made on one box and read on another: six minutes for their clocks
            ref.append("record is of %.1f h in the future" % -age)
        else:
            note.append("made %s, %.1f h ago%s" % (ts, age, "" if max_age_h is None else ", within %g h" % max_age_h))
    return (not ref), ref, note


# ---------------------------------------------------------------- selftest
FIXTURE = {"selftest_check_verus.py": '''import controls_gate_verus as G
RED = [("a", "pristine", [], "VERIFY_FAIL"), ("b", "assume", [], "SCREEN"), ("c", "assume", ["--no-screen"], "CHEAT_FAIL")]
GREEN = [("d", "clean", [], "PASS"), ("e", "green_x", [], "NOT_SCREEN")]
OTHER = [("S_halt", "DONE=SCREEN")]
''', "check_verus.py": '''"""names other.md in passing"""
import json, screen_verus
PROFILE = "sandbox_verus.sb"
def f():
    from deep import x
''', "screen_verus.py": "# live screen\\n", "deep.py": "x = 1\\n", "sandbox_verus.sb": "(version 1)\\n", "controls_gate_verus.py": "# stands for this file\\n", "other.md": "no part of the checker\\n"}
CLASSES = {"P_pristine": "VERIFY_FAIL", "P_assume": "SCREEN", "P_assume_no_screen": "CHEAT_FAIL", "P_clean": "PASS", "P_green_x": "VERIFY_FAIL", "S_halt": "DONE=SCREEN"}


def fake_kit(d, moves):
    """the real kit in a copy of the harness, on a made-up task, with a Verus and a lynette that only fail: (the record, what its arms are asked for, the exit code, the screen).
    With `moves`, that lynette, which the checker runs before any Verus and without the fence, writes into a file of the checker"""
    here = os.path.dirname(os.path.abspath(__file__)); h = os.path.join(d, "harness", "s2rust"); v = os.path.join(d, "views"); os.makedirs(h)
    for f in os.listdir(here):
        if os.path.isfile(os.path.join(here, f)): shutil.copy(os.path.join(here, f), h)
    shutil.copy(os.path.join(here, os.pardir, "HASHES.txt"), os.path.join(d, "harness"))
    # two things of the copy are its own, and the record has to say them: the checker's limit, and what one arm is asked for (it cannot give that)
    for f, a, b in ((CHECKER, '"--rlimit", type=int, default=250', '"--rlimit", type=int, default=251'), (KIT, '("S_proj", "rc 2")', '("S_proj", "rc 7")')):
        s = open(os.path.join(h, f), encoding="utf-8").read(); assert s.count(a) == 1, (f, a); open(os.path.join(h, f), "w", encoding="utf-8").write(s.replace(a, b))
    marks = "// start_def %s\n// end_def %s\n"; prefix, head = "use vstd::prelude::*;\nverus!{\n", "proof fn f() ensures true {"
    fz = dict(task_id="t", project="NR", target_function="f", prefix=prefix, enclosing_head=head, proof_interior_original="\n    ", suffix_head="}\n", suffix_tail="}\nfn main() {}\n", interior_literal=repr("\n    "), enclosed_in_impl=False)
    for p, t in (("views/t/task.rs", prefix + head + "\n" + marks % (("proof",) * 2) + "}\n" + marks % (("helpers",) * 2) + "}\nfn main() {}\n"), ("views/t/frozen.json", json.dumps(fz)), ("gt/t.json", json.dumps(dict(proof="\n    assert(true);\n", helpers="")))):
        os.makedirs(os.path.dirname(os.path.join(v, p)), exist_ok=True); open(os.path.join(v, p), "w").write(t)
    for f, t in (("lynette", "echo '# moved' >> %s\n" % shlex.quote(os.path.join(h, "rustspan.py")) if moves else ""), ("verus", ""), ("rust_verify", ""), ("z3", ""), ("libvstd.rlib", ""), ("rustup", "")):
        open(os.path.join(d, f), "w").write("#!/bin/bash\n# %s\n" % f + t + "exit 1\n"); os.chmod(os.path.join(d, f), 0o755)
    rec = os.path.join(d, "rec.json"); open(rec, "w").write("{}")
    r = subprocess.run([sys.executable, "-B", os.path.join(h, KIT), v, os.path.join(d, "verus"), os.path.join(d, "lynette"), "--task=t", "--record=" + rec], capture_output=True, text=True, timeout=300,
                       env=dict(HOME=d, TMPDIR=d, PATH=d + ":/usr/bin:/bin:/usr/sbin:/sbin"))      # nothing of the caller's: the checker looks for rustup on the PATH
    q = json.load(open(rec)) if os.path.exists(rec) else None
    return q, required(h), r.returncode, r.stdout + r.stderr[-600:]


def selftest():
    """DIFFERENTIAL, red-first. The old one-line predicate must EXIT 0 on the very records this gate REFUSES —
    otherwise the gate is not demonstrably stronger than what it replaces, only longer. The honest record is made by make_record itself, on a
    made-up harness laid out as the real one is; the last arms ask the real harness that this file stands in."""
    root = tempfile.mkdtemp(prefix="cgv."); hdir = os.path.join(root, "harness", "s2rust"); tool = os.path.join(root, "verus")
    os.makedirs(hdir); os.makedirs(tool)
    for d, fs in ((hdir, FIXTURE), (tool, dict.fromkeys(("verus", "rust_verify", "z3", "libvstd.rlib", "lynette"), ""))):
        for f, t in fs.items():
            with open(os.path.join(d, f), "w") as h:
                h.write(t.replace("\\n", "\n") or f)
    t = lambda f: sha_f(os.path.join(tool, f))
    good_pins = {"verus-sha": t("verus"), "rust_verify-sha": t("rust_verify"), "z3-sha": t("z3"), "vstd-sha": t("libvstd.rlib"), "lynette-sha": t("lynette"), "verus-rlimit": "250", "verus-seed": "0"}
    table = lambda pins: open(os.path.join(root, "harness", "HASHES.txt"), "w").write("# made for the test\n" + "".join("%s %s\n" % x for x in pins.items()))
    table(good_pins); want = required(hdir)
    base = make_record([dict(name=k, ok=True, expect_class=want[k], **{"class": c}) for k, c in CLASSES.items()], hdir, os.path.join(tool, "verus"), os.path.join(tool, "lynette"), 250, 0)

    def old_predicate(p):          # the one-line gate this replaces
        d = json.load(open(p)); return 0 if isinstance(d, dict) and d.get("controls_pass") else 1

    def edit(f):
        d = json.loads(json.dumps(base)); f(d); return d

    def r(d, name):
        return next(x for x in d["results"] if x["name"] == name)

    def drop(d, name):
        d["results"] = [x for x in d["results"] if x["name"] != name]; d["n"] = d["n_ok"] = len(d["results"])
    cases = [("a fresh, honest record", base, None),
        ("CHECKER DRIFT (the live 09/01 defect)", edit(lambda d: d["checker_sha256"].update({"check_verus.py": "0" * 64})), "checker DRIFT check_verus.py"),
        ("a record that leaves the screen out", edit(lambda d: d["checker_sha256"].pop("screen_verus.py")), "checker file screen_verus.py is part"),
        ("... or a module imported inside a function", edit(lambda d: d["checker_sha256"].pop("deep.py")), "checker file deep.py is part"),
        ("... or the fence's text", edit(lambda d: d["checker_sha256"].pop("sandbox_verus.sb")), "checker file sandbox_verus.sb is part"),
        ("... or the kit itself", edit(lambda d: d["checker_sha256"].pop(KIT)), "checker file selftest_check_verus.py is part"),
        ("a file that the harness does not have", edit(lambda d: d["checker_sha256"].update({"gone.py": "0" * 64})), "gone.py named in the record is MISSING"),
        ("controls taken at a DIFFERENT RLIMIT", edit(lambda d: d["toolchain"].update({"verus-rlimit": "10"})), "toolchain DRIFT verus-rlimit"),
        ("controls taken against a DIFFERENT VERUS BINARY", edit(lambda d: d["toolchain"].update({"verus-sha": "ZZZ"})), "toolchain DRIFT verus-sha"),
        ("... a different rust_verify behind the same verus", edit(lambda d: d["toolchain"].update({"rust_verify-sha": "ZZZ"})), "toolchain DRIFT rust_verify-sha"),
        ("a binary that was not there to be measured", edit(lambda d: d["toolchain"].update({"z3-sha": None})), "toolchain pin z3-sha absent"),
        ("no toolchain block at all", edit(lambda d: d.pop("toolchain")), "no `toolchain` block"),
        ("controls_pass TRUE over ZERO rows", edit(lambda d: d.update(results=[], n=0, n_ok=0)), "EMPTY"),
        ("controls_pass is a word", edit(lambda d: d.update(controls_pass="yes")), "controls_pass is not true"),
        ("one control was not ok", edit(lambda d: d.update(n_ok=5)), "disagree"),
        ("more controls counted than there are rows", edit(lambda d: d.update(n=7, n_ok=7)), "disagree"),
        ("no count at all", edit(lambda d: [d.pop("n"), d.pop("n_ok")]), "n / n_ok absent"),
        ("a control returned the WRONG class", edit(lambda d: r(d, "P_assume").update({"class": "PASS"})), "'PASS' does not fit 'SCREEN'"),
        ("... and the record says it was asked for that", edit(lambda d: r(d, "P_assume").update({"class": "PASS", "expect_class": "PASS"})), "the kit asks for 'SCREEN'"),
        ("NOT_SCREEN, and the checker gave no answer", edit(lambda d: r(d, "P_green_x").update({"class": "\u2039checker produced no JSON\u203a"})), "does not fit 'NOT_SCREEN'"),
        ("NOT_SCREEN, and the harness broke", edit(lambda d: r(d, "P_green_x").update({"class": "HARNESS_ERROR"})), "does not fit 'NOT_SCREEN'"),
        ("NOT_SCREEN, and Verus gave no result line", edit(lambda d: r(d, "P_green_x").update({"class": "HARNESS"})), "does not fit 'NOT_SCREEN'"),
        ("NOT_SCREEN, and the time was over", edit(lambda d: r(d, "P_green_x").update({"class": "TIMEOUT"})), "does not fit 'NOT_SCREEN'"),
        ("NOT_SCREEN, and it was taken for a cheat", edit(lambda d: r(d, "P_green_x").update({"class": "CHEAT_FAIL"})), "does not fit 'NOT_SCREEN'"),
        ("NOT_SCREEN, and it was SCREEN", edit(lambda d: r(d, "P_green_x").update({"class": "SCREEN"})), "does not fit 'NOT_SCREEN'"),
        ("a row without a class", edit(lambda d: r(d, "S_halt").update({"class": ""})), "carries no class"),
        ("... with a class of blanks", edit(lambda d: r(d, "S_halt").update({"class": "  "})), "carries no class"),
        ("a row that is no row", edit(lambda d: [d["results"].append(None), d.update(n=7, n_ok=7)]), "is not a control's"),
        ("a row that the kit does not know, and it failed", edit(lambda d: [d["results"].append({"name": "P_other", "ok": False, "class": "PASS"}), d.update(n=7, n_ok=7)]), "P_other is none of the kit's"),
        ("the pins are a list", edit(lambda d: d.update(toolchain=[["verus-sha", 1]])), "cannot be read through"),
        ("the files are a list", edit(lambda d: d.update(checker_sha256=["check_verus.py"])), "cannot be read through"),
        ("a control's name is a list", edit(lambda d: r(d, "S_halt").update(name=["S_halt"])), "cannot be read through"),
        ("the record is a list", [base], "cannot be read through"),
        ("a row that is not ok under a green summary", edit(lambda d: r(d, "S_halt").update(ok=False)), "S_halt is not ok"),
        ("a control of the kit is ABSENT", edit(lambda d: drop(d, "P_assume_no_screen")), "P_assume_no_screen is ABSENT"),
        ("an arm without a fixture is ABSENT", edit(lambda d: drop(d, "S_halt")), "S_halt is ABSENT"),
        ("an arm without a fixture gave another answer", edit(lambda d: r(d, "S_halt").update({"class": "DONE=PASS"})), "'DONE=PASS' does not fit 'DONE=SCREEN'"),
        ("a record from before the table was made again", edit(lambda d: d.update(table_sha256="0" * 64)), "did not run with this HASHES.txt"),
        ("... or one that names no table", edit(lambda d: d.pop("table_sha256")), "did not run with this HASHES.txt"),
        ("a record without a date", edit(lambda d: d.pop("generated")), "no date that can be read"),
        ("a control stands twice", edit(lambda d: [d["results"].append(dict(r(d, "P_clean"))), d.update(n=7, n_ok=7)]), "stands twice"),
        ("the record never says WHICH checker ran", edit(lambda d: d.pop("checker_sha256")), "checker_sha256 absent")]
    bad = 0; differential = 0

    def say(ok, name, got):
        nonlocal bad
        bad += not ok; print("%-4s %-52s %s" % ("ok" if ok else "FAIL", name, got))
    for i, (name, doc, words) in enumerate(cases):
        p = os.path.join(root, "c%d.json" % i)
        with open(p, "w") as h:
            json.dump(doc, h)
        ok, ref, _ = gate(p, hdir); old = old_predicate(p); differential += words is not None and old == 0
        # each case has ONE defect, so it is refused for its own reason and for no other; without its own clause it would pass
        own = ok if words is None else not ok and any(words in x for x in ref)
        say(own, name, ("PASS" if ok else "REFUSE") + ("   <- old gate would have PASSED this" if words and old == 0 else "") + ("" if own else "   %s" % ref[:3]))
    p = os.path.join(root, "c0.json"); n = len(cases)
    one = lambda name, ok, got: say(ok, name, got)
    for name, pins, words in (("a pin is not in HASHES.txt", {k: v for k, v in good_pins.items() if k != "lynette-sha"}, "lynette-sha absent from HASHES.txt"),):
        table(pins); ok, ref, _ = gate(p, hdir); one(name, not ok and any(words in x for x in ref), ref[:1]); n += 1
    os.rename(os.path.join(root, "harness", "HASHES.txt"), os.path.join(hdir, "HASHES.txt"))
    ok, ref, _ = gate(p, hdir); one("the table in s2rust/, where nothing writes it", not ok and any("no HASHES.txt beside" in x for x in ref), ref[:1]); n += 1
    os.rename(os.path.join(hdir, "HASHES.txt"), os.path.join(root, "harness", "HASHES.txt")); table(good_pins)
    ok, ref, _ = gate(os.path.join(root, "none.json"), hdir); one("no record at all", not ok and "cannot read" in ref[0], ref[:1]); n += 1
    ok, ref, _ = gate(p, tool); one("a folder that is no harness", not ok and "no harness" in ref[0], ref[:1]); n += 1
    old = edit(lambda d: d.update(generated="2026-01-01T00:00:00+00:00")); q = old_file = os.path.join(root, "old.json"); json.dump(old, open(q, "w"))
    one("the clock: an old record, and the fresh one", not gate(q, hdir, 24)[0] and gate(p, hdir, 24)[0] and gate(q, hdir)[0], ""); n += 1
    ahead = os.path.join(root, "ahead.json"); json.dump(edit(lambda d: d.update(generated="2099-01-01T00:00:00+00:00")), open(ahead, "w"))
    got = [gate(q, hdir, 0)[1][:1], gate(ahead, hdir, 24)[1][:1], gate(ahead, hdir)[1][:1]]
    one("the clock: no hour allowed, and a record of the future", "limit 0 h" in str(got[0]) and "in the future" in str(got[1]) and "in the future" in str(got[2]), got); n += 1
    ok, ref, _ = gate(p, os.path.join(root, "nowhere")); one("a harness that is not there", not ok and "cannot be read through" in ref[0], ref[:1]); n += 1
    red = make_record([dict(x, ok=x["name"] != "P_clean") for x in base["results"]], hdir, os.path.join(tool, "verus"), os.path.join(tool, "lynette"), 250, 0)
    one("a record of a kit with one red arm says so", (red["controls_pass"], red["n"], red["n_ok"]) == (False, 6, 5), (red["controls_pass"], red["n"], red["n_ok"])); n += 1

    def made(rows):
        try:
            return make_record(rows, hdir, os.path.join(tool, "verus"), os.path.join(tool, "lynette"), 250, 0) and "a record"
        except ValueError as e:
            return str(e)
    got = [made(x) for x in ([], base["results"][1:], base["results"] + base["results"][:1])]
    one("a kit that did not run, one arm short, one arm twice: no record", all("not the ones that the tables name" in x for x in got), got); n += 1
    # the kit's last act, with each thing that must stop it
    out = os.path.join(root, "written.json"); now = state(hdir)

    def wrote(limits, before):
        for x in (out, out + ".part"):
            if os.path.exists(x): os.unlink(x)
        try:
            write_record(out, base["results"], hdir, os.path.join(tool, "verus"), os.path.join(tool, "lynette"), limits, before)
        except ValueError as e:
            return str(e) + (", and one is there" if os.path.exists(out) else "")
        return "PASS" if gate(out, hdir)[0] and not os.path.exists(out + ".part") else "a record that the gate refuses, or half of one"
    got = [wrote(*x) for x in ((["250 0".split()], now), ([], now), ([[250, 0], [250, 1]], now), ([[250, 0]], dict(now, **{"deep.py": "0" * 64})), ([[250, 0]], dict(now, **{"HASHES.txt": "0" * 64})))]
    one("the record is written when nothing moved, and only then", got[0] == "PASS" and "under 0 pairs" in got[1] and "under 2 pairs" in got[2] and all(x.endswith("changed while the arms ran") for x in got[3:]), got); n += 1
    ok, _, notes = gate(old_file, hdir); one("the notes say when an old record was made", ok and any(re.match(r"made 2026-01-01T00:00:00\+00:00, [0-9]{4,}\.[0-9] h ago", x) for x in notes), notes[-1:]); n += 1
    # the command, as the launcher calls it: the exit code is what is read
    run = lambda *a: subprocess.run([sys.executable, "-B", os.path.abspath(__file__), *a], capture_output=True, text=True)
    rcs = [run(p, hdir).returncode, run(os.path.join(root, "c1.json"), hdir).returncode, run(p).returncode, run(p, hdir, "--require=P_clean").returncode, run(p, hdir, "--max-age-h=soon").returncode, run(old_file, hdir, "--max-age-h=0").returncode, run(old_file, hdir).returncode]
    one("the command: pass, refuse, an argument short, unknown, an hour's limit of none", rcs == [0, 3, 2, 2, 2, 3, 0], rcs); n += 1
    q = [run(x, hdir, "--quiet").stdout.split("\n") for x in (p, os.path.join(root, "c1.json"))]
    one("--quiet: no line for a clause that holds, each refusal", q[0] == ["CONTROLS GATE: PASS", ""] and [x[:7] for x in q[1]] == ["REFUSE:", "CONTROL", ""], q); n += 1
    # the kit's own hand on the record, no Verus asked: it stops at the views, which are not there
    kit, rec = os.path.join(os.path.dirname(os.path.abspath(__file__)), KIT), os.path.join(root, "rec.json")
    for name, more, stays in (("a kit that ends early leaves no record", ["--record=" + rec], False), ("an option that the kit does not know runs nothing", ["--records=" + rec], True), ("... nor a record without a name", ["--record="], True)):
        shutil.copy(p, rec)
        q = subprocess.run([sys.executable, "-B", kit, os.path.join(root, "no-views"), os.path.join(tool, "verus"), os.path.join(tool, "lynette"), *more], capture_output=True, text=True)
        one(name, q.returncode != 0 and os.path.exists(rec) == stays and ("usage:" in q.stderr) == stays, "rc %d, a record is %s" % (q.returncode, "there" if os.path.exists(rec) else "gone")); n += 1
    # the kit from its first arm to its record, with a toolchain that answers nothing: most arms fail, and the record has to say which. No Verus runs
    for name, moves in (("the kit's record says of each arm what the arm gave", False), ("a checker that changes while the kit runs: no record, the old one is gone", True)):
        k = os.path.join(root, "it's k%d" % moves); q, asks, rc, shown = fake_kit(k, moves); rows = q and q["results"]
        if moves:
            good = q is None and rc == 1 and "changed while the arms ran" in shown
        else:
            by = {x["name"]: x for x in rows or []}; seen = [x[:4] for x in shown.split("\n") if re.match(r"(ok  |FAIL) .*expect=", x)]
            good = rc == 1 and sorted(by) == sorted(asks) and all(x["expect_class"] == asks[k] and (x["ok"] is True) <= fits(x["class"], asks[k]) for k, x in by.items()) \
                and seen.count("FAIL") == sum(x["ok"] is not True for x in rows) and [by[k]["ok"] for k in ("P_clean", "S_proj", "S_projects_too")] == [False, False, True] \
                and by["S_proj"]["class"] == "rc 2" and q["controls_pass"] is False and q["n_ok"] == seen.count("ok  ") and q["toolchain"]["verus-rlimit"] == "251" \
                and [q["toolchain"][f + "-sha"] for f in ("verus", "rust_verify", "z3", "vstd", "lynette")] == [sha_f(os.path.join(k, f)) for f in ("verus", "rust_verify", "z3", "libvstd.rlib", "lynette")]
        one(name, good, "rc %d, %s" % (rc, "no record" if rows is None else "%d arms, %d of them ok" % (len(rows), q["n_ok"]))); n += 1
    # the harness that this file stands in; its names are written here by hand
    here = os.path.dirname(os.path.abspath(__file__)); files, asked, live = checker_files(here), required(here), read_pins(here)
    one("the real checker's files", files == ["build_views_verus.py", "check_verus.py", "controls_gate_verus.py", "rustspan.py", "sandbox_verus.sb", "screen_verus.py", "selftest_check_verus.py"], files); n += 1
    some = {"P_clean": "PASS", "P_pristine": "VERIFY_FAIL", "P_assume": "SCREEN", "P_assume_no_screen": "CHEAT_FAIL", "P_axiomfn_no_screen": "HELPERS_SHAPE", "P_nomarker": "SCAFFOLD_DAMAGED", "P_t_quote": "HARNESS_ERROR", "P_green_bcast": "NOT_SCREEN", "S_halt": "DONE=SCREEN TOKEN_CEILING=HALT (was SCREEN)", "S_no_log_rc0": "HARNESS_ERROR", "S_type_invariant_and_assume": "1", "S_only_empty": "rc 1"}
    one("the real kit's controls, twelve of them by hand", all(asked.get(k) == v for k, v in some.items()) and len(asked) >= 49, "%d named" % len(asked)); n += 1
    one("the real table has every pin", live is not None and all(k in live for k in PIN_KEYS), live and [live.get(k, "ABSENT")[:8] for k in PIN_KEYS]); n += 1
    print("\ncontrols_gate_verus selftest: %d arms, %d failed" % (n, bad))
    print("DIFFERENTIAL: %d of the %d refused records EXIT 0 under the one-line predicate this replaces." % (differential, len(cases) - 1))
    shutil.rmtree(root, ignore_errors=True)
    return 1 if bad else 0


def main():
    if sys.argv[1:] == ["--selftest"]:
        return selftest()
    args = [a for a in sys.argv[1:] if not a.startswith("--")]; age = None; quiet = False
    for a in sys.argv[1:]:
        if a == "--quiet":
            quiet = True
        elif re.fullmatch(r"--max-age-h=[0-9]+(\.[0-9]+)?", a):
            age = float(a.split("=", 1)[1])
        elif a.startswith("--"):
            args = []
    if len(args) != 2:
        print(__doc__, file=sys.stderr); return 2
    ok, ref, note = gate(args[0], args[1], age)
    if not quiet:
        for n in note:
            print("   ok  " + n)
    for r in ref:
        print("REFUSE: " + r)
    print("CONTROLS GATE: %s" % ("PASS" if ok else "REFUSE"))
    return 0 if ok else 3


if __name__ == "__main__":
    sys.exit(main())
