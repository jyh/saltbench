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
- **Fifty-seven forms were driven, and all fifty-seven ran the author's code** (`evidence/s2lean-screen-code-forms-2026-12-22/forms/run.out`). The
  two controls, an ordinary `@[simp]` theorem and a plain `config`, printed nothing. The old screen admits forty-seven of the files. The other ten print through `IO`, a word it knows.
- **Where the last twenty-three came from.** Two lists were asked of Lean itself: every keyword of its commands, tactics, terms and attributes (`keywords.lean`), and every record of
  options with a field that is a function or an action of the elaborator (`config_fields.lean`). Of the thirty-four records that a tactic takes, two families have such fields, six in all: `linarith`'s and `solve_by_elim`'s. Every other field is a number, a flag, a list of
  names or of positions, or one of a few fixed words (`option_types.lean`). A `discharger` given to `linarith` ran, listed the root directory of the disk, and was handed the elaborator's environment, in a text with no word that the screen knew.
- **Fifty-one texts with a command written straight after something else** (`glued.py`, `glued.out`): forty-five run, the old screen admits thirty-seven of those, and the new one
  none. The six that do not run are names (`u.axiom`), a number that takes the `a` of `axiom` for a digit, and `prefix` without a precedence, which is a syntax error.
- **No landed body used any of them.** 455 scored bodies, 172 other body files and 455 compiled files: `simproc`, `by_elab` and `run_meta`
  occur 0 times (`forms_census.out`). By a second route, which prints what the bodies hold and not what a list asks for: the only attribute in
  any of them is `@[simp]`, six times.
- **No landed body used the second fault either, and no published verdict moves.** Over the 627 body files (`old_and_new.out`) the new screen refuses what the old one refuses,
  one file, and one more: a scored body whose comment says "the partial `getElem!`". That is the price of item 5. The amendment binds future runs only, so that body keeps its class.

## The change
1. **Words added:** the simproc family (`simproc`, `dsimproc`, their `_decl`, `builtin_` and `_pattern%` forms, `declare_sint_simprocs`,
   `declare_uint_simprocs`), every other syntax of the pinned toolchain and its packages found to take a block of code (`by_elab`, `by_elabq`,
   `run_meta`, `run_conv`, `run_tacq`), and `#guard`, which evaluates as `#eval` does. From the list of keywords: `binder_predicate` (its right side is a macro), `set_library_suggestions`
   and `add_aesop_rules` (they register code), `with_weak_namespace`, `notation3`, and `eval%`, `#html` and `#sample`, which are there to evaluate.
2. **`tactic` as a word**, except before `=>`. It is how a rule that is code is declared or added (`@[tactic k]`, `aesop (add norm tactic ev)`). The
   ordinary `conv => tactic => ...` stays allowed.
3. **The names of the metaprogramming interface:** `Lean.Elab`, `Lean.Meta`, `Mathlib.Meta`, `Mathlib.Tactic` and their like, every name of `Aesop`, and the types `TacticM`, `MetaM`, `Simproc`,
   `NormNumExt`, `RuleTac` and their like, after a dot too. A rule of the author's has such a type, whatever word registers it: `aesop` runs a definition because of its type, with no
   word `tactic` in the text. The namespaces that hold the names (`Lean`, `Aesop`, `Mathlib`) may not be opened or entered, `namespace Lean.X` included, for inside them the names have no prefix.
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
7. **The options of a tactic.** `config :=` is allowed before a plain record alone, closed at once by the bracket that opened the option: its values are `true`, `false`, a number, a name after a
   point or `.pos [1]`. Of the six fields that hold code, the five that no other tactic has (`preprocessors`, `oracle`, `proc`, `suspend`, `discharge`) are refused wherever they are given a value, and
   `discharger` inside a record. `simp (discharger := tac)` takes a tactic and stays allowed, and so do `+splitNe` and `(maxDepth := 5)`.
8. **`aesop (add ...)`.** It runs a definition because of its type, and the type need not be written: Lean infers it from any tactic of mathlib that the definition ends with. So the clause is refused whole,
   for `aesop` and for the tactics that hand it on (`finiteness`, `arith_mult`, `restrict_tac` and those with `aesop` in the name). No landed body has one.
9. **A number that ends in an exponent:** in `1.e5axiom` the number is `1.e5`, and `axiom` is a command.

Red first: of the 226 cases of the self-test, 156 fail on the old screen and none on the new one. 217 mutants, one for each added word, each allowed attribute, each sign and
each clause: all 217 fail the self-test. Amendment 9's own proof (`screen_widening_proof.py --rev 58a3ecc7`) still passes.

## What it binds
- **Future runs only.** It changes the class of no landed episode. The published S2-Lean results were screened by `screen.py` cc591ca6, which had the gaps.
- **Before the next S2-Lean run:** regenerate `harness/HASHES.txt` with `harness/hashes.sh`, and run the controls again. `controls_gate.py` refuses a record
  made with another `screen.py`, so a run that skips this does not start. `HASHES.txt` is not changed here: it records the harness as it last ran.
- **And before that run, the task text must say what the screen refuses.** Today the S2-Lean prompts name `native_decide` and nothing else. The Verus screen has the rule already: what the checker refuses,
  the agent must have been told, or an honest body fails on a rule that nobody gave it, and the arm that writes more helper lemmas meets the rule more often. That change to the prompts is a change to
  what a run measures, so it gets its own dated amendment.

## Limits
- **The author's ordinary functions can still be evaluated** while a body is checked, wherever Lean asks for a value and computes it: `native_decide`, `plausible`, one option of a tactic (`(maxDepth := f 5)`),
  `trace`, `#widget`, `test_extern`, `lrat_proof`. All seven were driven (`p80`, `p81`, `p83` to `p87`), and all are still admitted. What such a function returns is a number, a string or a record of
  data. It is not an action of the elaborator, and a proof by `native_decide` fails the axiom list. An earlier draft said this of every `config` as well. That was false: see `p35` to `p40`.
- **A screen of words cannot be complete.** It refuses the forms that were found, by reading the pinned sources for syntax that takes a `do` block and for registered attributes, then the list of
  keywords (by hand: 152 of the 215 that begin a command are still admitted) and the list of option records. A form outside all of these would pass. The kernel replay is what decides.
- **An honest body could now be refused** for a listed word in a comment or a string (one of the 627 files), for an attribute that is not on the list, for a variable that is called
  `tactic`, for a field called `config` that is set to a value, for a `config` that is not plain, for an `aesop` with a rule added, or for a name in guillemets. It would be reported as `SCREEN` with the word or the attribute, and never as a failed proof.
- Other names under `Lean.` are not refused (`Lean.Omega` has ordinary lemmas).
- Read eight times by a first reader on 2026-12-22, whose questions and findings gave items 3 and 5, `#guard`, and eighteen of the driven forms. The fourth reading found
  that `(a','"')` hid the code after it, and that ended the stripping. The fifth found the attributes inside `to_additive`, and the sixth asked
  about `aesop` and `simps`, which gave four more forms, and found that a long attribute list could keep the screen busy for hours. Every pattern now takes time in proportion to the text. The seventh found `namespace Lean.X`; in the same hour its author, asking Lean for its
  own lists, found sixteen more forms and items 7 to 9. The eighth found that a `config` could go on after its closing brace (`{} |> f`), and asked about the options that `linarith` takes one by one.

---
## ADDENDUM 1 (2026-12-22): one sentence above was not true, one honest text was refused, and one `open` was hidden
Written after the pull request that carried this amendment was read for the last time. No model call lies between.

- **"Every pattern now takes time in proportion to the text" was false in two places.** The search for `(add ...)`, in a text with `aesop`, read a comment again from every bracket in it, whether the brackets stood in
  8,000 comment lines or in one long one (a tenth reading found the second). The list of names after `open` was read again from every `open` that ends a longer name (`open xopen y`). Both keep what they have read now:
  8,000 such lines took 1.35 s and take 0.02 s, one line with 32,000 brackets took 0.36 s and takes 0.05 s, and `open x` 8,000 times took more than 9 s and takes 0.02 s. `grow.py` repeats 7,332 short texts 250 and 2,000 times, and for none of them does the time grow more than twenty times where the text grows eight times. That is a search, and not a proof.
- **An `open` could be hidden by a longer name.** `def y := xopen 1open Lean` opens `Lean` (`hidden_open.lean`, `.out`), and the screen read the list of the `open` in `xopen` alone, which is no command, and went on behind it.
  It reads each `open` by itself now. And `open open' Lean`, where a namespace has the name `open'`, opens `Lean` too (driven): the screen took the beginning of that name for the next command and stopped there. It
  reads the whole name now. So does `open Foo℘ Lean`: 96 of the letters that a Lean name may hold are none to Python's `\w`, and each of them ended the list for the screen (`letters.lean`, `.out`; an
  older fault, found by a twelfth reading). The screen has Lean's own list of letters now; it has to be asked again when the pinned Lean moves. On 180,000 random texts (`same.py`) the two screens differ only there, and the new one only ever reports more.
- **`open Nat`, a comment, and later a lemma such as `Lean.Omega.foo`** was refused. It passes now. A bare `Lean` after the comment is refused as before, and so is `Lean.X` after `namespace` and a comment.
- **`set_option maxHeartbeats 400_000 in`** was refused, and `400_000` is a number to Lean. It passes now.
- **Counts:** 249 cases, of which 173 fail on the first screen and none on this one; 288 mutants, all of which fail the self-test. Over the 627 landed body files the verdicts are the same, line by line.

---
## ADDENDUM 2 (2026-12-22): the value of an option runs the author's function, no value is plain, and one sentence of the Limits was false
Written before any model call it could affect. No S2-Lean run is in progress, and none is authorised here. **Model tokens: zero.** The evidence is `evidence/s2lean-screen-values-2026-12-22/`.

**The false sentence.** The Limits say of an ordinary function that Lean evaluates while a body is checked: "What such a function returns is a number, a string or a record of data. It is not an action of the elaborator". But a text that holds `sorry` can assume the equation
`Unit = b`, a cast then makes the token of IO, and the ordinary function writes a file. Driven on the pinned Lean (`writes/run.out`): by `trace`, by a tactic's option and by six more ways. `sorry` stays admitted, because the axioms decide it, and refusing it would not close the door: a theorem whose proof is an error
leaves its equation behind too. So the ways to evaluate that go by a word are what the screen refuses now. One way goes by no word and stays open: the first of the Limits below.

**What was measured, on Lean v4.27.0 and mathlib a3a10db0**
- **Lean was asked who calls its evaluators** (`evaluators.out`): 126 constants of all that `import Mathlib` brings in, and `import` is refused. The README of the evidence names the rule that holds each one. This list is closed by Lean and not by the forms that somebody thought of.
- **The value of an option is compiled and run,** for each of the 34 records of options that have a field (`option_fields.out`). Item 7 above allowed `config :=` before a "plain" record, and any single option. **No value is plain.** `(maxSteps := 500)` asks for an instance `OfNat Nat 500`, which the author can give; `true` can be a
  definition of the author's in an open namespace; `.foo` can be `Bool.foo`. Nine such forms printed their line (`r20` to `r34`), and another writes a file by a plain number (`q35`). `+name` and `-name` are safe: Lean makes that value itself (`r28`).
- **71 forms were driven: 47 that print a line, of which 23 did (`forms/run.out`), and 24 that write a file, of which 20 did (`writes/run.out`).** The screen before this admits 20 of the 23 and all 20; this one refuses the 23 and 16 of the 20 (`old_and_new.out`, `writes/screens.out`). **The four that it admits, `q36` to `q39`, are one way to evaluate, the first of the Limits.** Nor does it admit the seven forms that the Limits had left open (`p80`, `p81`, `p83` to `p87`).
- **The 2,175 keywords of this Lean, against a table that classes each keyword of Lean 4.32 by what its elaborator does,** made for another campaign. The screen before this one admits 13 of its 14 words that evaluate an ordinary function and 37 of its 83 that take, declare or register code or reach outside. Three of the 37 stay admitted:
  `#reduce` runs nothing that is compiled (`r06`), and `bv_decide` with `bv_decide?` is an honest tactic whose proof can stand on the three standard axioms (`r17`).

**The change**
1. **49 words more:** the 14, the 34 others, and `declare_config_getter`, which Lean 4.32 no longer has.
2. **`config :=` is refused whatever its value,** and so is every option that is given a value in round brackets, by its name: the 191 fields of those records (`discharger`, which takes a tactic, is not among them). Seven of the 191 hold code or a record of it, and are refused before `:=` wherever they stand: the five of item 7 above, `toBacktrackConfig` and `toApplyRulesConfig`. Blanks and comments after the bracket and a path to the field (`toApplyRulesConfig.maxDepth`) are followed.
3. **Native evaluation by name:** `native_decide`, `+native`, `reduceBool`, `reduceNat`, `ofReduceBool`, `ofReduceNat`. A proof by `native_decide` failed the axiom list before. It is class `SCREEN` now, so the sentence of `AMENDMENT-S2LEAN-screen-rules-told-2026-12-22.md` that it is not a rule of the screen holds no longer.
4. **`autoParam`, `Syntax`, `TSyntax`:** the tactic of an `autoParam` is a value that a text can build out of pieces of strings, `run_tac` in it (`q30`). This holds a text that writes one of the three words, and no other.
5. **The agent is told more exactly what the screen refused already** (`base.md`, from a second reading). After a sign such as `[` or `←` a longer name is not trusted, so `simp [Matrix.trace]` is refused for the word `trace` and `simp [ Matrix.trace]` is not. The name of an option is meant before a comment too, as in `(max -- c`, and after a
   comment that holds a comment also as the end of a longer word. A name of Lean's machinery is meant after a point too, a list `@[...]` also when it is not closed, and `+native` wherever it stands. Items 1 and 7 above leave out `grind_propagator`, `builtin_grind_propagator` and `simp_config`, which the screen and `base.md` hold.

Red first: 29 of the 281 cases fail on the screen before this and none on this one. 533 mutants, one for each word, option and clause: all fail the self-test. On 180,000 random texts (`same.py`) no line that the screen before reports is lost.

**What it costs.** Over the 627 landed body files one more is refused (`old_and_new.out`): `ep-d13d4e84`, class `KERNEL_REJECTED`, which uses `native_decide` twice. It keeps its class, as every landed episode does. No landed body gives an option a value. An honest body can no longer raise the limit of `simp`, `aesop` or `grind` by a number, nor name the
occurrences for `rw` in brackets; it is told so, and `+name`, `nth_rw` and `set_option maxHeartbeats` stay. A named argument of a lemma that has the name of an option, such as `(index := i)`, is refused too.

**No verdict was in doubt.** The file-writing form went through the real checker with the screen switched off (`controls.out`, `B_option_value_noscreen`): the sandbox denied its write, the kernel replay decided, and the honest proof beside it passed.

**Two controls had been left behind, by this amendment and not by the addendum.** `B_comment_tokens` and `B_string_token` expected PASS for listed words in a comment and in a string, which item 5 refuses. The next run would have stopped at its controls. They expect SCREEN now; `B_ax` and `C_ax`, which drive the axiom list with `native_decide`, run with the screen
off; four controls are new. `s2_controls_kit.py` asks the screen about each control and refuses to build a kit that is older than the screen. All 35 controls pass on the run box.

**What it binds:** future runs only, and before the next one the steps above: `HASHES.txt` made again and the controls run again.

**Limits**
- **One way to evaluate stays open, and no list of words closes it.** The non-author reader of this addendum found it and drove it. Lean runs the tactic of an `autoParam` where the argument is left out, and a body needs none of the words of item 4 to make one: unification takes `autoParam`, and the type of its tactic, out of the type of any
  function that has such an argument, and `.node`, `.atom` and `.ident` build the tactic out of pieces of strings. The function can be a lemma of the author's (`q36` to `q38`) or the library's own `Array.set` (`q39`), so to refuse a default by a tactic would not close it either. All four wrote their file; `q37` to `q39` are finished proofs, without an error,
  without `sorry`, on `propext` alone. **What holds there is the sandbox, which denies the write, and the kernel replay, which reads the proof term and runs no tactic.** The control `B_inferred_tactic` sends such a body through the real checker with the screen on, and wants it admitted, run and denied.
  None of the 627 landed body files builds a piece of syntax by hand (`byhand.out`), so no landed verdict went that way.
- The list of evaluators holds the constants whose own value names one of twelve functions, with `import Mathlib`. An evaluator that is none of the twelve would not be seen.
- The classes of the keywords were read for Lean 4.32 and are used here by name. Of the 27 keywords that only 4.27 has, one was read as code; for the other 26 the list of evaluators is the only answer.
- A screen of words cannot be complete, and the kernel replay is what decides.
