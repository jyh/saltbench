# The withheld tests against the withheld mutants: the readings of 2026-09-04 (put here on 2026-12-23, seat `bench`)

`harness/systems-v3/RESULT-hidden-test-strength-v3.md` names two files of raw readings that are in no public tree. This table has them. Nothing was run again and no model was called.

| file | what it is |
|---|---|
| `readings.tsv` | the five references on both rungs and the 44 mutants: the exit code, and the runner's three counters. `TESTS` counts what passed; `REGRESSIONS` and `CLAUSE_TESTS` count what failed |
| `make_table.py` | the program that made it from the instrument's JSON, whose sha256 is in the table's header |

- **Three mutants of LZW/B have no name here** (`unnamed-1` to `unnamed-3`). The mutants are withheld. The other names already stood in this repository; these three did not, and no figure needs them.
- **What it can not say:** that a mutant is a real fault, or that the runner counted right. The instrument and the suites are not public, so a clone can compare the RESULT with this table and
  can not make the table again.

`harness/systems-v3/RESULT-hidden-test-strength-v3-tables-verify.py` compares every line of the RESULT's tables, and of its ERRATUM, with it.
