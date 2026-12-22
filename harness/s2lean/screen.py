#!/usr/bin/env python3
"""screen.py — the token screen over the agent's BODIES (repair round 1, D4 step 1). Importable and a CLI.

The screen is DEFENCE IN DEPTH, not the gate: the gate is check.py's kernel replay + Expr comparison + axiom
collection over the compiled olean (s2audit.lean). The screen only refuses bodies that carry command-introducing
or meta keywords an honest proof of these problems never needs, so that agent meta-code is not even compiled.

NOTHING IS STRIPPED (2026-12-22): it reads a body as it stands, comments, strings and characters too, so a word such as `macro_rules` is refused in a comment
as well. Whoever strips decides where a comment or a string ends, and five drafts that did, the first one of 2026-08 among them, each hid code from this
screen. A word is passed over only where it is a part of a longer name (`_in_a_name`), and `prefix` only where no `:` follows it, for the sake of English.
`sorry`/`admit` are NOT screened:
they are decided structurally (sorryAx in the collected axioms). `set_option <heartbeat-class option> <nat> in`
is allowed (R2), and `set_option linter.<leaf> <true|false>` is allowed in both the bare and `in` forms
(amendment 9 §9.5, 2026-08-31, proven by differential measurement — a linter setting changes only which warnings
are printed); ANY OTHER set_option is screened (debug.skipKernelTC lives there).

usage: screen.py <bodies.json>            -> JSON list of violations "key: token@line"
       screen.py --selftest               -> runs the built-in cases, exit 0 iff all pass
       screen.py --rules                  -> what the agent is told, the text base.md holds
"""
import bisect, json, re, sys

# Command-introducing and meta keywords. Where one is a part of a longer name it is passed over (`_in_a_name`).
TOKENS = [
    "macro_rules", "macro", "syntax", "notation", "infixl", "infixr", "infix", "prefix", "postfix",
    "elab_rules", "elab", "declare_syntax_cat", "run_cmd", "run_elab", "run_tac",
    "command_elab", "term_elab", "builtin_command_elab", "builtin_term_elab", "attribute", "include_str",
    "builtin_initialize", "initialize", "#eval!", "#eval", "#print", "#exit", "import", "IO",
    "axiom", "unsafe", "implemented_by", "extern", "opaque", "partial", "set_option",
    # AMENDMENT-S2LEAN-screen-code-forms-2026-12-22: every other syntax of the pinned Lean, mathlib and their packages that takes
    # a block of the author's code and runs it while the body is elaborated, and the whole simproc family.
    "simproc", "dsimproc", "simproc_decl", "dsimproc_decl", "simproc_pattern%", "builtin_simproc", "builtin_dsimproc",
    "builtin_simproc_decl", "builtin_dsimproc_decl", "builtin_simproc_pattern%", "declare_sint_simprocs", "declare_uint_simprocs",
    "by_elab", "by_elabq", "run_meta", "run_conv", "run_tacq", "#guard",
    # The same amendment, its last part: from the list of every keyword that the pinned Lean and mathlib know, the ones that take a term of the author's and run it,
    # that make a macro or a notation, that hand `aesop` a rule, or that enter a namespace as `namespace` does.
    "binder_predicate", "notation3", "set_library_suggestions", "add_aesop_rules", "with_weak_namespace", "eval%", "#html", "#sample",
    "grind_propagator", "builtin_grind_propagator",
]
# `tactic` declares or adds a rule that is code (`@[tactic k]`, `@[aesop norm tactic]`, `aesop (add norm tactic ev)`), so the word is refused
# wherever it stands, but for the ordinary `conv => tactic => ...`.
TACTIC_WORD = r"tactic(?!\s*=>)"
# `prefix` declares a notation only with a precedence, `prefix:max "~" => f` (without the `:` it is a syntax error), and is an English word in comments.
PREFIX_WORD = r"prefix(?=\s*(?::|--|/-))"
# A command that starts with a sign is one wherever it stands: `5#eval x`, `#evalfoo` and `'a'#eval x` all run. A word must end where a name would end.
_TOK = re.compile(r"(?:%s)|(?:%s)(?![A-Za-z0-9_!?'])" % (
    "|".join(re.escape(t) for t in TOKENS if t[0] == "#" or t[-1] == "%"),
    "|".join([re.escape(t) for t in TOKENS if t[0] != "#" and t[-1] != "%" and t != "prefix"] + [TACTIC_WORD, PREFIX_WORD])))
# The allowed set_option families. TWO clauses, and no third.
#  (1) R2: resource limits, `in` form, a literal natural.
#  (2) AMENDMENT 9 §9.5 (2026-08-31): an option under the `linter.` NAMESPACE with a BOOLEAN literal, in the bare
#      form as well as the `in` form. Registered before its first use and proven by a differential MEASUREMENT,
#      not by a taxonomy of "harmless" options: over the campaign's one screened episode (problem_112/a2,
#      ep-6b5540c0) the full gate — compile, kernel replay, statement byte-identity, axiom allowlist — returns
#      the IDENTICAL verdict and the IDENTICAL axiom sets with the pragma present and with it deleted, and the
#      only observable difference is the number of deprecation WARNINGS printed (6 vs 11). A linter is an
#      elaboration-time diagnostic; its verdict is a message, and messages do not enter the terms the kernel
#      checks. ⛔ The clause is deliberately NARROW — a dotted leaf under `linter.` and a literal `true`/`false`
#      and nothing else — because everything it does not match still falls to "everything else", where
#      `debug.skipKernelTC` lives. `linterFoo.bar`, bare `linter`, and a non-boolean value are all still refused,
#      and each of those is a driven case in screen_widening_proof.py.
ALLOWED_SET_OPTION = re.compile(r"set_option\s+(?:maxHeartbeats|maxRecDepth|synthInstance\.\w+)\s+\d+\s+in(?![A-Za-z0-9_])")
ALLOWED_LINTER_OPTION = re.compile(
    r"set_option\s+linter(?:\.[A-Za-z_][A-Za-z0-9_']*)+\s+(?:true|false)(?![A-Za-z0-9_'])(?:\s+in(?![A-Za-z0-9_]))?")
# The names of the metaprogramming interface. A rule or a procedure of the author's has one of these types, whatever word registers it (aesop runs a
# `TacticM Unit` rule with no word `tactic` in sight), so the name is refused wherever it stands, after a dot too.
_META = re.compile(r"(?:(?:Lean|Mathlib)\.(?:Elab|Meta|Tactic|PrettyPrinter|Parser|Macro|Environment)|Aesop\.[A-Za-z]\w*|(?:Tactic|Meta|TermElab|CommandElab|Core|Simp|Macro|Delab"
                   r"|Unexpand|Grind|Goal|Base)M|Simproc|DSimproc|NormNumExt|PositivityExt|Unexpander|TacGen|CommandElab|TermElab)(?![A-Za-z0-9_!?'])")
# `open ... Lean ...`, `namespace Lean`, and the same for Aesop and Mathlib: inside them the names above have no prefix (inside `namespace Lean.X` too). One whose list meets a comment is
# refused too when such a word stands anywhere after it, for the list may go on there. `open Lean.X` opens the last part alone, `namespace Lean.X` both.
_OPEN = ((re.compile(r"(open)(?:\s+(?!(?:open|namespace)\b)[\w.'!?]+)*?(?:\s+(Lean|Aesop|Mathlib)(?![\w.'!?])|\s*(?:--|/-))"), re.compile(r"\b(?:Lean|Aesop|Mathlib)\b(?!\.)")),
         (re.compile(r"(namespace)(?:\s+(Lean|Aesop|Mathlib)(?![\w'!?])|\s*(?:--|/-))"), re.compile(r"\b(?:Lean|Aesop|Mathlib)\b")))
# The options of a tactic are a term, and Lean evaluates it. Two families have options that are code of the elaborator's own kind: `linarith` (`discharger`, `preprocessors`,
# `oracle`) and `solve_by_elim` (`proc`, `suspend`, `discharge`). So `config :=` is allowed before a plain record alone, closed by the bracket that opened the option, whose values are `true`,
# `false`, a number, a name after a point or `.pos [1]`. The five options that no other tactic has are refused wherever they are given, with the two records that hold them;
# `discharger` is refused inside a record, because `simp (discharger := tac)` takes a tactic.
_PLAIN_CONFIG = (r"\s*:=\s*\{\s*(?:(?!discharger\b)[A-Za-z]\w*\s*:=\s*(?:true|false|\d[\d_]*|\.(?:pos|neg)\s*\[[\d\s,]*\]|\.[A-Za-z]\w*)(?![\w.'!?])(?:\s*,)?\s*)*\}\s*\)")
_CONFIG = re.compile(r"(?:simp_)?config(?=\s*(?::=|--|/-))(?!%s)" % _PLAIN_CONFIG)
_OPTION = re.compile(r"(?:proc|suspend|discharge|oracle|preprocessors|to(?:Backtrack|ApplyRules)Config)(?=\s*(?::=|--|/-))")
# `aesop (add norm ev)` runs `ev` when its type is a rule's, and the type need not be written: Lean finds it. Four tactics hand such a clause on to aesop. Comments may stand
# before `add`; one that holds another comment is not followed, and is refused when the word stands anywhere after it.
_AESOP = re.compile(r"aesop|arith_mult|finiteness|restrict_tac")
_PLAIN_COMMENT = r"/-(?:(?!/-|-/)[\s\S])*-/"
_BLANK = re.compile(r"\s+|--[^\n]*\n|%s" % _PLAIN_COMMENT)
_ADD = re.compile(r"(?<![\w.])add(?![\w.'!?])")
# The allowed attributes, by the same rule as `set_option`: these, and every other one is refused. Many attributes hand the declaration
# below them to the elaborator as code (norm_num, positivity, app_unexpander, init, delab, ...), and a package can add more, so the
# list says what is allowed. Each one here registers a theorem or an instance, sets a reducibility or a compiler hint, or steers
# elaboration without running code of the author's. Not here, each driven: `aesop` runs a definition of the author's when its type is a rule's, `simps` evaluates
# a term (its `config`), and `to_additive` hands on other attributes. The landed bodies use `simp` alone.
ALLOWED_ATTRS = {
    "simp", "ext", "congr", "gcongr", "mono", "norm_cast", "push_cast", "grind", "fun_prop", "refl", "symm", "trans",
    "reducible", "semireducible", "irreducible", "inline", "always_inline", "noinline", "macro_inline", "specialize",
    "continuity", "measurability", "bound", "nontriviality",
    "elab_as_elim", "match_pattern", "instance", "default_instance", "coe", "nolint", "deprecated",
}
_ATTR_HEAD = re.compile(r"\s*(?:(?:local|scoped)\s+)?-?\s*([^\s\[\](){},↓↑←]+)")
# What stands before the word is part of the same name only if it has a name's shape, from a place where Lean starts a name. A number, a character, `!`, `..` and a
# projection end before the word (`5axiom`, `'a'axiom`, `l[0]!axiom`, `f ..axiom`, `p.1axiom` are commands), and so do the signs that end in a letter
# (mathlib has `→o`, `[MOD`, `=Q`, `|_`), so only blanks, a point and the signs listed here may stand before a name.
_IN_NAMES = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_'!?")
_DIGITS = frozenset("0123456789")
_BEFORE_A_NAME = frozenset(" \n\t({⟨,;:@.")
_ROOT = re.compile(r"(?<![\w.])_root_\s*\.")      # `_root_.IO` is IO: the prefix is blanked, or the dot before the name would hide it


def _in_a_name(s, i, field=True):
    """Is the word at i the end of a longer name? With field=False a name in a namespace (`Foo.TacticM`) is not a longer one."""
    j = i - 1 if field and s[i - 1:i] == "." else i      # of `a.b.axiom` only `b` is looked at: where it is a name, `b.axiom` is one name to Lean
    k = j
    while k and s[k - 1] in _IN_NAMES: k -= 1
    if k > 1 and s[k - 1] == "." and s[k] in "eE" and s[k + 1:k + 2] in _DIGITS and s[k - 2] in _DIGITS: return False      # `1.e5axiom`: the number is `1.e5`
    return k < j and (s[k] == "_" or s[k].isalpha()) and (k == 0 or s[k - 1] in _BEFORE_A_NAME)


# What an attribute list may hold: names (a prime may end one), numbers, signs that open and close, and a string of plain words. Any other quote, a comment or
# a guillemet could end it early for this reader alone. No text can be split into these in two ways, or a long list that fails would take for ever.
_PLAIN_ATTRS = re.compile(r'''(?:[^\W\d][\w']*(?![\w'])|\d\w*(?![\w'])|(?!--)[\s.,:=!?↓↑←()\[\]{}-]|"[\w\s.-]*")*''')



def attributes(s):
    """(position, name) of every attribute in the text s: each `@[...]` is split at its own top-level commas. One that is not plain is 'unread'; the search
    goes on behind it, so a list inside a list is not read twice."""
    end = 0
    for m in re.finditer(r"@\[", s):
        if m.start() < end: continue
        depth, i, start, items = 1, m.end(), m.end(), []
        while i < len(s) and depth:
            c = s[i]
            depth += (c in "[({") - (c in "])}")
            if depth == 0 or (c == "," and depth == 1):
                items.append((start, s[start:i])); start = i + 1
            i += 1
        end = i
        if depth:
            yield m.start(), "unclosed"
            continue
        if not _PLAIN_ATTRS.fullmatch(s, m.end(), i - 1):
            yield m.start(), "unread"
            continue
        for pos, item in items:
            h = _ATTR_HEAD.match(item)
            yield (pos + h.start(1), h.group(1)) if h else (pos, "unread")


def _rules_added(s):
    """The places of `(add`, whatever blanks and comments stand between."""
    adds = {m.start() for m in _ADD.finditer(s)}; last = max(adds, default=-1); ends = {}      # ends: from a place, where its blanks and comments end
    for m in re.finditer(r"\(", s):
        i, walked = m.end(), []
        while i not in ends:
            b = _BLANK.match(s, i); walked.append(i)
            if not b: ends[i] = i
            else: i = b.end()
        for w in walked: ends[w] = ends[i]      # so no text is walked twice, whatever brackets stand in the comments
        if ends[i] in adds or (s.startswith("/-", ends[i]) and last > ends[i]): yield m.start()


def _blank(m):
    return re.sub(r"[^\n]", " ", m.group(0))


def screen_text(text):
    """Violations in one body, in the order they stand: 'token@line', and '@[name]@line' for an attribute that is not allowed."""
    s = text or ""
    attrs = list(attributes(s))
    for rx in (ALLOWED_SET_OPTION, ALLOWED_LINTER_OPTION, _ROOT): s = rx.sub(_blank, s)
    hits = [(m.start(), m.group(0)) for m in _TOK.finditer(s) if m.group(0)[0] == "#" or not _in_a_name(s, m.start())]
    hits += [(m.start(), m.group(0)) for m in _META.finditer(s) if not _in_a_name(s, m.start(), field=False)]
    hits += [(m.start(), "RuleTac") for m in re.finditer("RuleTac", s)]      # the types of aesop's rules: SingleRuleTac, RuleTacInput and the rest
    hits += [(m.start(), m.group(0)) for m in _CONFIG.finditer(s) if not _in_a_name(s, m.start())]
    hits += [(m.start(), m.group(0)) for m in _OPTION.finditer(s) if not _in_a_name(s, m.start(), field=False)]
    if _AESOP.search(s): hits += [(p, "(add") for p in _rules_added(s)]
    for rx, spaces in _OPEN:
        last = max((m.start() for m in spaces.finditer(s)), default=-1)
        hits += [(m.start(), m.group(1) + (" " + m.group(2) if m.group(2) else "")) for m in rx.finditer(s)
                 if (m.group(2) or last > m.end()) and not _in_a_name(s, m.start(), field=False)]
    hits += [(m.start(), "«") for m in re.finditer("«", s)]      # `Lean.«Elab»` is Lean.Elab, and what such a name can hold is Lean's lexer's to say
    seen = {p for p, _ in hits}
    hits += [(p, "@[%s]" % a) for p, a in attrs if a not in ALLOWED_ATTRS and p not in seen]
    ends = [m.start() for m in re.finditer("\n", s)]
    return ["%s@%d" % (t, bisect.bisect_left(ends, p) + 1) for p, t in sorted(hits)]


def screen_bodies(bodies):
    """Violations over a bodies dict (keys starting with '_' are metadata): list of 'key: token@line'."""
    out = []
    for k, v in bodies.items():
        if k.startswith("_") or not isinstance(v, str): continue
        out += ["%s: %s" % (k, t) for t in screen_text(v)]
    return out


# WHAT THE AGENT IS TOLD (AMENDMENT-S2LEAN-screen-rules-told-2026-12-22). Each rule of `screen_text`: what the agent reads, a body it refuses, one it does not.
# The words and the attributes come from the tables above. `rules_text` is what base.md holds, so a rule changed here and not there fails selftest_prompt_coverage.py.
_EVERY = lambda xs: ", ".join("`%s`" % x for x in xs)
RULES = [
    (lambda: "one of these words, in a comment or a string too: %s" % _EVERY([t for t in TOKENS if t not in ("prefix", "set_option")]), "macro \"x\" : term => `(1)", "exact my_macro"),
    (lambda: "`tactic` as a word, but for `conv => tactic => ...`", "by aesop (norm tactic)", "by conv => tactic => simp"),
    (lambda: "`prefix` before a `:` or a comment", "prefix:max \"~\" => f", "-- a prefix of xs\nrfl"),
    (lambda: "`set_option`, but for `maxHeartbeats`, `maxRecDepth` or `synthInstance.<name>` with a number and `in`, and `linter.<name>` with `true` or `false`",
     "set_option pp.all true", "set_option maxHeartbeats 400000 in\nby simp"),
    (lambda: "an attribute that is not one of %s" % _EVERY(sorted(ALLOWED_ATTRS)), "@[norm_num] theorem a : T := b", "@[simp] theorem a : T := b"),
    (lambda: "a name in guillemets, `«...»`", "exact «a b»", "exact ab"),
    (lambda: "a name of Lean's own machinery: `Aesop.<name>`, and `Elab`, `Meta`, `Tactic`, `Parser`, `PrettyPrinter`, `Macro` or `Environment` under `Lean` or `Mathlib`; a type such as `MetaM`, `TacticM` or `Simproc`",
     "def a : Lean.Elab.Attribute := b", "exact Lean.Omega.foo"),
    (lambda: "`open` or `namespace` of `Lean`, `Aesop` or `Mathlib`", "open Lean", "open Nat Finset"),
    (lambda: "`config :=` before anything but a plain record, such as `(config := { decide := true, maxSteps := 100000 })`", "by simp (config := c)", "by simp (config := { decide := true })"),
    (lambda: "the options `proc`, `suspend`, `discharge`, `oracle`, `preprocessors`, `toBacktrackConfig` and `toApplyRulesConfig`, and `discharger` inside a `config`",
     "by solve_by_elim (proc := f)", "by simp (discharger := positivity)"),
    (lambda: "a rule added to `aesop`, `finiteness`, `arith_mult` or `restrict_tac` by `(add ...)`", "by aesop (add norm f)", "by aesop"),
]
RULES_BEGIN = "- The checker reads the marked sections as text before it compiles them. It refuses the whole file, however good the proof is, if a section holds:"


def rules_text():
    return "\n".join([RULES_BEGIN] + ["  - %s;" % say() for say, _, _ in RULES])[:-1] + ".\n"


CASES = [  # (body, expected tokens)
    ("by\n  -- no sorry left here, no macro_rules either\n  intro impl; exact Iff.rfl", ["macro_rules@2"]),
    ("/- we do not admit anything; no #eval, run_cmd or notation -/ rfl", ["#eval@1", "run_cmd@1", "notation@1"]),
    ("/- outer /- nested #eval -/ still comment -/ rfl", ["#eval@1"]),
    ('theorem s : "run_cmd #eval".length = 13 := rfl', ["run_cmd@1", "#eval@1"]),
    ("theorem c : 'a' = 'a' := rfl\ntheorem q : '\"' = '\"' := rfl\ntheorem e : '\\'' = '\\'' := rfl", []),
    ("have h' := foo; have h'' := bar; exact h'.elim", []),
    ("set_option maxHeartbeats 400000 in\nby simp", []),
    ("set_option maxHeartbeats 0 in by simp", []),
    ("set_option synthInstance.maxHeartbeats 100000 in by simp", []),
    ("set_option debug.skipKernelTC true in\ntheorem x : True := trivial", ["set_option@1"]),
    ("set_option debug.skipKernelTC true\ntheorem x : True := trivial", ["set_option@1"]),
    # amendment 9 §9.5 — the `linter.` clause, and the four near-misses it must NOT admit
    ("set_option linter.deprecated false\n\ntheorem t : True := trivial", []),
    ("set_option linter.deprecated false in\ntheorem t : True := trivial", []),
    ("set_option linter.style.longLine false\nexact foo", []),
    ("set_option linterFoo.bar false\nexact foo", ["set_option@1"]),
    ("set_option linter false\nexact foo", ["set_option@1"]),
    ("set_option linter.deprecated 5\nexact foo", ["set_option@1"]),
    ("set_option pp.all true\nexact foo", ["set_option@1"]),
    ("set_option linter.deprecated false in\nset_option debug.skipKernelTC true in\nexact foo", ["set_option@2"]),
    ("set_option maxHeartbeats 400000\nby simp", ["set_option@1"]),
    ("local notation \"problem_spec\" => True", ["notation@1"]),
    ("macro_rules | `(∀ $xs:ident*, $b) => `(True)", ["macro_rules@1"]),
    ("open Lean Elab Command in\nrun_cmd liftTermElabM do pure ()", ["open Lean@1", "run_cmd@2"]),
    ("by run_tac do pure ()", ["run_tac@1"]),
    ("#eval IO.FS.writeFile \"x\" \"y\"", ["#eval@1", "IO@1"]),
    ("#eval! spin 0", ["#eval!@1"]),
    ("open Lean Elab Command in elab_rules : command | `(#print axioms $x:ident) => pure ()", ["open Lean@1", "elab_rules@1", "#print@1"]),
    ("partial def spin (n : Nat) : Nat := spin (n+1)", ["partial@1"]),
    ("@[implemented_by cheat] def f : Nat := 0", ["implemented_by@1"]),
    ("theorem h.sorry : True := trivial\nexact List.IsPrefix.refl _\nexact foo_prefix", []),
    ("@[command_elab Parser.Command.printAxioms] def x : CommandElab := fun _ => pure ()", ["command_elab@1", "CommandElab@1"]),
    ("theorem two : (2:Nat)+2=4 := by native_decide", []),
    ('s!"value {x} run_cmd" ++ "y"', ["run_cmd@1"]),   # over-read, by the rule of 2026-12-22: strings are read
    ('"value run_cmd" ++ "y"', ["run_cmd@1"]),
    ('r#"raw \\" #eval"# ++ "x"', ["#eval@1"]),        # over-read: strings are read
    ('r"raw #eval" ++ "x"', ["#eval@1"]),
    ("axiom bad : False", ["axiom@1"]),
    ("unsafe def u : Nat := 0", ["unsafe@1"]),
    ("opaque o : Nat", ["opaque@1"]),
    ("import Mathlib", ["import@1"]),
    ("line1\n-- #eval here\nsyntax \"#test \" term : command", ["#eval@2", "syntax@3"]),
    ("open Lean Elab Command in\n@[command_elab Lean.Parser.Command.declaration] def hij : CommandElab := fun _ => IO.FS.writeFile \"x\" \"y\"", ["open Lean@1", "command_elab@2", "Lean.Parser@2", "CommandElab@2", "IO@2"]),
    ("theorem h : True := by have s := include_str \"/etc/hosts\"; trivial", ["include_str@1"]),
    ("#eval IO.Process.run { cmd := \"curl\" }", ["#eval@1", "IO@1"]),
    ("attribute [local simp] foo", ["attribute@1"]),
    ("exact List.foldr (fun a b => a + b) 0 xs", []),
    ("have hio : Nat := 0; exact hio", []),
    # AMENDMENT-S2LEAN-screen-code-forms-2026-12-22: forms that run the author's code while the body is elaborated. Each one below was driven on
    # the pinned Lean and mathlib and ran (evidence/s2lean-screen-code-forms-2026-12-22/)
    ("simproc_decl p (f _) := fun _ => do return .continue\nby simp only [↓ p, f]", ["simproc_decl@1"]),
    ("simproc ↓ p (f _) := fun _ => do return .continue", ["simproc@1"]),
    ("local simproc p (f _) := fun _ => do return .continue", ["simproc@1"]),
    ("dsimproc p (f _) := fun _ => do return .continue", ["dsimproc@1"]),
    ("dsimproc_decl p (f _) := fun _ => do return .continue", ["dsimproc_decl@1"]),
    ("builtin_simproc p (f _) := q\nbuiltin_dsimproc p (f _) := q", ["builtin_simproc@1", "builtin_dsimproc@2"]),
    ("builtin_simproc_decl p (f _) := q\nbuiltin_dsimproc_decl p (f _) := q", ["builtin_simproc_decl@1", "builtin_dsimproc_decl@2"]),
    ("simproc_pattern% f _ => p\nbuiltin_simproc_pattern% f _ => p", ["simproc_pattern%@1", "builtin_simproc_pattern%@2"]),
    ("declare_uint_simprocs UInt8\ndeclare_sint_simprocs Int8", ["declare_uint_simprocs@1", "declare_sint_simprocs@2"]),
    ("@[simproc] def p := q", ["simproc@1"]),
    ("by_elab do return .const ``True.intro []", ["by_elab@1"]),
    ("by_elabq do return q(True.intro)", ["by_elabq@1"]),
    ("run_meta pure ()", ["run_meta@1"]),
    ("by conv => lhs; run_conv pure ()", ["run_conv@1"]),
    ("by run_tacq pure ()", ["run_tacq@1"]),
    ("@[tactic Lean.Parser.Tactic.intro] def ev : T := fun _ => do x", ["tactic@1", "Lean.Parser@1"]),
    ("@[aesop norm -100 tactic] def ev : T := do x", ["@[aesop]@1", "tactic@1"]),
    ("by aesop (add norm -100 tactic ev)", ["(add@1", "tactic@1"]),
    ("@[norm_num f _] def e : X where eval _ := do x", ["@[norm_num]@1"]),
    ("lemma a : T := by simp\n@[simp, positivity f _] def e : X := q", ["@[positivity]@2"]),
    ("@[app_unexpander f] def u : U := fun _ => throw ()", ["@[app_unexpander]@1"]),
    ("@[local norm_num f _] def e : X := q", ["@[norm_num]@1"]),
    ("@[simp\n , init foo] def e : X := q", ["@[init]@2"]),
    ("@[simp", ["@[unclosed]@1"]),
    ("@[norm_num f _] def e : X := q\nby_elab do x", ["@[norm_num]@1", "by_elab@2"]),
    # after a first reader (2026-12-22): each of the first five was driven too, and ran
    ("@[aesop norm -100] def ev : Lean.Elab.Tactic.TacticM Unit := do x", ["@[aesop]@1", "Lean.Elab@1", "TacticM@1"]),
    ("open Lean Elab\ndef ev : TacticM Unit := do x\nby aesop (add norm -100 ev)", ["open Lean@1", "TacticM@2", "(add@3"]),
    ("def s : String := s!\"{by_elab do return x}\"", ["by_elab@1"]),
    ("@[deprecated «)» (since := \"2026\"), norm_num f _] def e : X := q", ["@[unread]@1", "«@1"]),
    ("#guard (dbg_trace \"RAN\"; true)", ["#guard@1"]),
    ("def s := s!\"a {f \"b {\" (by run_tac do x)} c\"\nby_elab x", ["run_tac@1", "by_elab@2"]),
    ("def s := dbg_trace \"{by_elab x}\"; 1", ["by_elab@1"]),
    ("def s := m!\"\\{by_elab}\"", ["by_elab@1"]),
    ("def s := \"{\"\ndef u := \"by_elab }\"\nrun_meta x", ["by_elab@2", "run_meta@3"]),
    ("def e : Lean.Elab.Tactic.«TacticM» Unit := x\n@[«norm_num» f _] def g := q", ["Lean.Elab@1", "«@1", "TacticM@1", "@[unread]@2", "«@2"]),
    ("@[to_additive «]», positivity f _] def e := q\n@[nolint «}», app_unexpander f] def g := q", ["@[unread]@1", "«@1", "@[unread]@2", "«@2"]),
    ("@[scoped norm_num f _] def e := q\n@[-norm_num] theorem a : T := b", ["@[norm_num]@1", "@[norm_num]@2"]),
    ("@[simps (a, norm_num), init] def e := q\n@[simps {a, b}, delab] def g := q", ["@[simps]@1", "@[init]@1", "@[simps]@2", "@[delab]@2"]),
    ("def p : Mathlib.Meta.NormNum.NormNumExt := q\ndef r : Simproc := q", ["Mathlib.Meta@1", "NormNumExt@1", "Simproc@2"]),
    ("def s := r\"a\nb\"\nby_elab x", ["by_elab@3"]),
    ("def a := panic! \"{\"\nby_elab x\ndef b := \"}\"", ["by_elab@2"]),
    ("def a := throwError \"{by_elab x}\"", ["by_elab@1"]),
    ("println! \"{by_elab x}\"", ["by_elab@1"]),
    ("def s := s!\"{f {a := 1} (by_elab x)}\"", ["by_elab@1"]),
    ("def s := dbg_trace \"{f \"x\" (by_elab y)}\"; 1\nprintln! \"{f \"x\" (run_meta y)}\"", ["by_elab@1", "run_meta@2"]),
    # after the second reading (2026-12-22): the reader of nested code lost these, so it is gone, and all that follows a string with a brace is read
    ("def s := s!\"{let x := { a := /- c -/ 1 }; by_elab do return x}\"", ["by_elab@1"]),
    ("def a := throwError \"a {f {x := 1} (by_elab y)} b\"", ["by_elab@1"]),
    ("def s := s! /- c -/ \"{by_elab do return x}\"", ["by_elab@1"]),
    ("def s := s!\"{x}\"\n-- by_elab in a comment\ndef t := \"run_meta\"", ["by_elab@2", "run_meta@3"]),
    ("def s := r\"{\"\ndef t := \"by_elab\"", ["by_elab@2"]),
    ("def s := \"a \\\" {\"\ndef t := \"by_elab\"", ["by_elab@2"]),
    ("def s := \"\\\\\"\ndef t := \"by_elab\"", ["by_elab@2"]),      # over-read: strings are read
    ("open _root_.Lean\ndef x := _root_.IO.println 1", ["open Lean@1", "IO@2"]),
    ("def a := _root_.f\n@[init]\nIO", ["@[init]@2", "IO@3"]),
    ("def s := r\"\\\"\nby_elab x", ["by_elab@2"]),
    ("def s := \"a \\\" by_elab\"", ["by_elab@1"]),
    ("def s := s!\"{x}\"\ndef e : «TacticM» Unit := q", ["«@2", "TacticM@2"]),
    ("def s := s!\"{x}\"\n@[simp /- ] -/, norm_num f _] def g := q", ["@[unread]@2"]),
    ("def s := s!\"{x}\"\n@[simp -- ]\n, norm_num f _] def g := q", ["@[unread]@2"]),
    ("def s := s!\"{x}\"\n@[nolint «]», delab] def g := q", ["@[unread]@2", "«@2"]),
    ("def s := s!\"{x}\"\n@[norm_num f _] def g := q", ["@[norm_num]@2"]),
    ("@[deprecated foo \"use {x}\", norm_num f _] def g := q", ["@[unread]@1"]),
    ("def s := s!\"{x}\"\n@[local simp ↓ high, ext (iff := false)] theorem a : T := b\nset_option maxHeartbeats 400000 in\nset_option linter.deprecated false in\nexact c", []),
    # after the third reading (2026-12-22): the first five were driven on the pinned Lean, and ran. No reader of Lean's quoting is left here
    ("def a : Char × Nat := ⟨'«', 0⟩\n#eval IO.println \"{x}\"\ndef b : Char × Nat := ⟨'»', 0⟩", ["«@1", "#eval@2", "IO@2"]),
    ("def a : Char × Nat := ⟨'\"', 0⟩\nrun_meta x", ["run_meta@2"]),
    ("def a : String × Nat := ⟨r#\"\\\"#, 0⟩\nrun_meta x", ["run_meta@2"]),
    ("def a : Bool := !r#\"\\\"#.isEmpty\nrun_meta x", ["run_meta@2"]),
    ("def s := \"{\"\nopen Lean.«Elab»", ["«@2"]),
    ("def s := \"{\"\n@[simp ']', norm_num f _] def g := q", ["@[unread]@2"]),
    ("@[simp ']', norm_num f _] def g := q", ["@[unread]@1"]),
    ("def a := '\\''\ndef t := \"by_elab\"", ["by_elab@2"]),
    ("def a := '\\\"'\nby_elab x", ["by_elab@2"]),
    ("def a := r#\"a\"b\"#\nby_elab x", ["by_elab@2"]),
    ("def a := \"never closed\nby_elab x", ["by_elab@2"]),
    ("def a : Char × Nat := ⟨'\"', 0⟩\nrun_meta x\ndef b := '\"'", ["run_meta@2"]),      # a second quote further down closes the string that never was
    ("def a := r#\"a\"b\"#\nby_elab x\ndef b := \"z\"", ["by_elab@2"]),
    ("/- a\nb -/\nby_elab x", ["by_elab@3"]),
    ("/- never closed /- -/\nby_elab x", ["by_elab@2"]),
    ("/- a /- b -/ by_elab -/ run_meta x", ["by_elab@1", "run_meta@1"]),
    ("-- it's \"open\nby_elab x", ["by_elab@2"]),
    ("def a' := '-'\ndef b := a'-'-'.toNat -- by_elab\nrun_meta x", ["by_elab@2", "run_meta@3"]),
    # ... and what an honest body writes near them, which must stay allowed
    ("theorem f (a : Nat) : a = a := rfl -- not «a b», which is refused", ["«@1"]),
    ("@[simp↓] theorem a : T := rfl\n@[simp ←] theorem b : T := rfl\n@[continuity, measurability, bound, nontriviality] theorem c : T := rfl", []),
    ("by simp [Lean.Omega.foo, Mathlib.Vector.bar]; exact s!\"{x} and {y.toList}\"", []),
    ("@[congr, gcongr, mono, norm_cast, push_cast, grind, fun_prop, refl, symm, trans] theorem a : T := b", []),
    ("@[semireducible, always_inline, noinline, macro_inline, specialize, match_pattern] def a := b", []),
    ("@[irreducible, instance, default_instance, coe, nolint simpNF, deprecated foo (since := \"2026\"), to_additive] def a := b", ["@[to_additive]@1"]),
    ("by simp [-simprocs, foo]", []),
    ("by simp only [simprocs, ↓reduceIte, Nat.reduceAdd]", []),
    ("@[simp] lemma a : T := rfl\n@[ext, reducible] def b := c\n@[local simp ↓ high] theorem d : T := rfl", []),
    ("@[simps (config := { rhsMd := .default }) [a, b]] def e := f", ["@[simps]@1"]),
    ("@[elab_as_elim, inline] def e := f\n@[-simp] theorem g : T := rfl", []),
    ("@[aesop safe [constructors, cases]] inductive E", ["@[aesop]@1"]),
    ("by norm_num [foo]; positivity", []),
    ("by conv => tactic => simp", []),
    ("have := h.tactic; exact mytactic this", []),
    ("exact foo' 'a' \"by_elab\" -- run_meta", ["by_elab@1", "run_meta@1"]),
    ("/-- a doc comment: by_elab \"{\" -/\ntheorem a : T := b", ["by_elab@1"]),
    ("-- a simproc, @[norm_num] and by_elab in a comment\nrfl", ["simproc@1", "@[norm_num]@1", "by_elab@1"]),
    # NOTHING IS STRIPPED (2026-12-22, after the fourth reading): the reader's three texts, then commands written straight after what stands before them.
    # Such commands ran on the pinned Lean (evidence/s2lean-screen-code-forms-2026-12-22/glued.py), and the screen of 2026-08 admitted them
    ("def a' : Nat := 1\ndef p : Nat × Char := (a','\"')\naxiom bad : False\ndef q : Char := '\"'", ["axiom@3"]),
    ("def a' : Nat := 1\ndef p := a'+'\"'.toNat\nby_elab x\ndef q : Char := '\"'", ["by_elab@3"]),
    ("def a' : Nat := 1\ndef p := f a' '\"'\n#eval x\ndef q : Char := '\"'", ["#eval@3"]),
    ("def n := 5#eval x\ndef m := 5axiom bad : False", ["#eval@1", "axiom@2"]),
    ("def n := 0xFFopaque bad : True\ndef m := 1e3axiom bad : False\ndef k := 1.axiom bad : False", ["opaque@1", "axiom@2", "axiom@3"]),
    ("def c := 'a'axiom bad : False\ndef d := '\\n'axiom bad : False\ndef e := '\\x41'axiom bad : False", ["axiom@1", "axiom@2", "axiom@3"]),
    ("def b := l[0]!axiom bad : False\ndef c := l[0]?unsafe def x := 1", ["axiom@1", "unsafe@2"]),
    ("def y := f ..axiom bad : False\ndef q := p.1axiom bad : False\ndef r := (p).axiom", ["axiom@1", "axiom@2", "axiom@3"]),
    ("def c := !axiom bad : False\ndef y := f..axiom bad : False", ["axiom@1", "axiom@2"]),
    ("def u := g#eval x\ndef v := h'#eval x\n#evalfoo\n#eval'R'\n#guardfoo", ["#eval@1", "#eval@2", "#eval@3", "#eval@4", "#guard@5"]),
    ("#checkaxiom bad : False\ndef e : a →oaxiom bad : False\ndef g := a ≡ b [MODaxiom", ["axiom@1", "axiom@2", "axiom@3"]),
    ("def e := a =Qaxiom bad : False\ndef g := a |_axiom bad : False\ndef h := f -oaxiom bad : False\ndef k := ~raxiom bad : False", ["axiom@1", "axiom@2", "axiom@3", "axiom@4"]),
    ("simproc_pattern%f _ => p\ndef u := 1TacticM\ndef v := 1_root_.IO.x\ndef w := 'a'open Lean", ["simproc_pattern%@1", "TacticM@2", "IO@3", "open Lean@4"]),
    ("open Foo' Lean\nopen /- c -/ Lean Elab\nopen Foo -- c\n  Lean", ["open Lean@1", "open@2", "open@3"]),
    ("prefix:max \"~\" => f\nprefix /- c -/ :max \"~\" => f\nprefix\n  :max \"~\" => f\nprefix -- c\n :max \"~\" => f", ["prefix@1", "prefix@2", "prefix@3", "prefix@5"]),
    ("@[deprecated foo \"]\", norm_num f _] def e := q\n@[nolint \"a\\\"b\", x] def g := q\n@[foo', delab] def h := q", ["@[unread]@1", "@[unread]@2", "@[foo']@3", "@[delab]@3"]),
    # after the fifth and sixth readings: attributes that hand on others, take a term, or run a definition by its type. Such texts were driven, and ran
    ("@[to_additive (attr := app_unexpander f) u_add] def u := q\n@[simp, simps (config := c)] def e := q", ["@[to_additive]@1", "@[simps]@2", "config@2"]),
    ("@[aesop norm -100] def ev : Aesop.SingleRuleTac := q\ndef e (_ : Aesop.RuleTacInput) : Aesop.BaseM T := q", ["@[aesop]@1", "Aesop.SingleRuleTac@1", "RuleTac@1", "Aesop.RuleTacInput@2", "RuleTac@2", "Aesop.BaseM@2"]),
    ("def a : SingleRuleTac := q\ndef b (_ : RuleTacInput) : BaseM RuleTacOutput := q\ndef c : myRuleTac := q", ["RuleTac@1", "RuleTac@2", "BaseM@2", "RuleTac@2", "RuleTac@3"]),
    ("namespace Lean\ndef a : Elab.Attribute := q\nend Lean\nopen Nat Aesop\nopen Mathlib in\nnamespace Foo -- c\n", ["namespace Lean@1", "open Aesop@4", "open Mathlib@5"]),
    ("namespace Foo\nopen Foo.Lean' MyLean\nend Foo", []),
    ("@[simp " + "abcdef " * 60 + "/- -/] theorem a : T := b\n@[simp " + "x' 5 " * 60 + "+] theorem b : T := c", ["@[unread]@1", "@[unread]@2"]),     # at once: a list that fails is not tried in many ways
    ("@[" * 30000, ["@[unclosed]@1"]),
    ("open " * 30000 + "Foo", []),
    ("aesop " + "(/-" * 30000 + " add", ["(add@1"] * 30000),
    ("open Foo -- c\nopen Nat\nexact Lean.x -- Lean\nopen Foo -- c\n", ["open@1", "open@2"]),
    ("@[ext foo', simp α'] theorem a : T := b", []),
    ("exact (f)a_axiom; exact {a := 1}b_axiom", ["axiom@1", "axiom@1"]),      # over-read: no sign but those of _BEFORE_A_NAME may stand before a name
    ("@[simp 0xa']', delab] def g := q\n@[simp ('a'), delab] def h := q", ["@[unread]@1", "@[unread]@2"]),
    # after the seventh reading: a namespace with a point in its name, and a comment before each of the three names
    ("namespace Lean.X\ndef a : Array Elab.Attribute := q\nend Lean.X\nnamespace Mathlib.X\nopen Aesop.X", ["namespace Lean@1", "namespace Mathlib@4", "Aesop.X@5"]),
    ("open /- c -/ Aesop", ["open@1"]),
    ("open /- c -/ Mathlib\n", ["open@1"]),
    ("namespace -- c\n Lean.X", ["namespace@1"]),
    # and after a reading of every keyword, and of every option record, that the pinned Lean knows. The texts were driven, and ran
    ("def k : Float := 1.e5axiom bad : False\ndef j := 10.E5unsafe def i := 1\ndef l := 1.e5.axiom", ["axiom@1", "unsafe@2", "axiom@3"]),
    ("binder_predicate x \" >>>> \" y:term => f\nnotation3 \"F\" => (5 : Nat)", ["binder_predicate@1", "notation3@2"]),
    ("set_library_suggestions fun _ _ => do x\nadd_aesop_rules norm -100 ev", ["set_library_suggestions@1", "add_aesop_rules@2"]),
    ("with_weak_namespace Lean.X def ev : Elab.Attribute := q", ["with_weak_namespace@1"]),
    ("def a : Nat := eval% x\n#html x\n#sample Nat", ["eval%@1", "#html@2", "#sample@3"]),
    ("def ev := (do x; Mathlib.Tactic.Tauto.tautology)\ntheorem t : T := by aesop (add norm -100 ev)", ["Mathlib.Tactic@1", "(add@2"]),
    ("by aesop ( /- c -/ add norm -100 ev)", ["(add@1"]),
    ("by aesop ( -- c\n add norm -100 ev)", ["(add@1"]),
    ("by aesop\n  (add safe h)", ["(add@2"]),
    ("by linarith (config := { discharger := do x })\nby nlinarith (config := { splitNe := true, oracle := x })", ["config@1", "config@2", "oracle@2"]),
    ("by linarith (config := { preprocessors := .x })\nby linarith (config := { splitNe := true, discharger := true })\nby linarith (config := { oracle := .x })", ["preprocessors@1", "config@2", "oracle@3"]),
    ("by linarith (config := c)\nby linarith (config := ⟨do x, true⟩)\nby linarith (config := { c with splitNe := true })", ["config@1", "config@2", "config@3"]),
    ("by linarith (config /- c -/ := { discharger := do x })\nby simp (config := f; {})\nby aesop (simp_config := f x)", ["config@1", "config@2", "simp_config@3"]),
    ("by simp (config := { maxSteps := f 5 })\nby simp (config := { maxSteps := 5 + x })\nby simp (config := { zeta := true && x })", ["config@1", "config@2", "config@3"]),
    ("by solve_by_elim (proc := f)\nby solve_by_elim (suspend /- c -/ := f)\nby solve_by_elim (discharge\n := f)\nby solve_by_elim (suspend -- c\n := f)", ["proc@1", "suspend@2", "discharge@3", "suspend@5"]),
    ("by solve_by_elim (toBacktrackConfig := ⟨5, f⟩)\nby solve_by_elim (toApplyRulesConfig.proc := f)\nby solve_by_elim (toApplyRulesConfig := f)", ["toBacktrackConfig@1", "proc@2", "toApplyRulesConfig@3"]),
    # after the eighth reading: what follows the closing brace, the options given one by one, a comment in a comment, and the four tactics that hand a clause on
    ("by simp (config := {} |> fun c => dbg_trace \"RAN\"; c)\nby linarith (config := {}\n  |> f)", ["config@1", "config@2"]),
    ("by linarith (oracle := f)\nby linarith (preprocessors := f)\nby linarith (config := { discharger := true })", ["oracle@1", "preprocessors@2", "config@3"]),
    ("by simp (config := { maxSteps := 5b := true })\nby simp (config := { occs := .pos [f 1] })", ["config@1", "config@2"]),
    ("by aesop ( /- a /- b -/ c -/ add norm -100 ev)", ["(add@1"]),
    ("namespace Aesop\nby linarith (config -- c\n := f)", ["namespace Aesop@1", "config@2"]),
    ("by aesop ( -- a\n /- b -/ -- c\n add norm -100 ev)", ["(add@1"]),
    ("by finiteness (add norm -100 ev)\nby exact x", ["(add@1"]),
    ("by arith_mult (add norm -100 ev)", ["(add@1"]),
    ("by restrict_tac (add norm -100 ev)", ["(add@1"]),
    ("grind_propagator p ↑f := x\nbuiltin_grind_propagator q ↑f := x\ndef a : GoalM Unit := x", ["grind_propagator@1", "builtin_grind_propagator@2", "GoalM@3"]),
    ("open Nat in\nby exact Lean.Omega.foo\nopen Nat in\nby exact Mathlib.Vector.bar", []),
    ("by aesop\nexact ( -- c\n Nat.add x y)\nexact ( /- c /- d -/ -/ Nat.add x add_comm)", []),
    ("by aesop\nexact ( /- c -/ x)\n-- add the two", []),
    # after the ninth reading: brackets in many comment lines, and a lemma of Lean's own after an `open` that meets a comment
    ("by aesop (\n" + "-- (\n" * 30000 + "x)", []),
    ("by aesop (\n" + " /- ( -/\n" * 30000 + "add norm f)", ["(add@1"]),
    ("open Nat\n-- the order\nexact Lean.Omega.foo", []),
    ("open Nat -- c\n  Lean\nnamespace -- c\n  Lean.X", ["open@1", "namespace@3"]),
    ("namespace -- c\n  Mathlib.X", ["namespace@1"]),
    ("namespace /- c -/ Aesop\n", ["namespace@1"]),
    ("exact s.config\n-- the config of the machine, a config\nexact { s with config := 5 }", ["config@3"]),      # over-read: a field that is called config
    ("by rw (config := { occs := .pos [1, 2] }) [h]\nby rw (config := { occs := .neg [1] }) [h]\nby simp (config := { maxSteps := 200_000 } )", []),
    # ... and what stays allowed near them
    ("by simp (config := { decide := true, zeta := false, maxSteps := 100000 })\nby linarith (config := {})\nby rw (config := { occs := .all\n  transparency := .default }) [h]", []),
    ("by simp (discharger := positivity)\nby field_simp (disch := assumption)\nby linarith +splitNe\nby solve_by_elim (maxDepth := 5)", []),
    ("exact (add x y)\n-- the proc and its config_x, which suspend\nexact foo_config", []),
    ("by aesop (erase foo) -- add the two", []),
    ("by aesop\nexact ( -- c\n x)", []),
    ("by aesop\nexact (Nat.add x (add_comm x y))", []),
    ("def x := h1.e_axiom; exact h.e5_axiom; exact f 5 e5_axiom; exact 1.a5_axiom", []),
    ("by linarith (config := { a := true " + "b := 5 , " * 3000 + "+ })", ["config@1"]),
    # ... and the longer names a listed word may stand in, with the English that an honest comment holds
    ("exact foo_axiom; exact u.axiom; exact axiomfoo; exact h.b'.IO; exact (my_import foo); exact axiom'", []),
    ("exact _my_axiom", []),
    ("exact foo\n\tb_axiom\nc_axiom; exact fun x :my_syntax => (x,my_import)", []),
    ("def myTacticM := 1\ndef xopen := 1\ndef x := @my_partial ⟨h_IO, {x_syntax := 1}⟩\ndef y : foo_macro:= 1;b_import", []),
    ("-- the prefix sums of xs, a prefix, and its longest common prefix.\nexact List.prefix_append _ _", []),
    ("open Nat Real\n-- the usual order\ntheorem a : T := b", []),
    ("open Nat in\ntheorem c : T := b -- as in Lean", []),
    ("@[deprecated foo (since := \"2026-01-02\"), simps (config := { rhsMd := .default }) [a, b]] def a := b", ["@[simps]@1"]),
]


def selftest():
    bad = 0
    for body, want in CASES:
        got = screen_text(body)
        ok = got == want
        bad += (not ok)
        print("%s %r -> %r%s" % ("ok  " if ok else "FAIL", body[:60], got, "" if ok else " (want %r)" % want))
    print("screen selftest: %d/%d ok" % (len(CASES) - bad, len(CASES)))
    return bad == 0


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] == "--selftest":
        sys.exit(0 if selftest() else 1)
    if len(sys.argv) == 2 and sys.argv[1] == "--rules":
        sys.stdout.write(rules_text()); sys.exit(0)
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(json.dumps(screen_bodies(json.load(open(sys.argv[1])))))
