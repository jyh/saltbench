# AMENDMENT, S2-Lean: the token screen refuses every form found that runs the author's code (2026-12-22)

Written before any model call it could affect. No S2-Lean run is in progress, and none is authorised here. **Model tokens: zero.**

## What was wrong
The screen (`harness/s2lean/screen.py`) exists so that code of the author's is not run while a body is compiled (`SCOUT-S2LEAN-STAGE0.md`, the
checker's step 2). It refuses a list of words, and the list had gaps. `by_elab` and `run_meta` were known to be missing. A reader of the paper
found a third on 2026-12-21: `simproc_decl`, whose code runs when `simp` calls it.

It had a second fault, found on 2026-12-22 while this amendment was read: **a word on the list was not seen when it stood straight after a number, a character, `!`, `..` or a
projection.** `5#eval x`, `'a'axiom bad : False` and `l[0]!axiom bad : False` are commands to Lean, and the screen took each for a part of a longer name.

The screen is defence in depth and not the gate. The gate is the kernel replay, the comparison of statements and the axiom list, and none of
those is touched.

## What was measured, on the pinned Lean v4.27.0 and mathlib a3a10db0
- **Thirty-four forms were driven, and all thirty-four ran the author's code** (`evidence/s2lean-screen-code-forms-2026-12-22/forms/run.out`). The
  control, an ordinary `@[simp]` theorem, printed nothing. The old screen admits twenty-four of the files. The other ten print through `IO`, a word it knows.
- **Forty-nine texts with a command written straight after something else** (`glued.py`, `glued.out`): forty-three run, the old screen admits thirty-five of those, and the new one
  none. The six that do not run are names (`u.axiom`), a number that takes the `a` of `axiom` for a digit, and `prefix` without a precedence, which is a syntax error.
- **No landed body used any of them.** 455 scored bodies, 172 other body files and 455 compiled files: `simproc`, `by_elab` and `run_meta`
  occur 0 times (`forms_census.out`). By a second route, which prints what the bodies hold and not what a list asks for: the only attribute in
  any of them is `@[simp]`, six times.
- **No landed body used the second fault either, and no published verdict moves.** Over the 627 body files (`old_and_new.out`) the new screen refuses what the old one refuses,
  one file, and one more: a scored body whose comment says "the partial `getElem!`". That is the price of item 5. The amendment binds future runs only, so that body keeps its class.

## The change
1. **Words added:** the simproc family (`simproc`, `dsimproc`, their `_decl`, `builtin_` and `_pattern%` forms, `declare_sint_simprocs`,
   `declare_uint_simprocs`), every other syntax of the pinned toolchain and its packages found to take a block of code (`by_elab`, `by_elabq`,
   `run_meta`, `run_conv`, `run_tacq`), and `#guard`, which evaluates as `#eval` does.
2. **`tactic` as a word**, except before `=>`. It is how a rule that is code is declared or added (`@[tactic k]`, `aesop (add norm tactic ev)`). The
   ordinary `conv => tactic => ...` stays allowed.
3. **The names of the metaprogramming interface:** `Lean.Elab`, `Lean.Meta`, `Mathlib.Meta` and their like, every name of `Aesop`, and the types `TacticM`, `MetaM`, `Simproc`,
   `NormNumExt`, `RuleTac` and their like, after a dot too. A rule of the author's has such a type, whatever word registers it: `aesop` runs a definition because of its type, with no
   word `tactic` in the text. The namespaces that hold the names (`Lean`, `Aesop`, `Mathlib`) may not be opened or entered, for inside them the names have no prefix.
4. **Attributes by an allow list**, the rule that `set_option` has had from the start. Many attributes hand the declaration below them to the
   elaborator as code (`norm_num`, `positivity`, `app_unexpander`, `init` and more), and a package can add others. So thirty-one attributes are
   allowed by name, and any other is refused as `@[name]`. Three that a first draft allowed are not on the list, each after a driven form: `aesop` (it runs a definition by its type),
   `simps` (it evaluates a term, its `config`) and `to_additive` (it hands on other attributes, `(attr := norm_num f _)`). The landed bodies use `@[simp]` alone, so the list costs them nothing.
5. **Nothing is stripped before the search.** The old screen blanked comments, strings and characters. Whoever blanks a string decides where it ends, and a wrong decision hides
   code: four drafts of this amendment followed Lean's quoting less and less far, and each lost a piece of code that a reader then found, and that ran when driven. Now a body is
   read as it stands, so a listed word is refused in a comment or a string too. An attribute list must be plain (a string of plain words may stand in it), or it is refused as
   `@[unread]`. A name in guillemets is refused. The prefix `_root_.` is passed over.
6. **A word is passed over only inside a longer name:** what stands before it must have the shape of a name from its first letter on, after a blank, a point or one of `(`, `{`, `⟨`, `,`, `;`,
   `:`, `@`. No other sign will do, because mathlib has signs that end in a letter (`→o`, `[MOD`, `=Q`, `|_`). A command that starts with `#` is refused wherever it stands. `prefix`,
   the one listed word that honest comments use often (fourteen of the 627 files), is refused only before a `:` or a comment, because Lean takes it for a command only with a precedence.

Red first: of the 182 cases of the self-test, 123 fail on the old screen and none on the new one. 139 mutants, one for each added word, each allowed attribute, each sign and
each clause: all 139 fail the self-test. Amendment 9's own proof (`screen_widening_proof.py --rev 58a3ecc7`) still passes.

## What it binds
- **Future runs only.** It changes the class of no landed episode. The published S2-Lean results were screened by `screen.py` cc591ca6, which had the gaps.
- **Before the next S2-Lean run:** regenerate `harness/HASHES.txt` with `harness/hashes.sh`, and run the controls again. `controls_gate.py` refuses a record
  made with another `screen.py`, so a run that skips this does not start. `HASHES.txt` is not changed here: it records the harness as it last ran.

## Limits
- **The author's ordinary functions can still be evaluated** while a body is checked: `native_decide`, `plausible` and the `config` of a tactic do that, all three were driven
  (`p80` to `p82`), and all are still admitted. Such a function computes a value. It has no file, no process and no hold on the elaborator, and a proof by `native_decide` fails the axiom list.
- **A screen of words cannot be complete.** It refuses the forms that were found, by reading the pinned sources for syntax that takes a
  `do` block and for registered attributes. A form that does neither would pass. The kernel replay is what decides.
- **An honest body could now be refused** for a listed word in a comment or a string (one of the 627 files), for an attribute that is not on the list, for a variable that is called
  `tactic`, or for a name in guillemets. It would be reported as `SCREEN` with the word or the attribute, and never as a failed proof.
- Other names under `Lean.` are not refused (`Lean.Omega` has ordinary lemmas).
- Read six times by a first reader on 2026-12-22, whose questions and findings gave items 3 and 5, `#guard`, and fourteen of the driven forms. The fourth reading found
  that `(a','"')` hid the code after it, and that ended the stripping. The fifth found the attributes inside `to_additive`, and the sixth asked
  about `aesop` and `simps`, which gave four more forms, and found that a long attribute list could keep the screen busy for hours. Every pattern now takes time in proportion to the text.
