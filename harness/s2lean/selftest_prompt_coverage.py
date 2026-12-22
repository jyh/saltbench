#!/usr/bin/env python3
"""selftest_prompt_coverage.py: what the S2-Lean screen refuses, the agent has been told (AMENDMENT-S2LEAN-screen-rules-told-2026-12-22). No model call.

base.md is the part of the instructions that every arm and every stage reads, so the rules stand there and in no arm's own file.
What the screen refuses is asked of the screen: the compiled patterns that `screen_text` reaches, and the words that Python's own parser finds in them.
  A1  base.md holds `screen.rules_text()` once, letter for letter.
  A2  no arm file and no prompt holds a part of it, whatever its line breaks: a rule told to one arm alone is a treatment.
  A3  every rule is true: each body beside it is refused, and each honest one is not.
  A4  every pattern that the screen reaches belongs to a rule or is listed here as a helper, and the screen makes no pattern on the way.
  A5  every word of a pattern stands in the text of a rule that owns it, and so does every word and attribute of the two tables.
  R1-R9  the same checks fail on: a word added to the screen; an attribute taken off the list; a rule reworded in base.md; a rule told to an arm, on other lines;
         each rule in turn dropped, with base.md made again; a type added to a pattern alone; a pattern that no rule owns, in a tuple, a list, a set or a table too;
         a pattern made on the way. R9 reads two words that a pattern spells in an unusual way.
LIMIT: a rule's words can all be there and its sentence still say too little. A3 holds only the bodies that somebody thought of.
usage: selftest_prompt_coverage.py          exit 0 iff every check passes
"""
import glob, os, re, sys, types
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import screen as S
try: from re import _parser as sre
except ImportError: import sre_parse as sre

BASE = open(os.path.join(HERE, "base.md"), encoding="utf-8").read()
OTHERS = {f: open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(HERE, "prompt_*.md")) + [os.path.join(HERE, "placebo.md")] + glob.glob(os.path.join(HERE, "..", "arms", "*.md")))}
# patterns that find no fault by themselves: they say where a list, a blank or a line begins
HELPERS = ("_ROOT", "_AT", "_ATTR_HEAD", "_BRACKET", "_BLANK", "_NOT_NEWLINE", "_NEWLINE")


def codes(fn):
    """the code of a function and of all that is written inside it"""
    todo = [fn.__code__]
    while todo:
        c = todo.pop(); yield c; todo += [k for k in c.co_consts if isinstance(k, types.CodeType)]


def patterns(v):
    """every compiled pattern in v, however deep it lies in tuples, lists, sets and tables"""
    if isinstance(v, re.Pattern): return [v]
    if isinstance(v, dict): v = list(v.items())
    return [p for x in v for p in patterns(x)] if isinstance(v, (tuple, list, set, frozenset)) else []


def reached(fn):
    """({name: [pattern]}, makes) for all that fn reaches in screen.py; `makes` names the functions that call `re` themselves"""
    pats, makes, seen, todo = {}, [], set(), [fn]
    while todo:
        f = todo.pop()
        if f in seen: continue
        seen.add(f)
        for name in {n for c in codes(f) for n in c.co_names}:
            v = getattr(S, name, None)
            if v is re: makes.append(f.__name__)
            elif isinstance(v, types.FunctionType): todo.append(v)
            else:
                ps = patterns(v)
                if ps: pats[name] = ps
    return pats, makes


def texts(tree):
    """every text that a parsed pattern can hold, with a blank for whatever is not a letter it asks for"""
    out = {""}
    for op, av in tree:
        op = str(op)
        if op == "LITERAL": alts = {chr(av)}
        elif op == "BRANCH": alts = set().union(*(texts(b) for b in av[1]))
        elif op == "IN" and len(av) < 5 and all(str(o) == "LITERAL" for o, _ in av): alts = {chr(c) for _, c in av}
        elif op == "SUBPATTERN": alts = texts(av[-1])
        elif op in ("MAX_REPEAT", "MIN_REPEAT", "POSSESSIVE_REPEAT"): alts = texts(av[2]) | ({""} if av[0] == 0 else set())
        elif op in ("ASSERT", "ASSERT_NOT"): alts = {" %s " % t for t in texts(av[1])}
        else: alts = {" "}
        out = {re.sub(" +", " ", a + b) for a in out for b in alts}
    return out


def words(p): return {w for t in texts(sre.parse(p.pattern)) for w in re.findall(r"#?[A-Za-z_]\w+[%!]?|[^\x00-\x7f]", t)}
def holds(text, w): return re.search(r"(?<![\w#])%s(?![\w%%!])" % re.escape(w), text)
def listed(x): return [x] if isinstance(x, str) else x
def owners(p): return [say() for say, _, _, *pats in S.RULES if any(q is p for q in pats)]
def flat(t): return " ".join(t.split())


def in_base(base): return base.count(S.rules_text()) == 1
def told_apart(others):
    parts = {t[i:i + 40] for say, *_ in S.RULES + [(lambda: S.RULES_BEGIN,)] for t in [flat(say())] for i in range(max(1, len(t) - 39))}
    return [os.path.basename(f) for f, t in others.items() if any(p in flat(t) for p in parts)]
def untrue(): return [say()[:50] for say, bad, good, *_ in S.RULES if not all(map(S.screen_text, listed(bad))) or any(map(S.screen_text, listed(good)))]
def unowned():
    pats, makes = reached(S.screen_text)
    return sorted(n for n, ps in pats.items() if n not in HELPERS and not all(owners(p) for p in ps)) + ["%s makes a pattern" % f for f in makes]
def missing():
    pats, _ = reached(S.screen_text)
    out = {w for n, ps in pats.items() if n not in HELPERS for p in ps for w in words(p) if not any(holds(t, w) for t in owners(p))}
    return sorted(out | {w for w in list(S.TOKENS) + list(S.ALLOWED_ATTRS) if not holds(S.rules_text(), w)})


def main():
    bad = 0
    def arm(name, ok, detail=""):
        nonlocal bad
        bad += not ok; print("%s %s%s" % ("ok  " if ok else "FAIL", name, "" if ok else "   " + str(detail)))
    pats, _ = reached(S.screen_text); asked = {w for n, ps in pats.items() if n not in HELPERS for p in ps for w in words(p)} | set(S.TOKENS) | S.ALLOWED_ATTRS
    arm("A1 base.md holds the rules, letter for letter, once", in_base(BASE), "run screen.py --rules")
    arm("A2 no arm and no prompt holds a rule (%d files read)" % len(OTHERS), len(OTHERS) >= 6 and not told_apart(OTHERS), told_apart(OTHERS))
    arm("A3 every rule is true of the screen (%d rules, %d bodies)" % (len(S.RULES), sum(len(listed(b)) + len(listed(g)) for _, b, g, *_ in S.RULES)), not untrue(), untrue())
    arm("A4 every pattern has a rule (%d patterns)" % sum(map(len, pats.values())), len(pats) >= 10 and not unowned(), unowned())
    arm("A5 every word of the screen is in its rule (%d words)" % len(asked), len(asked) >= 150 and {"TacticM", "simp_config", "RuleTac"} <= asked and not missing(), missing())
    S.TOKENS.append("zz_new_word"); arm("R1 a word added to the screen is caught", not in_base(BASE)); S.TOKENS.remove("zz_new_word")
    S.ALLOWED_ATTRS.discard("simp"); arm("R2 an attribute taken off the list is caught", not in_base(BASE) and untrue()); S.ALLOWED_ATTRS.add("simp")
    cut = BASE.replace(S.rules_text(), S.rules_text().replace("guillemets", "quotes")); arm("R3 a rule reworded in base.md is caught", cut != BASE and not in_base(cut))
    arm("R4 a rule told to one arm is caught, on other lines too", told_apart({"a2.md": "x\n  - " + S.RULES[5][0]().replace(" ", "\n    ") + "\n", "a1.md": "a proof"}) == ["a2.md"])
    kept = []
    for i in range(len(S.RULES)):
        r = S.RULES.pop(i)
        if not (unowned() or missing()): kept.append(r[0]()[:50])
        S.RULES.insert(i, r)
    arm("R5 each rule in turn, dropped with base.md made again, is caught", len(S.RULES) >= 11 and not kept, kept)
    def swapped(name, new):      # the pattern `name` is another one now, and the rule that owned it owns that
        old, i = getattr(S, name), next((i for i, r in enumerate(S.RULES) if any(q is getattr(S, name) for q in r[3:])), None)
        if i is None: return ["no rule owns %s" % name]
        row = S.RULES[i]; setattr(S, name, new); S.RULES[i] = tuple(new if q is old else q for q in row)
        try: return missing()
        finally: setattr(S, name, old); S.RULES[i] = row
    got = swapped("_META", re.compile(S._META.pattern + "|ZzNewM")); arm("R6 a type added to the pattern alone is caught", got == ["ZzNewM"], got)
    S._zz = re.compile("zz"); keep = S._blank; S._blank = types.FunctionType((lambda m: _zz.sub("", m.group(0))).__code__, vars(S)); got = unowned(); S._blank = keep; del S._zz
    arm("R7 a pattern that no rule owns is caught", got == ["_zz"], got)
    for box in ([re.compile("zz")], {re.compile("zz")}, {"k": [re.compile("zz")]}, ((("k", (re.compile("zz"),)),),)):
        S._zz = box; S._blank = types.FunctionType((lambda m: _zz and m.group(0)).__code__, vars(S)); got = unowned(); S._blank = keep; del S._zz
        arm("R7 and one inside a %s too" % type(box).__name__, got == ["_zz"], got)
    arm("R9 a word that a pattern spells with a choice of letters, or with one sign, is read", words(re.compile("[Zz]zNewM|«")) == {"ZzNewM", "zzNewM", "«"}, words(re.compile("[Zz]zNewM|«")))
    S._blank = types.FunctionType((lambda m: re.sub("a", "", m.group(0))).__code__, vars(S), "_blank"); got = unowned(); S._blank = keep
    arm("R8 a pattern made on the way is caught", got == ["_blank makes a pattern"], got)
    arm("control: the screen is back as it was", in_base(BASE) and not unowned() and not missing())
    print("prompt coverage: %s" % ("OK" if not bad else "%d FAILED" % bad)); return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
