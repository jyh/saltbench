#!/usr/bin/env python3
"""selftest_prompt_coverage.py: what the S2-Lean screen refuses, the agent has been told (AMENDMENT-S2LEAN-screen-rules-told-2026-12-22). No model call.

base.md is the part of the instructions that every arm and every stage reads, so the rules stand there and in no arm's own file.
What the screen refuses is asked of the screen: screen.py runs once more while Python's own compile step is watched, so every pattern that it makes is seen,
in whatever name, table, default or object it is kept; and the words in a pattern are those that Python's own parser finds.
  A1  base.md holds `screen.rules_text()` once, letter for letter.
  A2  no arm file and no prompt holds a part of it, whatever its line breaks: a rule told to one arm alone is a treatment.
  A3  every rule is true: each body beside it is refused, and each honest one is not.
  A4  every pattern that the screen makes belongs to a rule or is listed here as a helper, and it makes none while it reads.
  A5  every word of a pattern stands in the text of a rule that owns it, and so does every word and attribute of the two tables.
  R1-R9  the same checks fail on: a word added to the screen; an attribute taken off the list; a rule reworded in base.md; a rule told to an arm, on other lines;
         each rule in turn dropped, with base.md made again; a type added to a pattern alone; a pattern that no rule owns, kept in eight ways;
         a pattern made while the screen reads, in three ways. R9 reads words that a pattern spells in unusual ways.
LIMITS: a rule's words can all be there and its sentence still say too little. A3 holds only the bodies that somebody thought of.
A choice of more than 16 letters is read as a blank, so a word that such a choice begins is not asked for. A pattern made while the screen reads is seen
when one of the bodies beside the rules makes it, or when a function of screen.py brings in a module or names something that holds `re` or a function of it.
A word with a letter repeated without end (`o+`) is read with one. This test finds what an editor forgot. It is no lock against one who hides a rule.
usage: selftest_prompt_coverage.py          exit 0 iff every check passes
"""
import ast, contextlib, glob, os, re, sys, types
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import screen      # once, so that what it imports makes its own patterns now and not while screen.py is watched
try: from re import _parser as sre
except ImportError: import sre_parse as sre

PATH = os.path.join(HERE, "screen.py"); SRC = open(PATH, encoding="utf-8").read()
BASE = open(os.path.join(HERE, "base.md"), encoding="utf-8").read()
OTHERS = {f: open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(HERE, "prompt_*.md")) + [os.path.join(HERE, "placebo.md")] + glob.glob(os.path.join(HERE, "..", "arms", "*.md")))}
# patterns that find no fault by themselves: they say where a list, a blank or a line begins
HELPERS = ("_ROOT", "_AT", "_ATTR_HEAD", "_BRACKET", "_BLANK", "_NOT_NEWLINE", "_NEWLINE")


@contextlib.contextmanager
def watched(log):
    """every pattern that `re` is asked for goes into log: all of its functions, under whatever name they were taken, ask re._compile"""
    real = re._compile
    def ask(pattern, flags): p = real(pattern, flags); log.append(p); return p
    re._compile = ask
    try: yield log
    finally: re._compile = real


def load(*edits):
    """screen.py as a new module, after the edits (old, new) to its text; `made` is every pattern that it made"""
    text = SRC
    for old, new in edits:
        assert text.count(old) == 1, (text.count(old), old); text = text.replace(old, new)
    M = types.ModuleType("screen_copy"); M.__file__ = PATH
    with watched([]) as made: exec(compile(text, PATH, "exec"), vars(M))
    M.made, M.text = list(dict.fromkeys(made)), text
    return M


def texts(tree, beside=None):
    """every text that a parsed pattern can hold, with a blank for whatever is not a letter it asks for. What it only looks at, before or behind, takes no room in
    the text and is a text of its own"""
    out, top = {""}, beside is None; beside = set() if top else beside
    for op, av in tree:
        op = str(op)
        if op == "LITERAL": alts = {chr(av)}
        elif op == "BRANCH": alts = set().union(*(texts(b, beside) for b in av[1]))
        elif op == "IN" and all(str(o) in ("LITERAL", "RANGE") for o, _ in av) and sum(1 if str(o) == "LITERAL" else c[1] - c[0] + 1 for o, c in av) <= 16:
            alts = {chr(c) for o, v in av for c in ([v] if str(o) == "LITERAL" else range(v[0], v[1] + 1))}
        elif op == "SUBPATTERN": alts = texts(av[-1], beside)
        elif op in ("MAX_REPEAT", "MIN_REPEAT", "POSSESSIVE_REPEAT"):
            one, alts, now = texts(av[2], beside), {""} if av[0] == 0 else set(), {""}
            for n in range(1, min(av[1], max(av[0], 1) if av[1] > 16 else 16) + 1):      # every number of times that it allows; one, or the least, where there is no end
                now = {a + b for a in now for b in one}
                if n >= av[0]: alts = alts | now
        elif op in ("ASSERT", "ASSERT_NOT"): beside |= texts(av[1], beside); alts = {""}
        else: alts = {" "}
        out = {re.sub(" +", " ", a + b) for a in out for b in alts}
    return out | beside if top else out


def words(p): return {w for t in texts(sre.parse(p.pattern, p.flags)) for w in re.findall(r"#[A-Za-z_]\w*[%!]?|[A-Za-z_]\w+[%!]?|[^\x00-\x7f]", t)}
def holds(text, w): return re.search(r"(?<![\w#])%s(?![\w%%!])" % re.escape(w), text)
def listed(x): return [x] if isinstance(x, str) else x
def owners(M, p): return [say() for say, _, _, *pats in M.RULES if p in pats]
def flat(t): return " ".join(t.split())
def named(M, p): return next((n for n, v in vars(M).items() if isinstance(v, re.Pattern) and v == p), "in no name: %s" % p.pattern[:40])
def asked(M): return [p for p in M.made if named(M, p) not in HELPERS]


def in_base(M, base): return base.count(M.rules_text()) == 1
def told_apart(M, others):
    parts = {t[i:i + 40] for say, *_ in M.RULES + [(lambda: M.RULES_BEGIN,)] for t in [flat(say())] for i in range(max(1, len(t) - 39))}
    return [os.path.basename(f) for f, t in others.items() if any(p in flat(t) for p in parts)]
def untrue(M): return [say()[:50] for say, bad, good, *_ in M.RULES if not all(map(M.screen_text, listed(bad))) or any(map(M.screen_text, listed(good)))]
def unowned(M): return sorted(named(M, p) for p in asked(M) if not owners(M, p))
def on_the_way(M):
    """what makes a pattern while the screen reads: a body that does, and a function that brings in a module or names something that holds `re` or a function of it"""
    with watched([]) as log:
        for _, bad, good, *_ in M.RULES:
            for b in listed(bad) + listed(good): M.screen_text(b)
    def ours(v, deep=6):
        if v is re or (isinstance(v, types.FunctionType) and v.__module__ == "re"): return True
        if deep == 0 or isinstance(v, (re.Pattern, types.ModuleType, types.FunctionType, str)): return False
        inside = list(v.items()) if isinstance(v, dict) else list(v) if isinstance(v, (tuple, list, set, frozenset)) else list(vars(v).values()) if hasattr(v, "__dict__") else []
        return any(ours(x, deep - 1) for x in inside)
    fns = {getattr(f, "name", "a lambda") for f in ast.walk(ast.parse(M.text)) if isinstance(f, (ast.FunctionDef, ast.Lambda))
           for part in (f.body if isinstance(f.body, list) else [f.body]) for n in ast.walk(part) if isinstance(n, (ast.Import, ast.ImportFrom)) or (isinstance(n, ast.Name) and n.id in vars(M) and ours(vars(M)[n.id]))}
    return sorted({"made: " + p.pattern for p in log} | fns)
def missing(M):
    out = {w for p in asked(M) for w in words(p) if not any(holds(t, w) for t in owners(M, p))}
    return sorted(out | {w for w in list(M.TOKENS) + list(M.ALLOWED_ATTRS) if not holds(M.rules_text(), w)})


def main():
    bad = 0
    def arm(name, ok, detail=""):
        nonlocal bad
        bad += not ok; print("%s %s%s" % ("ok  " if ok else "FAIL", name, "" if ok else "   " + str(detail)))
    S = load(); known = {w for p in asked(S) for w in words(p)} | set(S.TOKENS) | S.ALLOWED_ATTRS
    arm("A1 base.md holds the rules, letter for letter, once", in_base(S, BASE), "run screen.py --rules")
    arm("A2 no arm and no prompt holds a rule (%d files read)" % len(OTHERS), len(OTHERS) >= 6 and not told_apart(S, OTHERS), told_apart(S, OTHERS))
    arm("A3 every rule is true of the screen (%d rules, %d bodies)" % (len(S.RULES), sum(len(listed(b)) + len(listed(g)) for _, b, g, *_ in S.RULES)), not untrue(S), untrue(S))
    arm("A4 every pattern has a rule (%d patterns), and none is made on the way" % len(S.made), len(asked(S)) >= 10 and not unowned(S) and not on_the_way(S), unowned(S) + on_the_way(S))
    arm("A5 every word of the screen is in its rule (%d words)" % len(known), len(known) >= 150 and {"TacticM", "simp_config", "RuleTac"} <= known and not missing(S), missing(S))
    M = load(('"axiom", "unsafe",', '"axiom", "zz_new_word", "unsafe",')); arm("R1 a word added to the screen is caught", not in_base(M, BASE))
    M = load(('    "simp", "ext", "congr",', '    "ext", "congr",')); arm("R2 an attribute taken off the list is caught", not in_base(M, BASE) and untrue(M))
    cut = BASE.replace(S.rules_text(), S.rules_text().replace("guillemets", "quotes")); arm("R3 a rule reworded in base.md is caught", cut != BASE and not in_base(S, cut))
    arm("R4 a rule told to one arm is caught, on other lines too", told_apart(S, {"a2.md": "x\n  - " + S.RULES[5][0]().replace(" ", "\n    ") + "\n", "a1.md": "a proof"}) == ["a2.md"])
    kept = []
    for i in range(len(S.RULES)):
        r = S.RULES.pop(i)
        if not (unowned(S) or missing(S)): kept.append(r[0]()[:50])
        S.RULES.insert(i, r)
    arm("R5 each rule in turn, dropped with base.md made again, is caught", len(S.RULES) >= 11 and not kept, kept)
    M = load(('_META = re.compile(r"', '_META = re.compile(r"ZzNewM|')); got = missing(M); arm("R6 a type added to the pattern alone is caught", got == ["ZzNewM"], got)
    line, call = '_AT, _NEWLINE, _NOT_NEWLINE = ', 're.compile("Zz.")'
    for where, edits in (("in a name", [(line, "_zz = %s\n%s" % (call, line))]), ("in a list", [(line, "_zz = [%s]\n%s" % (call, line))]), ("in a table in a tuple", [(line, "_zz = ({'k': {%s}},)\n%s" % (call, line))]),
                         ("in a default", [("def _blank(m):", "def _blank(m, _p=%s):" % call)]), ("in a closure", [(line, "_zz = (lambda p: lambda t: p.sub('', t))(%s)\n%s" % (call, line))]),
                         ("under another name of compile", [(line, "from re import compile as _c\n_zz = [_c('Zz.')]\n%s" % line)]), ("in an object", [(line, "class _Box: pat = %s\n%s" % (call, line))]),
                         ("in no name at all", [(line, "%s\n%s" % (call, line))])):
        got = unowned(load(*edits)); arm("R7 a pattern that no rule owns is caught, %s" % where, got == ["_zz" if where == "in a name" else "in no name: Zz."], got)
    body = '    return _NOT_NEWLINE.sub(" ", m.group(0))'
    for where, edits, want in (("by a function of re", [(body, '    re.sub("Zz.", "", "")\n' + body)], ["_blank", "made: Zz."]), ("by another name", [(line, "from re import sub as _s\n" + line), (body, '    _s("Zz.", "", "")\n' + body)], ["_blank", "made: Zz."]),
                               ("where no body goes", [("def attributes(s):", "def _never():\n    return re.compile('Zz.')\n\n\ndef attributes(s):")], ["_never"]),
                               ("by `re` brought in inside a function", [(body, '    if len(m.group(0)) > 9**9:\n        import re as _r; _r.sub("Zz.", "", "")\n' + body)], ["_blank"]),
                               ("by a function of re in a list", [(line, "_box = [{'c': re.compile}]\n" + line), (body, '    if len(m.group(0)) > 9**9: _box[0]["c"]("Zz.")\n' + body)], ["_blank"]),
                               ("by a function of re in an object", [(line, "class _Kit: c = re.compile\n" + line), (body, '    if len(m.group(0)) > 9**9: _Kit.c("Zz.")\n' + body)], ["_blank"])):
        got = on_the_way(load(*edits)); arm("R8 a pattern made on the way is caught, %s" % where, got == want, got)
    got = words(re.compile("# a comment\nfoo  # ZzNo", re.VERBOSE)); arm("R9 the words of a pattern with comments in it", got == {"foo"}, got)
    for pat, want in (("o{0,2}ps", {"ps", "ops", "oops"}), ("o{1,2}ps", {"ops", "oops"}), ("Zz(?=NewM)NewM(?!Foo)", {"ZzNewM", "NewM", "Foo"}), ("[Zz]zNewM|«", {"ZzNewM", "zzNewM", "«"}), ("[abcde]Foo", {c + "Foo" for c in "abcde"}), ("[a-c]Foo", {c + "Foo" for c in "abc"}), ("o{2}ps", {"oops"}), ("#x", {"#x"}), ("(?:ab)?cd", {"abcd", "cd"}), ("[a-z]Foo", {"Foo"})):
        got = words(re.compile(pat)); arm("R9 the words of %s" % pat, got == want, got)
    print("prompt coverage: %s" % ("OK" if not bad else "%d FAILED" % bad)); return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
