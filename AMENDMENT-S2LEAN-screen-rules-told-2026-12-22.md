# AMENDMENT, S2-Lean: the agent is told what the screen refuses (2026-12-22)

Written before any model call it could affect. No S2-Lean run is in progress, and none is authorised here. **Model tokens: zero.**

## What was wrong
The checker refuses a whole file for a word or a form that the screen lists, before it looks at the proof (`check.py`, step 1). The agent was not told. Of everything it reads
(`base.md`, the prompt of its stage and its arm's file), one prompt names one thing, `native_decide`, and that is not a rule of the screen. An honest body could so fail on a rule that nobody gave it. `AMENDMENT-S2LEAN-screen-code-forms-2026-12-22.md`
made the screen longer, and says that this has to come before the next run.

It is not the same for every arm. An arm that asks for more helper lemmas writes more text, and meets the rules more often.

## The change
- **`harness/s2lean/base.md` states every rule.** Every arm and every stage reads that file, so no arm is told more than another. The text adds 2,446 bytes to it.
- **The text is made from the screen** (`screen.py --rules`): the words and the attributes come from the tables that the screen itself uses.
- **`selftest_prompt_coverage.py` fails when the two differ.** It asks for four things: the text stands in `base.md` letter for letter; no prompt and no arm's file holds a part of it; each of the
  eleven rules refuses the body written beside it and passes the honest one; and each of the 116 words in the screen's tables and patterns is in the text. It was red on the old `base.md`,
  and it is driven red in five ways each time it runs.

The Verus screen has had such a rule since amendment 16. There a table is kept by hand; here the text is made.

## What it binds
- **Future runs only.** It changes what an agent reads, so a run after it is not to be pooled with the S2-Lean runs before it.
- **No landed class changes.** Two of the 455 scored bodies are class `SCREEN` (`evidence/s2lean-screen-code-forms-2026-12-22/forms_census.out`), one for `set_option linter...`, which amendment 9 has
  allowed since, and one for `elab`. Neither agent had been told the rule.
- **Before the next S2-Lean run:** `selftest_prompt_coverage.py` passes, `harness/HASHES.txt` is made again (`base.md` is in it), and the controls are run again.

## Limits
- That an agent was told a rule does not mean that it follows it. A refusal stays class `SCREEN`, apart from a failed proof.
- The long list of words may make some agents careful about things that they would never have written. No measurement of that exists. All arms read the same text.
