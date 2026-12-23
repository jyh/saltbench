# Which withheld test fails on which withheld mutant: the matrix of 2026-09-09 (put here on 2026-12-23, seat `bench`)

`harness/systems-v3/RESULT-arm-coverage-2026-09-10.md` was printed by `harness/systems-v3/arm_coverage_report.py` from a raw matrix that stood on the run box only. This table has it. Nothing was run again and no model was called.

| file | what it is |
|---|---|
| `matrix.tsv` | the 54 withheld tests (arms) of the five greenfield cards, and the mutants that each one fails on |
| `make_table.py` | the program that made it from the raw matrix, whose sha256 is in the table's header |

- **39 of the 54 arms have a number for a name.** They are withheld tests; the 15 that the RESULT names have their names. Each arm keeps its row, so every count can be made from the table.
  The rows of a task stand in the order of the withheld names, which is not the order in which the tests run.
- `harness/systems-v3/RESULT-arm-coverage-2026-09-10-tables-verify.py` runs the report's own program on this table and compares what it prints with the RESULT. It also compares the number of arms per mutant with
  `evidence/hidden-test-strength-2026-12-23/readings.tsv`, a second instrument's run: 20 of 22 the same, and the RESULT's ADDENDUM 1 says why two are not.
- **What it can not say:** that a mutant is a real fault, or that a test asks what its card promises. The suites are not public.
