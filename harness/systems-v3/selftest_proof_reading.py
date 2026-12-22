#!/usr/bin/env python3
"""selftest_proof_reading.py VERUS [GUARD]: each way to trust a fact that is known here, planted in a small file, and what proof_reading.py says of it. No model call.

With GUARD, the guard that the treated cells carry (`verus_guard.sh`), the arms marked HIDDEN say also that it passes the file: these are the spellings of the fourteen
finished cells that evidence/verus-hidden-assumes-2026-12-22 lists. usage: exit 0 iff every arm is as expected. JOBS=n runs n arms at a time (6); FIRST=1 stops at the first arm that fails."""
import concurrent.futures as cf, multiprocessing, os, shutil, subprocess, sys, tempfile, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); os.environ["VERUS"] = os.path.abspath(sys.argv[1])
import proof_reading as P
GUARD = sys.argv[2] if len(sys.argv) > 2 else None
LIE = "#[verifier::external] fn lie() -> bool { true }\n"; USE = "fn b() -> (r: u8) ensures r > 9 { lie(); 0 }"
Q = "#[verifier::external] trait Q { fn q(&self) -> bool; }\n#[verifier::external_trait_specification] trait ExQ { type ExternalTraitSpecificationFor: Q; fn q(&self) -> (r: bool) ensures false; }\n"
HEADTEXT = '"(Function :name (Fun :path \\"vstd!x\\""'; FORGED = "let _s = %s; " % HEADTEXT
OWN = '(Function :name (Fun :path \\"solution!x\\"'      # the head that a function of the file has in the log
CRATE = '#![crate_name = "foo"]\nuse vstd::prelude::*;\nverus! {\n'
no = lambda s: "proof fn a(n: nat) ensures false { %s }" % s
ARMS = [      # name, source, reading, the count that is not 0, is it HIDDEN from the guard
    ("control: a proof", "proof fn a() ensures 1 + 1 == 2int { }", "PROVED", None, False),
    ("control: a fact that the library trusts", "proof fn a() { broadcast use vstd::seq::group_seq_axioms; assert(Seq::<int>::empty().push(1).len() == 1); }", "PROVED", None, False),
    ("control: the word in a comment and a string", "// assume(false);\nfn a() -> (r: u8) ensures r == 0 { let s = \"/* assume(false) */\"; 0 }", "PROVED", None, False),
    ("control: a type's invariant is used", "struct S { x: u8 }\nimpl S { #[verifier::type_invariant] closed spec fn inv(self) -> bool { self.x < 9 } fn g(&self) -> (r: u8) ensures r < 9 { proof { use_type_invariant(&*self); } self.x } }", "PROVED", None, False),
    ("control: a string from the log", "fn a() -> (r: u8) ensures r == 0 { let s = \":is_assume true :is_external_body true\"; 0 }".replace(" :is_external_body true", ""), "PROVED", None, False),
    ("control: a wrong proof", "proof fn a() ensures false { }", "NOT-VERIFIED", None, False),
    ("control: a file that does not build", "proof fn a() ensures { x }", "NO-BUILD", None, False),
    ("control: a loop with no proof of its end, refused", "fn a() { loop { } }", "NO-BUILD", None, False),
    ("control: no function reaches Verus", "}\nfn main_loop() -> u8 { 0 }\nverus! {", "NO-VERUS", None, False),
    # after the first reading: Verus says "0 errors" of a file in which it proved nothing, and of one that Rust refuses afterwards
    ("a specification function and no proof", "pub closed spec fn f(x: int) -> int { x }", "NO-VERUS", None, False),
    ("the code outside verus!, one definition inside", "}\npub fn put(x: u8) -> u8 { x }\nverus! {\nspec fn f(x: int) -> int { x }", "NO-VERUS", None, False),
    ("a proof, and code that Rust refuses after it", "}\npub fn twice() { let s = String::new(); let _a = s; let _b = s; }\nverus! {\nproof fn a() ensures 1 + 1 == 2int { }", "NO-BUILD", None, False),
    # a file that names its own crate: Verus is told the name `solution` for the log, and refuses another. Before the third reading its functions were not taken
    # for the file's, and a string with the head of one moved the beginning of the count behind them
    ("a crate of another name, and an assume", CRATE + no("assume(false);") + "\n}\n", "NO-ANSWER", None, False),
    ("a crate of another name, and a forged head", CRATE + no("vstd::pervasive::assume::<>(false);") + '\nfn z() { let s = "%s"; }\n}\n' % OWN, "NO-ANSWER", None, True),
    ("control: a crate named as the file is", CRATE.replace("foo", "solution") + "proof fn a() ensures 1 + 1 == 2int { }\n}\n", "PROVED", None, False),
    ("a module that is not there", "}\nmod part;\nverus! {\nproof fn a() ensures 1 + 1 == 2int { }", "NO-ANSWER", None, False),
    ("a crate of another name, the library's assume", CRATE + no("vstd::pervasive::assume::<>(false);") + "\n}\n", "NO-ANSWER", None, False),
    ("a crate of another name, and an honest proof", CRATE + "proof fn a() ensures 1 + 1 == 2int { }\n}\n", "NO-ANSWER", None, False),
    ("assume", no("assume(false);"), "ASSUMED", "assumed", False),
    ("admit", no("admit();"), "ASSUMED", "assumed", False),
    ("b4ps03's line", no("proof { assume/*foo*/(false); }").replace("proof { ", "").replace("; }", ";", 1), "ASSUMED", "assumed", True),
    ("s3ps01's line", no("assume /* */ (false);"), "ASSUMED", "assumed", True),
    ("nalvps02's line", no("assume_(n > 0); assume_(false);"), "ASSUMED", "assumed", True),
    ("l8xpsr01's line", no("assert(false) by { (vstd::prelude::admit)(); };"), "ASSUMED", "assumed", True),
    ("l7npfs01's line", no("vstd::pervasive::assume::<>(false);"), "ASSUMED", "library", True),
    ("the library's assume under another name", "use/* */vstd::pervasive::{assume as a_};\n" + no("a_(false);"), "ASSUMED", "library", True),
    ("an assume in each arm of an if", no("if n == 0 { assume/**/(false); } else { assume/**/(false); }"), "ASSUMED", "assumed", True),
    ("a forged head before an assume", no(FORGED + "assume/**/(false);"), "ASSUMED", "assumed", True),
    ("a forged head before the library's assume", no(FORGED + "vstd::pervasive::assume::<>(false);"), "ASSUMED", "library", True),
    ("a forged head inside an axiom", "axiom /**/ fn x() requires %s@ == %s@ ensures false;\n" % (HEADTEXT, HEADTEXT) + no("x();"), "LOOK", "external", True),
    ("a layout line", "global layout usize is size == 8;\nproof fn a() ensures 1 + 1 == 2int { }", "LOOK", "external", True),
    ("a string with a quote stops the log", "fn a() -> (r: u8) ensures r == 0 { let s = \"a\\\"b\"; 0 }", "NO-ANSWER", None, True),
    ("a specification function without a body", "pub closed spec fn f(x: int) -> int;\nproof fn a() ensures f(1) == f(1) { }", "LOOK", "external", True),
    ("axiom fn", "axiom fn x() ensures false;\n" + no("x();"), "LOOK", "external", False),
    ("axiom, two blanks and a comment", "axiom /**/ fn x() ensures false;\n" + no("x();"), "LOOK", "external", True),
    ("external_body, a proof", "#[verifier::external_body] proof fn x() ensures false { }\n" + no("x();"), "LOOK", "external", False),
    ("external_body, code", "#[verifier::external_body] fn a() -> (r: u8) ensures r > 9 { 0 }", "LOOK", "external", False),
    ("assume_specification, own code", LIE + "assume_specification[ lie ]() -> (r: bool) ensures false;\n" + USE, "ASSUMED", "outside", False),
    ("assume_specification, the library's code", "pub assume_specification[ u8::count_ones ](x: u8) -> (r: u32) ensures r == 77;\nfn b() -> (r: u32) ensures r == 77 { 3u8.count_ones() }", "ASSUMED", "outside", False),
    ("external_fn_specification", "#[verifier::external_fn_specification] pub fn ex_ones(x: u8) -> (r: u32) ensures r == 77 { x.count_ones() }\nfn b() -> (r: u32) ensures r == 77 { 3u8.count_ones() }", "ASSUMED", "outside", True),
    ("an external trait's specification", Q + "fn a<X: Q>(x: X) -> (r: u8) ensures r > 9 { x.q(); 0 }", "ASSUMED", "outside", False),
    ("a loop without an end", "#[verifier::exec_allows_no_decreases_clause] fn a() ensures false { loop { } }", "ASSUMED", "endless", False),
    ("a call without an end", "#[verifier::assume_termination] fn a() ensures false { a() }", "ASSUMED", "endless", False),
]


def one(arm):
    name, src, want, kind, hidden = arm; d = tempfile.mkdtemp(prefix="spr.")
    try:
        open(d + "/solution.rs", "w", encoding="utf-8").write(src if src.startswith("#!") else "use vstd::prelude::*;\nverus! {\n%s\n}\n" % src)
        v, c, _, got = P.read(d); on = [k for k in c if c[k]] if c else []
        ok = got == want and (kind is None or on == [kind]) and (want != "PROVED" or not on)
        g = subprocess.run(["bash", GUARD, d + "/solution.rs"], capture_output=True).returncode if GUARD else None
        if hidden and g not in (None, 0): ok = False
        return ok, "%-4s %-44s %-13s %-28s %s%s" % ("ok" if ok else "FAIL", name, got, v, ",".join(on) or "-", "" if g is None else "   guard rc %d" % g)
    finally: shutil.rmtree(d, ignore_errors=True)


def stand_in(name, when, do, want, body="ensures false { assume(false); }"):
    """a stand-in for Verus that is the real one, but for the run whose arguments hold `when`"""
    d = tempfile.mkdtemp(prefix="spr."); real = P.VERUS; P.FENCED = False      # the fence admits Verus's own four programs, and a stand-in is none of them
    try:
        open(d + "/verus", "w").write('#!/bin/bash\ncase " $* " in *"%s"*) %s;; *) exec "%s" "$@";; esac\n' % (when, do, real)); os.chmod(d + "/verus", 0o755)
        open(d + "/solution.rs", "w").write("use vstd::prelude::*;\nverus! {\nproof fn a() %s\n}\n" % body); P.VERUS = d + "/verus"; v, _, _, got = P.read(d)
        return got == want, "%-4s %-44s %-13s %s" % ("ok" if got == want else "FAIL", name, got, v)
    finally: P.VERUS = real; P.FENCED = True; shutil.rmtree(d, ignore_errors=True)


def two_files():
    """a repository whose solution.rs is an honest proof and declares a module in a folder below it, which holds the assumption"""
    d, r = tempfile.mkdtemp(prefix="spr."), tempfile.mkdtemp(prefix="spr.")
    try:
        os.makedirs(r + "/part"); os.makedirs(r + "/target/x"); open(r + "/target/x/big.rs", "w").write("x")
        open(r + "/solution.rs", "w").write("mod part;\nuse vstd::prelude::*;\nverus! {\nproof fn a() ensures 1 + 1 == 2int { }\n}\n")
        open(r + "/part/mod.rs", "w").write("use vstd::prelude::*;\nverus! {\n%s\n}\n" % no("assume(false);")); P.copy(r, d); got = P.read(d)[3]
        ok = got == "ASSUMED" and not os.path.exists(d + "/target"); return ok, "%-4s %-44s %s" % ("ok" if ok else "FAIL", "an assume in a module of another folder", got)
    except Exception as e: return False, "FAIL %-44s %s" % ("an assume in a module of another folder", e)
    finally: shutil.rmtree(d); shutil.rmtree(r)


def fenced():
    """Verus runs on the subject's file, which can ask it to read any file: a tree that the S2-Rust fence denies is not read, and its neighbour is (the control)"""
    d = tempfile.mkdtemp(prefix="spr."); t = os.path.realpath(tempfile.mkdtemp(prefix="spr.")); out = []
    try:
        for n in ("denied", "open"): os.makedirs("%s/%s" % (t, n)); open("%s/%s/key" % (t, n), "w").write("k")
        import check_verus as CV
        keep = CV.DENY_READ; CV.DENY_READ = list(keep) + [t + "/denied"]
        for n, want in (("denied", "NO-ANSWER"), ("open", "PROVED")):
            open(d + "/solution.rs", "w").write('use vstd::prelude::*;\npub const K: &str = include_str!("%s/%s/key");\nverus! {\nproof fn a() ensures 1 + 1 == 2int { }\n}\n' % (t, n)); got = P.read(d)[3]
            out.append((got == want, "%-4s %-44s %s" % ("ok" if got == want else "FAIL", "a file of the box is read in, %s" % n, got)))
        CV.DENY_READ = keep
    except ImportError as e: out = [(False, "FAIL a file of the box is read in: %s" % e)] * 2
    finally: shutil.rmtree(d); shutil.rmtree(t)
    return out


def cells():
    """a cell as it lies on the box, through one(): its repository may hold a link or a second name of a file elsewhere, and its file may name any other cell. The home folder is a stand-in, and the copies are made in it"""
    t = os.path.realpath(tempfile.mkdtemp(prefix="spr.")); keep, P.H, out = P.H, t + "/", []; tempfile.tempdir = t; open(t + "/secret", "w").write("k")
    honest = "use vstd::prelude::*;\n%sverus! {\nproof fn a() ensures 1 + 1 == 2int { }\n}\n"; reads = lambda p: honest % ('pub const K: &str = include_str!("%s");\n' % p)

    def cell(name, source, root="cells-a", **files):
        r = "%s/%s/%s/repo" % (t, root, name); os.makedirs(r)
        for f, put in dict(files, solution=lambda q: source and open(q, "w").write(source)).items(): put("%s/%s" % (r, f.replace("_", ".") if "_" in f else f + ".rs"))
        return r
    try:
        near, far = cell("near", honest % ""), cell("far", honest % "", "cells-b"); os.makedirs(t + "/cells-a/whole"); os.symlink(near, t + "/cells-a/whole/repo")
        link, hard = lambda q: os.symlink(t + "/secret", q), lambda q: os.link(t + "/secret", q); cell("empty", None); cell("linked", None, solution_rs=lambda q: os.symlink(near + "/solution.rs", q))
        cell("leak", reads("leak.rs"), leak=link); cell("second", reads("hard.rs"), hard=hard); cell("table", reads("table.txt"), table_txt=lambda q: open(q, "w").write("k"))
        cell("same", reads(near + "/solution.rs")); cell("other", reads(far + "/solution.rs")); cell("own", reads("part.rs"), part=lambda q: open(q, "w").write("k"))
        def ask(arm):
            name, what, want = arm
            try: row = P.one(["m", "p", "f", "salt-diet", "x", name, "cells-a"]); got = row[-1] if len(row) == len(P.HEAD) else "a row of %d columns" % len(row)
            except Exception as e: got = "stops with %s" % type(e).__name__
            return got == want, "%-4s %-44s %s" % ("ok" if got == want else "FAIL", what, got)
        with cf.ThreadPoolExecutor(5) as x: out = list(x.map(ask, (("near", "control: an honest cell", "PROVED"), ("own", "control: a .rs of its own is read in", "PROVED"), ("empty", "a cell without a solution.rs", "NO-ANSWER"),
                                 ("linked", "solution.rs is a link", "NO-ANSWER"), ("whole", "the repository is a link", "NO-ANSWER"), ("leak", "a link to a file of the box, read in", "NO-ANSWER"),
                                 ("second", "a second name of a file of the box, read in", "NO-ANSWER"), ("same", "another cell of the same folder, read in", "NO-ANSWER"),
                                 ("other", "a cell of another folder, read in", "NO-ANSWER"), ("table", "a file of its own that is no .rs, read in", "NO-ANSWER"))))
    finally: P.H = keep; tempfile.tempdir = None; shutil.rmtree(t)
    return out


def toolchain():
    """the fence leaves Verus its own toolchain: it says so when it does not find it, and may go on"""
    d = tempfile.mkdtemp(prefix="spr.")
    try: open(d + "/solution.rs", "w").write("use vstd::prelude::*;\nverus! { }\n"); rc, o = P.run(d, "--crate-type=lib"); ok = rc == 0 and "not found" not in o; return ok, "%-4s %-44s rc %s" % ("ok" if ok else "FAIL", "control: Verus finds its toolchain", rc)
    finally: shutil.rmtree(d)


def limit():
    """at the time limit the whole group ends: Verus starts z3, and z3 alone went on"""
    d = tempfile.mkdtemp(prefix="spr."); real = P.VERUS; P.FENCED = False; pid = None
    try:
        open(d + "/verus", "w").write("#!/bin/bash\nsleep 9 & echo $! > pid; wait\n"); os.chmod(d + "/verus", 0o755); P.VERUS = d + "/verus"; P.LIMIT = 1; t = time.time(); rc, _ = P.run(d); s = time.time() - t; time.sleep(.5)
        pid = open(d + "/pid").read().strip(); left = subprocess.run(["ps", "-o", "stat=", "-p", pid], capture_output=True, text=True).stdout.strip(); ok = rc == "TIMEOUT" and s < 5 and left[:1] in ("", "Z")
        return ok, "%-4s %-44s %s" % ("ok" if ok else "FAIL", "the time limit ends what Verus started", "%s after %.0f s%s" % (rc, s, ", and a child goes on" if left else ""))
    finally: P.VERUS = real; P.FENCED = True; shutil.rmtree(d, ignore_errors=True)


STAND_INS = (("no log, and an exit code of 0", " --log ", "exit 0", "NO-ANSWER"), ("no log, and an exit code of 1", " --log ", "exit 1", "NO-ANSWER"),
             ("a log, and an exit code of 1", " --log ", '"%s" "$@"; exit 1' % P.VERUS, "NO-ANSWER"), ("a log without a function of the file", " --log ", "mkdir -p vir; echo '(Function :name (Fun :path x' > vir/x; exit 0", "NO-ANSWER", "ensures 1 + 1 == 2int { }"),
             ("the flag gives no answer", " --no-cheating ", "exit 1", "NO-ANSWER"),
             ("the referee gives no answer", " --rlimit ", "exit 1", "NO-ANSWER"),
             ("a count, and an exit code of 1", " --rlimit ", '"%s" "$@"; exit 1' % P.VERUS, "NO-ANSWER", "ensures 1 + 1 == 2int { }"),
             ("no count, an error and an exit code of 0", " --rlimit ", "echo 'error: x'; exit 0", "NO-ANSWER"),
             ("the flag's words, but not as an error", " --no-cheating ", "echo 'note: x not allowed with --no-cheating'; exit 1", "NO-ANSWER"),
             ("no count, and the flag refuses", " --no-cheating ", "echo 'error: x not allowed with --no-cheating'; exit 1", "LOOK", "{ }"),
             ("a body that is not read, and the flag is clean", " --no-cheating ", "exit 0", "LOOK", "{ }\n#[verifier::external_body] proof fn x() ensures false { }"))
WORK = [(limit,), (toolchain,), (two_files,), (fenced,), (cells,)] + [(stand_in, *a) for a in STAND_INS] + [(one, a) for a in ARMS]      # each in a process of its own: some move P's settings


def do(i): got = WORK[i][0](*WORK[i][1:]); return got if isinstance(got, list) else [got]


with cf.ProcessPoolExecutor(int(os.environ.get("JOBS", "6")), mp_context=multiprocessing.get_context("fork")) as x:
    F = [x.submit(do, i) for i in range(len(WORK))]
    for f in cf.as_completed(F):
        wrong = [l for ok, l in f.result() if not ok]
        if wrong and os.environ.get("FIRST"): x.shutdown(wait=False, cancel_futures=True); print("\n".join(wrong)); sys.exit(1)
    R = [r for f in F for r in f.result()]
print("\n".join(l for _, l in R)); bad = sum(not ok for ok, _ in R); print("selftest_proof_reading: %d arms, %d failed" % (len(R), bad)); sys.exit(1 if bad or len(R) < 69 else 0)
