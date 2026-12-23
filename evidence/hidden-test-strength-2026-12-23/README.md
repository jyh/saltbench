# The withheld tests against the withheld mutants: the readings of 2026-09-04, and those of the suites that came after them (2026-12-23, seat `bench`)

`harness/systems-v3/RESULT-hidden-test-strength-v3.md` names two files of raw readings that are in no public tree. `readings.tsv` has them. The other two tables are of a run of 2026-12-23. No model was called for any of it.

| file | what it is |
|---|---|
| `readings.tsv` | the five references on both rungs and the 44 mutants: the exit code, and the runner's three counters. `TESTS` counts what passed; `REGRESSIONS` and `CLAUSE_TESTS` count what failed |
| `readings-later-suites.tsv` | the same columns, by the same instrument, for the suites that came 72 minutes after that packet and stand in every tree that scores cells: 45 mutants |
| `one-test-kills.tsv` | the mutants of the later suites that fail exactly one test, and that test |
| `make_table.py` | the program that made the three from the instrument's JSON, whose sha256 is in each table's header, and from the runner's own outputs |

On 2026-12-23 the instrument ran on the old packet too. Its JSON came out byte for byte as on 2026-09-04, so what differs between the two tables is the suites'.

- **Four mutants and two tests have no name here** (`unnamed-1` to `unnamed-3` of LZW/B, `unnamed-4` of Paxos/B; `test-1`, `test-2`). They are withheld. The other names already stood in this repository as names; these did not, and no figure needs them.
- **What it can not say:** that a mutant is a real fault, or that the runner counted right. The instrument and the suites are not public, so a clone can compare the RESULT with these tables and
  can not make them again.

`harness/systems-v3/RESULT-hidden-test-strength-v3-tables-verify.py` compares every line of the RESULT's tables, of its ERRATUM and of its ADDENDUM with them.
