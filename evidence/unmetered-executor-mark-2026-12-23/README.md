# The meter's mark `VOID(UNMETERED-EXECUTOR)`: a false alarm in both cells that have it (2026-12-23)

The meter of the Claude cells sets this mark when a cell called a sub-agent more often than there are files of sub-agents: one of them may have run without a price. Two of the 245 cells of
`evidence/v3-cost-tables-2026-09-28/claude-cost-raw.tsv` have it, and one of the two holds the plain median of block SB. Census ADDENDUM 61 said that it was open; its NOTE 1 is the answer.

- `calls.py`: reads the transcripts on the run box and says of every call whether the sub-agent it started has a file. The list of the client's folders names accounts, so it is an argument and is not here.
- `calls.tsv`: its table, one row a cell. In the two marked cells the call too many was refused by the client (`InputValidationError`, the parameter `description` missing). Every other call has a file, every file has a call, and no sub-agent called another one.
- `mark.py`: compares the two tables, the figures of the two cells in `RESULT-cost-tables-v3-2026-09-29.md` (one exact, one a bound) and the census note with them; `--selftest` plants the faults.

**The hole that this looks into:** the meter compares two totals. A sub-agent without a file and a file that belongs to no call would cancel, and no mark would be set. `calls.tsv` joins each call to its file by the sub-agent's id, and there is no such cell.

**A fork is not a second call.** The file of a sub-agent of type `fork` opens with a copy of the call that started it, with the same id: 21 of them (column `copies`). The meter counts calls in the main sessions only, so it does not count them twice.

**Limits.** That a file is there does not say that it is whole: an interrupted turn has its own mark, `VOID(UNDERSTATED)`. The meter itself is not changed here; a refused call would still set the mark in a new cell.
