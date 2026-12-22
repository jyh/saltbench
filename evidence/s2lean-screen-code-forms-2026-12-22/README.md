# Forms that run the author's code while a Lean body is checked (2026-12-22)

The evidence for `AMENDMENT-S2LEAN-screen-code-forms-2026-12-22.md`. No model call. The body files themselves are not public.

| file | what it is |
|---|---|
| `forms/*.lean`, `forms/run.sh`, `forms/run.out` | fifty-seven forms (`p01` to `p57`), eight ways to evaluate an ordinary function (`p80` to `p87`; `p82` is refused now) and two controls (`p90`, `p91`), elaborated on the pinned Lean and mathlib; each form's own code prints a line |
| `keywords.lean`, `.out` | every keyword that begins a command, a tactic, a term, a conversion or an attribute in the pinned Lean and mathlib, asked of Lean |
| `option_types.lean`, `.out` | the thirty-four records of options that a tactic takes: every field that is not a flag or a number, with its type, asked of Lean |
| `config_fields.lean`, `.out` | the option records of the pinned Lean and mathlib: each field that is a function or an action of the elaborator, asked of Lean |
| `glued.py`, `.out` | fifty-one texts with a command written straight after a number, a character, a name or a sign: what Lean does with each, and which screen sees it (the toolchain alone, no mathlib) |
| `forms_census.py`, `.out` | what the landed bodies hold: named words, then every attribute and every word at the start of a line |
| `old_and_new.py`, `.out` | the screen before and after, over every landed body file and over the forms |
| `mutants.py`, `.out` | 281 mutants of the new screen, each killed by its self-test |
| `selftest-RED.out`, `selftest-GREEN.out` | the cases on the old screen (171 of 245 fail) and on the new one (none) |
| `grow.py`, `.out` | 7,332 short texts, each repeated 250 and 2,000 times: does the time of the screen grow faster than the text? For none of them |
| `same.py`, `.out` | 180,000 random texts: this screen and the one before ADDENDUM 1's last change (commit `64ddaa95`) differ only where that one passed over an `open` |
| `hidden_open.lean`, `.out` | an `open Lean` written straight after a number, behind a name that ends in `open`, an `open` whose list holds a name that begins with `open`, and one whose list holds a name with a letter that Python's `\w` does not know: Lean opens the namespace each time (the toolchain alone) |
| `letters.lean`, `.out` | every character beyond ASCII that a Lean name may hold, as ranges, asked of the pinned Lean: 915, of which Python's `\w` lacks 96 (the toolchain alone) |
| `metaforms_census.py` | the census of 2026-12-16 for `by_elab` and `run_meta`; the two scripts above use its file walk |

**What the fourth reading changed.** The screen strips nothing any more. `forms_census.py` strips with the old screen, as before, to tell a word in a comment from one in code.

**To run again.** Put two copies beside the scripts: `git show 788a8ba6:harness/s2lean/screen.py > screen_before.py`, and the present file as
`screen_after.py`. The census scripts take the run's state directories as arguments. `forms/run.sh` takes a Lean project on the pinned versions.

**Read with care.** Five probes first printed nothing. Some were aimed at a point that the elaborator never reached, and a message
logged in a branch that then fails is taken back. They were aimed again, and print through `IO`, which is not taken back. A silent probe is not a form that does not run.
`p23` to `p27` came from a third reading and need no mathlib; `p28` to `p30` came from a fifth and `p31` to `p34` from a sixth. `p46` came from a seventh, the rest of `p35` to `p51` from the two lists, and `p52` to `p57` from an eighth reading and what it led to.
`run.out` is one run of all sixty-seven files. In `p35` to `p37`, `p50` and `p52` to `p54` the code runs and the proof or the command then fails: code that runs is what is counted.
`config_fields.lean` first missed `linarith`'s `discharger`, the field that was known to be there, because it looked through the monad. It reads the type as written now.
