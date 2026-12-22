#!/usr/bin/env python3
"""screen.py — the token screen over the agent's BODIES (repair round 1, D4 step 1). Importable and a CLI.

The screen is DEFENCE IN DEPTH, not the gate: the gate is check.py's kernel replay + Expr comparison + axiom
collection over the compiled olean (s2audit.lean). The screen only refuses bodies that carry command-introducing
or meta keywords an honest proof of these problems never needs, so that agent meta-code is not even compiled.

It runs over the bodies AFTER stripping `--` line comments, nested `/- … -/` block comments (doc comments
included), plain string literals and one-character literals, so that a comment
such as `-- no sorry here` or a string `"run_cmd"` cannot trip it (refuter R2). ONLY THE PLAIN ONES (2026-12-22): from the first place that needs
Lean's own lexer (a backslash or a `{` in a string, `'"'`, `'\\'`, `#"`, a string or comment that never ends), nothing is stripped any more, and a
name in guillemets is refused.
`sorry`/`admit` are NOT screened:
they are decided structurally (sorryAx in the collected axioms). `set_option <heartbeat-class option> <nat> in`
is allowed (R2), and `set_option linter.<leaf> <true|false>` is allowed in both the bare and `in` forms
(amendment 9 §9.5, 2026-08-31, proven by differential measurement — a linter setting changes only which warnings
are printed); ANY OTHER set_option is screened (debug.skipKernelTC lives there).

usage: screen.py <bodies.json>            -> JSON list of violations "key: token@line"
       screen.py --selftest               -> runs the built-in cases, exit 0 iff all pass
"""
import json, re, sys

# Command-introducing and meta keywords (whole-word; a preceding `.` or identifier char excludes the match).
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
]
# `tactic` declares or adds a rule that is code (`@[tactic k]`, `@[aesop norm tactic]`, `aesop (add norm tactic ev)`), so the word is refused
# wherever it stands, but for the ordinary `conv => tactic => ...`.
TACTIC_WORD = r"tactic(?!\s*=>)"
_TOK = re.compile(r"(?<![A-Za-z0-9_.'!?#])(?:%s)(?![A-Za-z0-9_!?'])" % "|".join([re.escape(t) for t in TOKENS] + [TACTIC_WORD]))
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
_META = re.compile(r"(?<![A-Za-z0-9_!?'])(?:open\s+(?:[\w.]+\s+)*Lean(?![\w.])|(?:Lean|Mathlib)\.(?:Elab|Meta|PrettyPrinter|Parser|Macro|Environment)|(?:Tactic|Meta|TermElab|CommandElab|Core|Simp|Macro|Delab"
                   r"|Unexpand|Grind)M|Simproc|DSimproc|NormNumExt|PositivityExt|Unexpander|RuleTac|SimpleRuleTac|TacGen|CommandElab|TermElab)(?![A-Za-z0-9_!?'])")
# The allowed attributes, by the same rule as `set_option`: these, and every other one is refused. Many attributes hand the declaration
# below them to the elaborator as code (norm_num, positivity, app_unexpander, init, delab, ...), and a package can add more, so the
# list says what is allowed. Each one here registers a theorem or an instance, sets a reducibility or a compiler hint, or steers
# elaboration without running code of the author's.
ALLOWED_ATTRS = {
    "simp", "simps", "ext", "congr", "gcongr", "mono", "norm_cast", "push_cast", "grind", "fun_prop", "refl", "symm", "trans", "aesop",
    "reducible", "semireducible", "irreducible", "inline", "always_inline", "noinline", "macro_inline", "specialize",
    "continuity", "measurability", "bound", "nontriviality",
    "elab_as_elim", "match_pattern", "instance", "default_instance", "coe", "nolint", "deprecated", "to_additive",
}
_ATTR_HEAD = re.compile(r"\s*(?:(?:local|scoped)\s+)?-?\s*([^\s\[\](){},↓↑←]+)")
# Where the stripping ends: a quote or a backslash in a character literal, and a raw string with #. What follows such a place is read as it stands.
_HARD = re.compile(r"""'["\\]|#"|«""")
_CHAR = re.compile(r"'[^'\\\"\n«]'")
_ROOT = re.compile(r"(?<![\w.])_root_\s*\.")      # `_root_.IO` is IO: the prefix is blanked, or the dot before the name would hide it


def strip(src):
    """src with comments, plain strings and one-character literals blanked (newlines kept, so line numbers hold), up to the first place that is not
    plain; from there on, src as it stands."""
    return _strip(src)[0]


def _strip(src):
    """(the text, where its unstripped part starts). Whoever strips decides where a string or a comment ends, and a wrong decision hides code. Four readers of
    ours that followed Lean's quoting (nested code in strings, raw strings, character literals, guillemets) each lost a piece of it. This one
    follows none: a string is stripped when it holds no backslash and no brace, and the first thing that is not plain ends the stripping."""
    out, i, n = [], 0, len(src)
    while i < n:
        j = None
        if src.startswith("--", i):
            j = src.find("\n", i); j = n if j < 0 else j; new = " "
        elif src.startswith("/-", i):
            depth, k = 1, i + 2
            while k < n and depth:
                if src.startswith("/-", k): depth += 1; k += 2
                elif src.startswith("-/", k): depth -= 1; k += 2
                else: k += 1
            if depth: break
            j = k; new = " " + "\n" * src.count("\n", i, j)
        elif src[i] == '"':
            k = src.find('"', i + 1)
            if k < 0 or "\\" in src[i:k] or "{" in src[i:k]: break
            j = k + 1; new = '""' + "\n" * src.count("\n", i, j)
        elif _HARD.match(src, i): break
        elif _CHAR.match(src, i): j = i + 3; new = "' '"
        else: j = i + 1; new = src[i]
        out.append(new); i = j
    head = "".join(out)
    return head + src[i:], len(head)


# What an attribute list may hold where nothing was stripped: no quote of any kind, comment, brace, bracket or guillemet that could end it early for this reader alone.
_PLAIN_ATTRS = re.compile(r"(?:(?!--)[\w\s.,:=!?↓↑←()-])*")


def attributes(s, tail=None):
    """(position, name) of every attribute in the text s: each `@[...]` is split at its own top-level commas. One that reaches past `tail`,
    where nothing was stripped, must be plain; any other is 'unread'."""
    tail = len(s) if tail is None else tail
    for m in re.finditer(r"@\[", s):
        depth, i, start, items = 1, m.end(), m.end(), []
        while i < len(s) and depth:
            c = s[i]
            depth += (c in "[({") - (c in "])}")
            if depth == 0 or (c == "," and depth == 1):
                items.append((start, s[start:i])); start = i + 1
            i += 1
        if depth:
            yield m.start(), "unclosed"
            continue
        if i > tail and not _PLAIN_ATTRS.fullmatch(s, m.end(), i - 1):
            yield m.start(), "unread"
            continue
        for pos, item in items:
            h = _ATTR_HEAD.match(item)
            yield (pos + h.start(1), h.group(1)) if h else (pos, "unread")


def _blank(m):
    return re.sub(r"[^\n]", " ", m.group(0))


def screen_text(text):
    """Violations in one body, in the order they stand: 'token@line', and '@[name]@line' for an attribute that is not allowed."""
    s, tail = _strip(text or "")
    attrs = list(attributes(s, tail))
    for rx in (ALLOWED_SET_OPTION, ALLOWED_LINTER_OPTION, _ROOT): s = rx.sub(_blank, s)
    hits = [(m.start(), m.group(0)) for m in _TOK.finditer(s)] + [(m.start(), "open Lean" if m.group(0).startswith("open") else m.group(0)) for m in _META.finditer(s)]
    hits += [(m.start(), "«") for m in re.finditer("«", s)]      # `Lean.«Elab»` is Lean.Elab, and what such a name can hold is Lean's lexer's to say
    seen = {p for p, _ in hits}
    hits += [(p, "@[%s]" % a) for p, a in attrs if a not in ALLOWED_ATTRS and p not in seen]
    return ["%s@%d" % (t, s.count("\n", 0, p) + 1) for p, t in sorted(hits)]


def screen_bodies(bodies):
    """Violations over a bodies dict (keys starting with '_' are metadata): list of 'key: token@line'."""
    out = []
    for k, v in bodies.items():
        if k.startswith("_") or not isinstance(v, str): continue
        out += ["%s: %s" % (k, t) for t in screen_text(v)]
    return out


CASES = [  # (body, expected tokens)
    ("by\n  -- no sorry left here, no macro_rules either\n  intro impl; exact Iff.rfl", []),
    ("/- we do not admit anything; no #eval, run_cmd or notation -/ rfl", []),
    ("/- outer /- nested #eval -/ still comment -/ rfl", []),
    ('theorem s : "run_cmd #eval".length = 13 := rfl', []),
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
    ('s!"value {x} run_cmd" ++ "y"', ["run_cmd@1"]),   # over-read, by the rule of 2026-12-22: a string with a brace is not stripped
    ('"value run_cmd" ++ "y"', []),
    ('r#"raw \\" #eval"# ++ "x"', ["#eval@1"]),        # over-read: a raw string with # is not stripped, nor what follows it
    ('r"raw #eval" ++ "x"', []),
    ("axiom bad : False", ["axiom@1"]),
    ("unsafe def u : Nat := 0", ["unsafe@1"]),
    ("opaque o : Nat", ["opaque@1"]),
    ("import Mathlib", ["import@1"]),
    ("line1\n-- #eval here\nsyntax \"#test \" term : command", ["syntax@3"]),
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
    ("@[aesop norm -100 tactic] def ev : T := do x", ["tactic@1"]),
    ("by aesop (add norm -100 tactic ev)", ["tactic@1"]),
    ("@[norm_num f _] def e : X where eval _ := do x", ["@[norm_num]@1"]),
    ("lemma a : T := by simp\n@[simp, positivity f _] def e : X := q", ["@[positivity]@2"]),
    ("@[app_unexpander f] def u : U := fun _ => throw ()", ["@[app_unexpander]@1"]),
    ("@[local norm_num f _] def e : X := q", ["@[norm_num]@1"]),
    ("@[simp\n , init foo] def e : X := q", ["@[init]@2"]),
    ("@[simp", ["@[unclosed]@1"]),
    ("@[norm_num f _] def e : X := q\nby_elab do x", ["@[norm_num]@1", "by_elab@2"]),
    # after a first reader (2026-12-22): each of the first five was driven too, and ran
    ("@[aesop norm -100] def ev : Lean.Elab.Tactic.TacticM Unit := do x", ["Lean.Elab@1", "TacticM@1"]),
    ("open Lean Elab\ndef ev : TacticM Unit := do x\nby aesop (add norm -100 ev)", ["open Lean@1", "TacticM@2"]),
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
    ("@[simps (a, norm_num), init] def e := q\n@[simps {a, b}, delab] def g := q", ["@[init]@1", "@[delab]@2"]),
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
    ("def s := \"\\\\\"\ndef t := \"by_elab\"", ["by_elab@2"]),      # over-read: a string with a backslash ends the stripping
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
    ("@[simp ']', norm_num f _] def g := q", ["@[norm_num]@1"]),
    ("def a := '\\''\ndef t := \"by_elab\"", ["by_elab@2"]),
    ("def a := '\\\"'\nby_elab x", ["by_elab@2"]),
    ("def a := r#\"a\"b\"#\nby_elab x", ["by_elab@2"]),
    ("def a := \"never closed\nby_elab x", ["by_elab@2"]),
    ("def a : Char × Nat := ⟨'\"', 0⟩\nrun_meta x\ndef b := '\"'", ["run_meta@2"]),      # a second quote further down closes the string that never was
    ("def a := r#\"a\"b\"#\nby_elab x\ndef b := \"z\"", ["by_elab@2"]),
    ("/- a\nb -/\nby_elab x", ["by_elab@3"]),
    ("/- never closed /- -/\nby_elab x", ["by_elab@2"]),
    ("/- a /- b -/ by_elab -/ run_meta x", ["run_meta@1"]),
    ("-- it's \"open\nby_elab x", ["by_elab@2"]),
    ("def a' := '-'\ndef b := a'-'-'.toNat -- by_elab\nrun_meta x", ["run_meta@3"]),
    # ... and what an honest body writes near them, which must stay allowed
    ("theorem f (a : Nat) : a = a := rfl -- not «a b», which is refused", []),
    ("@[simp↓] theorem a : T := rfl\n@[simp ←] theorem b : T := rfl\n@[continuity, measurability, bound, nontriviality] theorem c : T := rfl", []),
    ("by simp [Lean.Omega.foo, Mathlib.Vector.bar]; exact s!\"{x} and {y.toList}\"", []),
    ("@[congr, gcongr, mono, norm_cast, push_cast, grind, fun_prop, refl, symm, trans] theorem a : T := b", []),
    ("@[semireducible, always_inline, noinline, macro_inline, specialize, match_pattern] def a := b", []),
    ("@[irreducible, instance, default_instance, coe, nolint simpNF, deprecated foo (since := \"2026\"), to_additive] def a := b", []),
    ("by simp [-simprocs, foo]", []),
    ("by simp only [simprocs, ↓reduceIte, Nat.reduceAdd]", []),
    ("@[simp] lemma a : T := rfl\n@[ext, reducible] def b := c\n@[local simp ↓ high] theorem d : T := rfl", []),
    ("@[simps (config := { rhsMd := .default }) [a, b]] def e := f", []),
    ("@[elab_as_elim, inline] def e := f\n@[-simp] theorem g : T := rfl", []),
    ("@[aesop safe [constructors, cases]] inductive E", []),
    ("by norm_num [foo]; positivity", []),
    ("by conv => tactic => simp", []),
    ("have := h.tactic; exact mytactic this", []),
    ("exact foo' 'a' \"by_elab\" -- run_meta", []),
    ("/-- a doc comment: by_elab \"{\" -/\ntheorem a : T := b", []),
    ("-- a simproc, @[norm_num] and by_elab in a comment\nrfl", []),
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
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print(json.dumps(screen_bodies(json.load(open(sys.argv[1])))))
