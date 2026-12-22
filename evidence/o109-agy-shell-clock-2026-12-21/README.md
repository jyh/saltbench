# The Gemini lane's time per shell command: it does not pay the fence per command (2026-12-21)

**Why.** On the Claude lane each shell command pays the cells' own fence (`evidence/o37-fence-wall-2026-12-21/`, on its own pull request): a command that does no work
took 0.2 to 1.0 s in September and about 4 s in November, the same in both arms. The wall-time comparison between the arms needs to know whether the Gemini lane pays the same.

**Finding.** It does not. A shell command of one line that does no work (`ls`, `cat`, `grep` and the like, 11,432 calls) took **0.27 s on average in the plain arm and 0.22 s in
the salt arm**, and between 0.19 and 0.60 s in every month and arm. All shell calls together, real builds and proofs included, are 3.4 % of the wall.
```
  month     arm    cells   shell calls  mean s   of wall   no-work calls  mean s   file calls  mean s
  2026-09   plain    272       6,779    0.40       2.8%       1,457    0.20       4,222    0.17
  2026-09   salt     241      29,995    0.35       1.6%       7,012    0.19       8,590    0.18
  2026-10   plain    133       4,357    1.02       4.0%         516    0.28       3,708    0.63
  2026-10   salt     135      11,005    0.99       3.8%       1,115    0.30       6,471    0.40
  2026-11   plain    127       3,591    1.42       6.0%         453    0.46       3,365    0.68
  2026-11   salt     111       7,563    1.62       6.7%         865    0.39       4,004    0.53
  2026-12   plain     18         327    2.86       5.1%           4    0.25         743    0.98
  2026-12   salt      19         687    3.66       6.7%          10    0.60         690    1.16
```
**Why the lanes differ** (a reading of how each is launched, not a measurement): the Claude client starts a new sandbox for every shell command, with the cell's whole deny list;
on this lane the client itself runs inside one sandbox, started once.

**Control.** `read_file` and `view_file`, tool calls with no shell, take 0.17 to 1.16 s on average (the last pair of columns). A no-work shell command is slower than they are by at
most 0.03 s in any month and arm, and in most it is faster.

**How.** `agy_clock.py`, read only, on the run box, over all 1,056 cells of this lane that have a transcript. A call is paired with its result by the step index that the client writes,
and never by its place in the file. A call's seconds are its own result's `Completed At` minus `Created At`. The run stops if any call is paired with another tool's result: 0 of
96,097 timed calls. `agy-clock.out` is the table above; `agy-clock.tsv` has one row per cell.

**Corrected on 2026-12-22, after a first reader.** The first version paired each result with the oldest call still waiting. In 336 of 2,118 transcripts the records are not in step order, and in some
September ones a result is missing, so later pairs were shifted. It also counted a command of several lines as one that does no work when its first word was `echo` or `cat`: 445 of
11,811. Its two means were 0.28 and 0.27 s. The finding is the same.

**Limits.**
- The stamps are whole seconds, so only means over many calls say anything. December has 14 no-work calls, and its two means say nothing.
- 1,703 shell calls went to the background and 331 calls have no result in the transcript (all in September); neither is in a mean.
- The population is every cell with a transcript, and not the cells of record: 39 of them stand in roots named as pilot, battery, preserved, halted or void.
- Shell seconds include workers' transcripts, and the wall is that of the transcripts a user's message opens, so the share reads high where workers ran side by side.
- The mean of ALL shell calls rises from September to December with the problems and blocks of each month. No arm comparison is drawn from it.
- 120 cells of the lane have no transcript.
