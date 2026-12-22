"""glued.py LEAN: commands written straight after what stands before them, with no space. Does Lean run or accept them, and which screen sees them?
LEAN is the pinned toolchain's `lean`; no mathlib is needed. The two screens stand beside this file (see README). exit 1 if a form that runs is not seen by the new one."""
import concurrent.futures as cf, os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import screen_before as O, screen_after as N
A = "axiom bad : False\n"; T = "theorem t : False := bad\n#print axioms t\n"
L1 = "def l : List Nat := [1]\n"; P = "def p : Nat × Nat := (1, 2)\n"; H = "theorem h' : True := trivial\n"
BEFORE = [("a number", "def n : Nat := 5"), ("a number with _", "def n := 1_000"), ("a binary number", "def n := 0b1"), ("a hex number", "def n := 0x1F"), ("a number with an exponent", "def n : Float := 1e3"),
          ("a number and a point", "def n : Float := 1."), ("a number, a point and an exponent", "def n : Float := 1.e5"), ("a bit vector", "def n := 5#8"), ("a character", "def c : Char := 'a'"), ("an escaped character", "def c := '\\n'"), ("a character by its code", "def c := '\\x41'"),
          ("a string", 'def s := "x"'), ("a name", "def g := 1\ndef u := g"), ("a name that ends in a prime", H + "theorem k : True := h'"), ("a name in guillemets", "def «w» := 1\ndef v := «w»"),
          ("a name and a field", P + "def q := p.fst"), ("a projection", P + "def q := p.1"), ("brackets and !", L1 + "def b := l[0]!"), ("brackets and ?", L1 + "def b := l[0]?"),
          ("..", "def f (a : Nat := 1) (b : Nat := 2) := a + b\ndef y := f .."), ("a closing bracket", L1.strip())]
FORMS = [(b + ", then " + w, t + c) for b, t in BEFORE for w, c in (("#eval", '#eval "RAN"\n'), ("axiom", A + T))] + [
    ("a hex number, then opaque", "def x := 0xFFopaque bad : True\ntheorem t : True := bad\n#print t\n"), ("#check, then axiom", "#checkaxiom bad : False\n" + T), ("#eval, then a name", 'def foo := "RAN"\n#evalfoo\n'),
    ("#eval, then a character", "#eval'R'\n"), ("a sign that ends in a letter, then axiom", 'notation:50 a " ~r" => a + 1\ndef v := 1 ~raxiom bad : False\n' + T), ("a word after a point (a name)", "def u := 1\ndef v := u.axiom bad : False\n" + T),
    ("prefix with no precedence (a syntax error)", 'prefix "~~" => Nat.succ\nexample : Nat := ~~1\n'), ("prefix with one", 'prefix:max "~~" => Nat.succ\n#eval ~~1\n'), ("open, a comment, Lean", "open /- -/ Lean\n#check (Name : Type)\n")]


def run(form):
    name, text = form
    with tempfile.TemporaryDirectory() as d:
        open(os.path.join(d, "X.lean"), "w", encoding="utf-8").write(text)
        r = subprocess.run([sys.argv[1], "X.lean"], cwd=d, capture_output=True, text=True, timeout=110)
    o = r.stdout + r.stderr
    ran = "RAN" in o or "'R'" in o or "axioms: [bad]" in o or "theorem t : True :=\nbad" in o or (r.returncode == 0 and name.endswith(("Lean", "with one")))
    skip = {"#print"} | (set() if "#eval" in name or "with one" not in name else {"#eval"})      # the probe's own lines
    see = [[x for x in S.screen_text(text) if x.split("@")[0] not in skip] for S in (O, N)]
    return name, ran, see


if __name__ == "__main__":
    bad = 0; miss = 0; rows = list(cf.ThreadPoolExecutor(4).map(run, FORMS))
    for name, ran, (o, n) in rows:
        bad += ran and not n; miss += ran and not o
        print("%-46s Lean %-8s old screen %-24s new screen %s" % (name, "RUNS it" if ran else "does not", o or "ADMITS", n or "ADMITS"))
    print("forms %d · that run %d · of these the old screen admits %d, the new one %d" % (len(rows), sum(r[1] for r in rows), miss, bad)); sys.exit(1 if bad else 0)
