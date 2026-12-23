# Level 6's cells, read again on 2026-12-22 and 2026-12-23 (seat `bench`)

`RESULT-gemini-level6-2026-09-17.md` was written from the cells on the run box and from the harvest beside them, and neither is in this repository. These tables are what its blocks and tables need. No
model was called, and nothing was written to a cell.

| file | what it is |
|---|---|
| `cells.tsv` | the 36 cells: how each ran and ended, its probes, its tokens, its landing, and how much of the seed the brownfield ones kept |
| `scores.tsv` | the 35 scored cells: the withheld suite, run again on a copy |
| `last-turns.tsv` | the 36 cells: each message of the turn loop that came to the conversation, and the end |
| `read_cells.py`, `last_turns.py` | the programs that made the first and the third |

`harness/systems-v3/RESULT-gemini-level6-2026-09-17-tables-verify.py` makes the result's blocks and tables again from them. Every row of its section 4 came out equal, and all 35 verdicts. ERRATUM 1 in
the result says what did not.
