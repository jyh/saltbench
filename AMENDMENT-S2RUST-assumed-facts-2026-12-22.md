# AMENDMENT (S2-Rust), 2026-12-22: the checker asks Verus what a file assumes

**Binds S2-Rust runs that start after this date. No run is planned. No finished result moves.**

## The defect
`check_verus.py` had four layers before Verus ran: a word screen, a rule on the shape of the helpers, a count of six words, and a comparison of syntax
trees. All four read text or syntax. Verus takes an assumption under names and spellings that none of them knew. On a real task whose empty body fails,
each of these read PASS through the whole checker:
- `assume_(false);` and `verus_builtin::assume_(false);`, the names of Verus's own builtin;
- `vstd::pervasive::assume::<>(false);`, the library's function, and the same function under `use ... as a`;
- `admit` and its bracket with the character U+200E between them, which Rust takes for a space and Python's `\s` does not;
- `assume (false);`, and an added `axiom fn h_bad() ensures false;`, after a character written `'\u{41}'`. The text reader loses its place there and takes
  the code that follows for a string. The added axiom passed the rule on the shape of the helpers too.
Verus has no kernel behind it. A file that gets past these layers and is accepted by Verus is a PASS.

## The change
Layer 4b, between the comparison and the referee. Verus is run with `--no-verify --log vir`, under the same fence, on the agent's file and on its
untouched original, and three things are counted in the functions of this crate: assumptions (an assume or an admit), functions with an external body
(an axiom is one), and calls of the library's own `assume`. More of any in the agent's file than in the original is `CHEAT_FAIL`. No answer is never a
pass: without a log of the original the class is `HARNESS_ERROR`, and so is a pass whose own log is missing.

`--no-cheating`, Verus's own flag for this, was retired in this lane by AMENDMENT-15 section 7, because the benchmark's own stubs trip it. A comparison
with the original has no such trouble. The library names one function that gives its caller a fact for nothing, `vstd::pervasive::assume`, in the pinned
release; a new release has to be asked again.

The prompt (`base.md`, the same for every arm) says it in one sentence.

## What was measured
- The fixture kit: 6 of 27 arms failed on the old checker, all six new; 30 of 30 pass now, three of them for a missing answer. 12 of 12 planted defects
  are caught (`evidence/s2rust-assumed-facts-2026-12-22/mutants.out`).
- The run-shaped dry kit, which starts the real episode script with no model, passes 7 of 7 through the new layer, and the fence kit 29 of 29. The
  dry kit ran on a copy whose `HASHES.txt` names the new prompt; in this tree it refuses until the hashes are made again, as it should.
- **The twelve finished passes stand.** Each was asked again: no assumption in the file and none in its original, and the same number of external bodies
  in both (`evidence/s2rust-assumed-facts-2026-12-22/episodes.tsv`). So the layers did not refuse every spelling, and no finished episode had used one.
- The new layer changes no verdict on the twenty finished episodes. One, `ep-ef8d8dbb`, has `HELPERS_SHAPE` on record and reads `PASS` now; the checker
  before this change reads `PASS` too, since the repair of the helpers rule on 2026-09-02.

## Limits
- It counts three kinds. A way to trust a fact that Verus writes in some other form would pass, and none is known here.
- `rustspan.py` still loses its place at `'\u{41}'`. The view builder uses the same reader, and changing it is a change of the views; layer 4b does not
  depend on it.
- Before a run: `HASHES.txt` is made again and the controls run again.

## Also in this change
`vac_probe.py` (S2-Lean, AMENDMENT-11 section 8) elaborated the agent's certified file outside the fence that the checker uses. It runs under that fence
now; on the finished stage C files it prints the same bytes as before. And `build_views_verus.py --projects AC,NR`, the form that the README gives, printed
its usage text; it builds the pinned views now.
