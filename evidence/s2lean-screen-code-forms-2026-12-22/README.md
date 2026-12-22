# Forms that run the author's code while a Lean body is checked (2026-12-22)

The evidence for `AMENDMENT-S2LEAN-screen-code-forms-2026-12-22.md`. No model call. The body files themselves are not public.

| file | what it is |
|---|---|
| `forms/*.lean`, `forms/run.sh`, `forms/run.out` | thirty-four forms (`p01` to `p34`), three ways to evaluate an ordinary function (`p80` to `p82`) and one control (`p90`), elaborated on the pinned Lean and mathlib; each form's own code prints a line |
| `glued.py`, `.out` | forty-nine texts with a command written straight after a number, a character, a name or a sign: what Lean does with each, and which screen sees it (the toolchain alone, no mathlib) |
| `forms_census.py`, `.out` | what the landed bodies hold: named words, then every attribute and every word at the start of a line |
| `old_and_new.py`, `.out` | the screen before and after, over every landed body file and over the forms |
| `mutants.py`, `.out` | 139 mutants of the new screen, each killed by its self-test |
| `selftest-RED.out`, `selftest-GREEN.out` | the cases on the old screen (123 of 182 fail) and on the new one (none) |
| `metaforms_census.py` | the census of 2026-12-16 for `by_elab` and `run_meta`; the two scripts above use its file walk |

**What the fourth reading changed.** The screen strips nothing any more. `forms_census.py` strips with the old screen, as before, to tell a word in a comment from one in code.

**To run again.** Put two copies beside the scripts: `git show 788a8ba6:harness/s2lean/screen.py > screen_before.py`, and the present file as
`screen_after.py`. The census scripts take the run's state directories as arguments. `forms/run.sh` takes a Lean project on the pinned versions.

**Read with care.** Five probes first printed nothing. Some were aimed at a point that the elaborator never reached, and a message
logged in a branch that then fails is taken back. They were aimed again, and print through `IO`, which is not taken back. A silent probe is not a form that does not run.
`p23` to `p27` came from a third reading and need no mathlib; `p28` to `p30` came from a fifth and `p31` to `p34` from a sixth. `run.out` is one run of all thirty-eight files.
