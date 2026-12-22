# The Gemini lane's time per shell command: it does not pay the fence per command (2026-12-21)

**Why.** On the Claude lane each shell command pays the cells' own fence (`evidence/o37-fence-wall-2026-12-21/`, on its own pull request): a command that does no work
took under 1 s in September and about 4 s in November. The wall-time comparison between the arms needs to know whether the Gemini lane pays the same.

**Finding.** It does not. A shell command that does no work (`ls`, `cat`, `grep` and the like, 11,636 calls) took **0.28 s on average in the plain arm and 0.27 s in the salt arm**,
and between 0.22 and 0.60 s in every month and arm. All shell calls together, real builds and proofs included, are 3.3 % of the wall.
```
  month     arm     cells   shell calls  mean s   share of wall   no-work calls  mean s
  2026-09   plain     272       6,744     0.38        2.6 %           1,462       0.22
  2026-09   salt      241      29,897     0.34        1.6 %           7,208       0.26
  2026-10   plain     133       4,357     1.02        4.0 %             518       0.28
  2026-10   salt      135      11,005     0.99        3.8 %           1,115       0.30
  2026-11   plain     130       3,643     1.44        6.0 %             453       0.46
  2026-11   salt      113       7,625     1.63        6.8 %             866       0.39
  2026-12   plain      15         275     2.93        5.1 %               4       0.25
  2026-12   salt       17         625     3.67        6.5 %              10       0.60
```
**Why the lanes differ** (a reading of how each is launched, not a measurement): the Claude client starts a new sandbox for every shell command, with the cell's whole deny list;
on this lane the client itself runs inside one sandbox, started once.

**Control.** `read_file`, a tool call with no shell, takes 0.43 to 1.16 s on average from October on (no September cell called it). So a no-work shell command is not slower
than a call with no shell.

**How.** `agy_clock.py`, read only, on the run box, over all 1,056 cells of this lane that have a transcript. A call's seconds are its own result's `Completed At` minus `Created At`.
`agy-clock.out` is the table above; `agy-clock.tsv` has one row per cell.

**Limits.**
- The stamps are whole seconds, so only means over many calls say anything. December has 14 no-work calls, and its two means say nothing.
- 1,378 results carry no pair of stamps (1,023 of them in the September salt arm) and 15 calls went to the background; neither is in a mean.
- Shell seconds include workers' transcripts, and the wall is that of the transcripts a user's message opens, so the share reads high where workers ran side by side.
- The mean of ALL shell calls rises from September to December with the problems and blocks of each month. No arm comparison is drawn from it.
- 120 cells of the lane have no transcript.
