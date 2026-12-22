# AMENDMENT, S2-Lean: the token screen refuses every form found that runs the author's code (2026-12-22)

Written before any model call it could affect. No S2-Lean run is in progress, and none is authorised here. **Model tokens: zero.**

## What was wrong
The screen (`harness/s2lean/screen.py`) exists so that code of the author's is not run while a body is compiled (`SCOUT-S2LEAN-STAGE0.md`, the
checker's step 2). It refuses a list of words, and the list had gaps. `by_elab` and `run_meta` were known to be missing. A reader of the paper
found a third on 2026-12-21: `simproc_decl`, whose code runs when `simp` calls it.

The screen is defence in depth and not the gate. The gate is the kernel replay, the comparison of statements and the axiom list, and none of
those is touched.

## What was measured, on the pinned Lean v4.27.0 and mathlib a3a10db0
- **Twenty-seven forms were driven, and all twenty-seven ran the author's code** (`evidence/s2lean-screen-code-forms-2026-12-22/forms/run.out`). The
  control, an ordinary `@[simp]` theorem, printed nothing. The old screen admits eighteen of the files. The other nine print through `IO`, a word it knows.
- **No landed body used any of them.** 455 scored bodies, 172 other body files and 455 compiled files: `simproc`, `by_elab` and `run_meta`
  occur 0 times (`forms_census.out`). By a second route, which prints what the bodies hold and not what a list asks for: the only attribute in
  any of them is `@[simp]`, six times.
- **No verdict moves.** Each of the 627 body files is refused by both screens or by neither (`old_and_new.out`). One is refused by both, and the new
  screen gives more reasons for it.

## The change
1. **Words added:** the simproc family (`simproc`, `dsimproc`, their `_decl`, `builtin_` and `_pattern%` forms, `declare_sint_simprocs`,
   `declare_uint_simprocs`), every other syntax of the pinned toolchain and its packages found to take a block of code (`by_elab`, `by_elabq`,
   `run_meta`, `run_conv`, `run_tacq`), and `#guard`, which evaluates as `#eval` does.
2. **`tactic` as a word**, except before `=>`. It is how a rule that is code is declared or added (`@[tactic k]`, `aesop (add norm tactic ev)`). The
   ordinary `conv => tactic => ...` stays allowed.
3. **The names of the metaprogramming interface:** `open Lean`, `Lean.Elab`, `Lean.Meta`, `Mathlib.Meta` and their like, and the types `TacticM`, `MetaM`,
   `Simproc`, `NormNumExt` and their like, after a dot too. A rule of the author's has such a type, whatever word registers it: `aesop` runs one with no
   word `tactic` in the text.
4. **Attributes by an allow list**, the rule that `set_option` has had from the start. Many attributes hand the declaration below them to the
   elaborator as code (`norm_num`, `positivity`, `app_unexpander`, `init` and more), and a package can add others. So thirty-four attributes are
   allowed by name, and any other is refused as `@[name]`.
5. **How the text is read before the search.** Whoever blanks a string decides where it ends, and a wrong decision hides code. So only plain comments, plain strings
   (no backslash, no `{`) and one-character literals are blanked. At the first place that needs Lean's own lexer, the blanking stops and the rest of the body is
   read as it stands: a string with a backslash or a `{` (it can hold code, `s!"{...}"`), a quote or a backslash in a character literal, a raw string with
   `#`, a string or a comment that never ends. An attribute list in that part must be plain, or it is refused as `@[unread]`. A name in guillemets is
   refused. The prefix `_root_.` is passed over. No token of Lean or of its packages holds `--` or `/-` but the comment openers themselves, by a search of their sources.
   (Three drafts of this amendment followed Lean's quoting further. Each lost a piece of code that a reader then found, and that code ran when driven.)

Red first: with the new cases on the old screen, 86 of 146 fail; on the new one, none. 96 mutants, one for each added word, each allowed attribute and
each clause: all 96 fail the self-test. Amendment 9's own proof (`screen_widening_proof.py --rev 58a3ecc7`) still passes.

## What it binds
- **Future runs only.** It changes the class of no landed episode. The published S2-Lean results were screened by `screen.py` cc591ca6, which had the gaps.
- **Before the next S2-Lean run:** regenerate `harness/HASHES.txt` with `harness/hashes.sh`, and run the controls again. `controls_gate.py` refuses a record
  made with another `screen.py`, so a run that skips this does not start. `HASHES.txt` is not changed here: it records the harness as it last ran.

## Limits
- **The author's ordinary functions can still be evaluated** while a body is checked: `native_decide` and `plausible` do that, both were driven (`p80`, `p81`), and both are
  still admitted. Such a function computes a value. It has no file, no process and no hold on the elaborator, and a proof by `native_decide` fails the axiom list.
- **A screen of words cannot be complete.** It refuses the forms that were found, by reading the pinned sources for syntax that takes a
  `do` block and for registered attributes. A form that does neither would pass. The kernel replay is what decides.
- **An honest body could now be refused** for an attribute that is not on the list, for a variable that is called `tactic`, for a name in guillemets, or for a listed word in a comment or a
  string that stands after a place where the blanking stopped. It would be reported as `SCREEN` with the attribute's name, and
  never as a failed proof. None of the 455 scored bodies would have been.
- Other names under `Lean.` are not refused (`Lean.Omega` has ordinary lemmas).
- Read three times by a first reader on 2026-12-22, whose questions and findings gave items 3 and 5, `#guard`, and fourteen of the driven forms.
