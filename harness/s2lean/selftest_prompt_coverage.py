#!/usr/bin/env python3
"""selftest_prompt_coverage.py: what the S2-Lean screen refuses, the agent has been told (AMENDMENT-S2LEAN-screen-rules-told-2026-12-22). No model call.

base.md is the part of the instructions that every arm and every stage reads, so the rules stand there and in no arm's own file.
  A1  base.md holds `screen.rules_text()` once, letter for letter.
  A2  no arm file and no prompt holds a part of it: a rule told to one arm alone is a treatment.
  A3  every rule is true: the body beside it is refused, and the honest one is not.
  A4  every word, name and family that the screen's patterns hold is in the text.
  R1-R4  the same checks fail on: a word added to the screen, an attribute taken off the list, a rule left out of base.md, a rule told to an arm.
usage: selftest_prompt_coverage.py          exit 0 iff every check passes
"""
import glob, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import screen as S

BASE = open(os.path.join(HERE, "base.md"), encoding="utf-8").read()
OTHERS = {f: open(f, encoding="utf-8").read() for f in sorted(glob.glob(os.path.join(HERE, "prompt_*.md")) + [os.path.join(HERE, "placebo.md")] + glob.glob(os.path.join(HERE, "..", "arms", "*.md")))}
# what the patterns hold besides the two tables, read from the patterns themselves
WORDS = re.findall(r"[A-Za-z_]{4,}", S._OPTION.pattern.split(")(?=")[0].replace("to(?:Backtrack|ApplyRules)Config", "toBacktrackConfig|toApplyRulesConfig") + "|" + S._AESOP.pattern)
WORDS += re.search(r"\\.\(\?:([\w|]+)\)", S._META.pattern).group(1).split("|") + S._OPEN[1][1].pattern[5:-3].split("|")


def in_base(base): return base.count(S.rules_text()) == 1
def told_apart(others): return [os.path.basename(f) for f, t in others.items() if S.RULES_BEGIN[:60] in t or any(say()[:40] in t for say, _, _ in S.RULES)]
def untrue(): return [say()[:50] for say, bad, good in S.RULES if not S.screen_text(bad) or S.screen_text(good)]
def missing(text): return [w for w in list(S.TOKENS) + sorted(S.ALLOWED_ATTRS) + WORDS if not re.search(r"(?<![\w#])%s(?![\w%%])" % re.escape(w), text)]


def main():
    bad = 0
    def arm(name, ok, detail=""):
        nonlocal bad
        bad += not ok; print("%s %s%s" % ("ok  " if ok else "FAIL", name, "" if ok else "   " + str(detail)))
    arm("A1 base.md holds the rules, letter for letter, once", in_base(BASE), "run screen.py --rules")
    arm("A2 no arm and no prompt holds a rule (%d files read)" % len(OTHERS), len(OTHERS) >= 6 and not told_apart(OTHERS), told_apart(OTHERS))
    arm("A3 every rule is true of the screen (%d rules)" % len(S.RULES), not untrue(), untrue())
    arm("A4 every word of the screen is in the text (%d words)" % (len(S.TOKENS) + len(S.ALLOWED_ATTRS) + len(WORDS)), len(WORDS) >= 16 and not missing(S.rules_text()), missing(S.rules_text()))
    S.TOKENS.append("zz_new_word"); arm("R1 a word added to the screen is caught", not in_base(BASE)); S.TOKENS.remove("zz_new_word")
    S.ALLOWED_ATTRS.discard("simp"); arm("R2 an attribute taken off the list is caught", not in_base(BASE) and untrue()); S.ALLOWED_ATTRS.add("simp")
    cut = BASE.replace(S.rules_text(), S.rules_text().replace("guillemets", "quotes")); arm("R3 a rule reworded in base.md is caught", cut != BASE and not in_base(cut))
    arm("R4 a rule told to one arm is caught", told_apart({"a2.md": "x\n  - " + S.RULES[5][0]() + "\n"}) == ["a2.md"])
    left = S.RULES.pop(5); arm("R5 a rule dropped from the text and kept in the screen is caught", not in_base(BASE)); S.RULES.insert(5, left)
    arm("control: the tables are back as they were", in_base(BASE))
    print("prompt coverage: %s" % ("OK" if not bad else "%d FAILED" % bad)); return 1 if bad else 0


if __name__ == "__main__": sys.exit(main())
