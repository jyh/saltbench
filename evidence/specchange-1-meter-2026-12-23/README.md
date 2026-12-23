# The four cells of `cells-specchange-1`, by lane and served model

`RESULT-specchange-1-2026-09-10.md` prints their tokens, dollars and cap. Its checker took the cap from `claude-cost-raw.tsv` by the cell's id alone, and that table has
the ids in another root (`cells-matrix1`, phase 1 of the same four cells): a non-author read found it on 2026-12-23. This folder has the cells themselves.

- `meter.tsv`: made by `meter.py` on the run box on 2026-12-23. One row for each cell, lane (`head` is the main session, `exec` the sub-agents) and served model. The
  tokens and dollars are those of `cell_meter.py` (export `9d873183acab`) over the transcripts; `C2_USD` is the cap in the cell's `ctl/budgets.env`, `armed_cap` and
  `end` stand in its `ctl/post-end-2.tsv`; `sessions` counts the transcript files.
- `rates.tsv`: the two rows of the meter's price table. Each row's dollars come out again from its tokens.

The sums over a cell are those of `harness/systems-v3-analysis/RESULT-tokens-table-all-roots-2026-09-10.tsv`, which another program made on 2026-09-10. All of a main
session's cache writes are one-hour writes and all of a sub-agent's are five-minute writes. The dollars are modelled at list prices; they are no invoice. The
transcripts are not in this repository.
