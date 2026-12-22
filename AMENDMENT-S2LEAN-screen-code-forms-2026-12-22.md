# AMENDMENT, S2-Lean: the token screen refuses every form found that runs the author's code (2026-12-22)

Written before any model call it could affect. No S2-Lean run is in progress, and none is authorised here. **Model tokens: zero.**

## What was wrong
The screen (`harness/s2lean/screen.py`) exists so that code of the author's is not run while a body is compiled (`SCOUT-S2LEAN-STAGE0.md`, the
checker's step 2). It refuses a list of words, and the list had gaps. `by_elab` and `run_meta` were known to be missing. A reader of the paper
found a third on 2026-12-21: `simproc_decl`, whose code runs when `simp` calls it.

The screen is defence in depth and not the gate. The gate is the kernel replay, the comparison of statements and the axiom list, and none of
those is touched.

## What was measured, on the pinned Lean v4.27.0 and mathlib a3a10db0
- **Thirteen forms were driven, and all thirteen ran the author's code** (`evidence/s2lean-screen-code-forms-2026-12-22/forms/run.out`). The
  control, an ordinary `@[simp]` theorem, printed nothing. The old screen admits eight of the thirteen files. The other five print
  through `IO`, a word it knows; with a logged message in its place it admits them too.
- **No landed body used any of them.** 455 scored bodies, 172 other body files and 455 compiled files: `simproc`, `by_elab` and `run_meta`
  occur 0 times (`forms_census.out`). By a second route, which prints what the bodies hold and not what a list asks for: the only attribute in
  any of them is `@[simp]`, six times.
- **No verdict moves.** The old and the new screen give the same list on all 627 body files (`old_and_new.out`).

## The change
1. **Words added:** the simproc family (`simproc`, `dsimproc`, their `_decl`, `builtin_` and `_pattern%` forms, `declare_sint_simprocs`,
   `declare_uint_simprocs`), and every other syntax of the pinned toolchain and its packages found to take a block of code: `by_elab`, `by_elabq`,
   `run_meta`, `run_conv`, `run_tacq`.
2. **`tactic` as a word**, except before `=>`. It is how a rule that is code is declared or added (`@[tactic k]`, `aesop (add norm tactic ev)`). The
   ordinary `conv => tactic => ...` stays allowed.
3. **Attributes by an allow list**, the rule that `set_option` has had from the start. Many attributes hand the declaration below them to the
   elaborator as code (`norm_num`, `positivity`, `app_unexpander`, `init` and more), and a package can add others. So thirty attributes are
   allowed by name, and any other is refused as `@[name]`.

Red first: with the new cases on the old screen, 25 of 83 fail; on the new one, none. 58 mutants, one for each added word, each allowed attribute and
each clause: all 58 fail the self-test. Amendment 9's own proof (`screen_widening_proof.py --rev 58a3ecc7`) still passes.

## What it binds
- **Future runs only.** It changes the class of no landed episode. The published S2-Lean results were screened by `screen.py` cc591ca6, which had the gaps.
- **Before the next S2-Lean run:** regenerate `harness/HASHES.txt` with `harness/hashes.sh`, and run the controls again. `controls_gate.py` refuses a record
  made with another `screen.py`, so a run that skips this does not start. `HASHES.txt` is not changed here: it records the harness as it last ran.

## Limits
- **A screen of words cannot be complete.** It refuses the forms that were found, by reading the pinned sources for syntax that takes a
  `do` block and for registered attributes. A form that does neither would pass. The kernel replay is what decides.
- **An honest body could now be refused** for an attribute that is not on the list. It would be reported as `SCREEN` with the attribute's name, and
  never as a failed proof. None of the 455 scored bodies would have been.
- Terms of `Lean.` names alone are not refused. They run nothing unless one of the forms above takes them.
