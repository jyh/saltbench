# AMENDMENT, S2-Lean: the agent is told what the screen refuses (2026-12-22)

Written before any model call it could affect. No S2-Lean run is in progress, and none is authorised here. **Model tokens: zero.**

## What was wrong
The checker refuses a whole file for a word or a form that the screen lists, before it looks at the proof (`check.py`, step 1). The agent was not told. Of everything it reads
(`base.md`, the prompt of its stage and its arm's file), one prompt names one thing, `native_decide`, and that is not a rule of the screen. An honest body could so fail on a rule that nobody gave it. `AMENDMENT-S2LEAN-screen-code-forms-2026-12-22.md`
made the screen longer, and says that this has to come before the next run.

It is not the same for every arm. An arm that asks for more helper lemmas writes more text, and meets the rules more often.

## The change
- **`harness/s2lean/base.md` states every rule.** Every arm and every stage reads that file, so no arm is told more than another. The text adds 3,878 bytes to it.
- **The text is made from the screen** (`screen.py --rules`): the words, the attributes, the types, the options and the tactics come from the tables that the screen itself uses.
- **`selftest_prompt_coverage.py` fails when the two differ.** It asks for five things: the text stands in `base.md` letter for letter; no prompt and no arm's file holds a part of it; each of the
  eleven rules refuses the bodies written beside it and passes the honest ones (69 in all); each of the 23 patterns that the screen makes has a rule, or is named in the test as a helper that finds no fault by itself; and
  each of the 154 words in those patterns and in the tables is in the text of its rule. The patterns are asked of Python: `screen.py` runs once more while
  each pattern that it makes is written down, wherever it keeps it. The test was red on the old `base.md`, and it is driven red in twenty ways each time it runs.
- **`s2_controls.sh` runs it** beside the screen's self-test, and refuses to start when it fails.

The first form of this change named three of the twenty types that the screen refuses, and its test passed: the test looked for words from a list that its author had kept. A reader found it. The same reader found several
conditions that the text left out, such as a comment in a list of attributes, and `(add` in a text whose comment names a tactic. They are in it now, each with a body that is refused.

A later reading found four sentences that said something else than the screen does. A word that ends with `%` is not meant inside a longer name (`foo_eval%2` is arithmetic); the options, the types and `open` are
meant after a point too; a number may hold `_`; and `tactic` passes wherever `=>` follows it with blanks alone between. The sentences say so now, each with bodies on both sides. The number is a change of the screen.

The Verus screen has had such a rule since amendment 16. There a table is kept by hand; here the text is made.

## What it binds
- **Future runs only.** It changes what an agent reads, so a run after it is not to be pooled with the S2-Lean runs before it.
- **No landed class changes.** Two of the 455 scored bodies are class `SCREEN` (`evidence/s2lean-screen-code-forms-2026-12-22/forms_census.out`), one for `set_option linter...`, which amendment 9 has
  allowed since, and one for `elab`. Neither agent had been told the rule.
- **Before the next S2-Lean run:** `selftest_prompt_coverage.py` passes, `harness/HASHES.txt` is made again (`base.md` is in it), and the controls are run again.

## Limits
- The test holds the words to the screen. It does not hold the sentences: a rule could name every word and still say too little, and only the bodies beside it would show that.
- That an agent was told a rule does not mean that it follows it. A refusal stays class `SCREEN`, apart from a failed proof.
- The long list of words may make some agents careful about things that they would never have written. No measurement of that exists. All arms read the same text.

---
## ADDENDUM 1 (2026-12-22): the text after ADDENDUM 2 of the screen's amendment
The screen refuses more (`AMENDMENT-S2LEAN-screen-code-forms-2026-12-22.md`, ADDENDUM 2), so the text in `base.md` was made again by `screen.py --rules`: 7,681 bytes where it had 3,878, most of it the names of the options. Fourteen rules, 27 patterns, 389 words, and 90 bodies beside the rules;
`selftest_prompt_coverage.py` passes. All arms read the same text. The limit above weighs more now: whether so long a list makes some agents careful about things that they would never have written has not been measured.
