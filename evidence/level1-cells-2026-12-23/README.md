# Level 1's cells, read again on 2026-12-23 (seats `paper` and `bench`)

`harness/systems-v3/RESULT-per-cell-table-levels-1-and-4-2026-09-14.md` was written from the cells on the run box and from the scorer's output, and for level 1 neither was in this repository. These files are what its blocks and tables
need. No model was called, no suite was run again, and nothing was written to a cell. Level 4's are in `evidence/level4-cells-2026-12-23/`.

| file | what it is |
|---|---|
| `cells.tsv` | the 49 cell directories of the 18 roots of level 1, from each cell's own receipts: how it ended, its turns, its tokens, its commands. 45 have a meter; the 4 that never fired have a dash for each value |
| `scores/` | the scorer's own output of 2026-09-13, one file for each root that it scored, as it was written |
| `read_level1.py` | the program that made the first |

`harness/systems-v3/RESULT-per-cell-table-levels-1-and-4-2026-09-14-tables-verify.py` makes the result's tables, counts and provenance again from them. Every row came out equal. ERRATUM 1 in the result says what did not hold in the sentences beside them.

- `run_verdict` has a dash in 41 of the 45 meters: they were written before the field was. The four top-ups have it.
- The run box has two more folders with a root's name and a word behind it (`ABORTED-unfired`, `UNFIRED-credential-refusal`). No cell in them ran. `read_level1.py` refuses a root with a cell that ran and that its list does not name.
- The counts of commands have one source, `cells.tsv`, and are compared with nothing else.
