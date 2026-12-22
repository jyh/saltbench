# The command-hazard census (desk row NR), 2026-09-22

This directory holds a census of the cells' own `git` and `python3` invocations. The paper's limits paragraph cites it.

## ⚖️ CORRECTION, 2026-12-22: on the Gemini lane the census counted a warning as a failure
This page said that many of the cells' `git` and `python3` invocations failed. **On the Gemini lane that is false.** The census
counts a call as failed when its output holds one of five phrases or a nonzero exit code, and one of the phrases is `operation not
permitted`. On the run box
`git` and `python3` are Apple's launcher shims. Under the cells' fence a shim cannot write its cache file, says so in a line that
ends in that phrase, and then runs the tool. Two readings show it:

- **The mark is that line.** Over the 272 matrix cells of record, 862 of plain's 1,026 completed `git` calls are marked and 859 of
  the 862 lose the mark when the cache line is taken out. For salt-diet it is 2,279 of 2,347, and 2,263 of the 2,279
  (`exit-codes-streams.txt`, last table). For `python3` it is 65 of 65 and 1,103 of 1,120. The three root sets that the table
  further down quotes read the same way.
- **The client's own exit code says 0.** The streams this census reads carry no exit code; the client's conversation records do.
  Of the results that carry `git`'s cache line, plain has 857 with exit code 0 and 15 with another, and salt-diet 2,567 with 0,
  215 with another and 2 with none (`exit-codes-conversations.txt`, the rows `git` and `git+python3`).

So "hazard" below, on the Gemini lane, is the share of calls whose output carries that line. It is noise the subject reads, in
both arms, and not a breakage of `git`. The question this page was made for, whether the breakage fell harder on one arm, has no
subject on that lane. The `other` class is marked by the same line for the most part (1,230 of plain's 1,349 marks and 1,567 of
salt-diet's 2,433), because scripts call the shims too. The line had been declared for block NCA
(`AMENDMENT-O37-blockNCA-specchange-agy-2026-11-23.md`, §NCA10), and nobody had joined it to this census.

What this does not say: an exit code belongs to the whole shell call, so the 15 and the 215 are not failures of `git` one by one,
and their difference is not read as an arm effect. Whether the line changed what a subject did is not measured. The conversation
records include sub-agents, which the streams do not. The Claude lane has its own correction (census ADDENDUM 55).

**Where else this judgement is printed.** The token meter's `commands_failed`, `commands_ok` and `run_verdict` rest on the same rule, so `ERROR(NO-COMMAND-PROVEN-OK)`
says that each command's output carried a marked phrase or was empty, not that each command failed. The launcher records it and no rule drops or scores a cell by it. Level
6's result (its note 2) left open whether its pattern, 10 of 18 plain cells and no salt-diet cell, was behaviour or an artefact of the meter. In those ten cells 204 of the
207 marks are the cache line alone, and 15 more commands printed nothing (`unproven-cells.txt`): it is the line that makes the pattern.
Level 5's result (section 6, item 5) prints the same quantity and calls it no pass rate. By the client's own codes, over the cells of record, 2,908 of plain's 3,218
command results ended with code 0, and 10,826 of salt-diet's 15,255: the results that state a code or carry the cache line (12 and 69 of them carry the
line and state no code). A result with neither is in no count.

### The blocks this page had not read, over the matrix cells of record
Six Gemini blocks carry both arms, not three: levels 6, 7 and 8 do as well. The same script, unchanged, gives for `git`:

| block | cells | plain | salt-diet | difference |
|---|---|---|---|---|
| b4 | 12 | 100.0 % (n 12) | 95.3 % (n 64) | −4.7 |
| s3 | 38 | 100.0 % (n 40) | 97.9 % (n 241) | −2.1 |
| l5 | 42 | 68.7 % (n 249) | 93.9 % (n 444) | +25.2 |
| l6 | 36 | 86.5 % (n 148) | 99.7 % (n 287) | +13.2 |
| l7 | 84 | 84.7 % (n 327) | 97.1 % (n 713) | +12.3 |
| l8 | 60 | 93.6 % (n 250) | 98.2 % (n 598) | +4.6 |

Source: `agy-record-<block>.txt`. As a control the script was run again over the three root sets below, and its output equals
`agy-out-b4.txt`, `agy-out-l5.txt` and `agy-out-s3.txt` below their first line. The table is the share that carries the line.

---
*Below: the page as it stood, for the figures the paper quotes. Read "failed" and "hazard" on the Gemini lane as corrected above.*

## The instrument
`command_hazard_v3.py`, in the private harness tree (`harness/systems-v3/`). The four `agy-out-*.txt` files were
produced by the version at commit `ad4cdc5` (file sha256/16 `7d93da1b10b22022`). It reads each session stream, takes
the first executable token of every shell invocation as its CLASS (`git`, `python3`, `other`), and reports per arm
and class:

- **HAZARD**: failed invocations over completed ones, WITHIN the class. A class-local rate cannot rise just because
  an arm runs more commands. The earlier split by command count was withdrawn because the count is the confounded
  variable.
- **MIX**: the class's share of that arm's invocations.

Failure is judged differently on the two lanes. The Gemini lane (`agy`) uses the meter's own output heuristic
(`agy_meter_v3.command_failed`, imported, not copied). The Claude lane uses the client's error flag. A rate on one
lane is never compared with a rate on the other.

The arm is read from the cells-root name. A root whose arm cannot be read is reported as `UNKNOWN` and named, and
it is in neither arm's row.

## The files
| file | what | source run |
|---|---|---|
| `agy-out-all.txt` | Gemini lane, every root, 340 streams | `ad4cdc5` |
| `agy-out-b4.txt` · `agy-out-l5.txt` · `agy-out-s3.txt` | three of the Gemini blocks that carry both arms, one block each (24 · 56 · 45 streams) | `ad4cdc5` |
| `agy-pooled-2026-09-22.tsv` | Gemini lane pooled, an earlier run the same morning (09:23) | the working copy before `8d413ae` |
| `agy-record-<block>.txt` (six) | 2026-12-22: the matrix cells of record of each block, 272 streams | `ad4cdc5` |
| `exit-codes-streams.txt` · `exit-codes-conversations.txt` | 2026-12-22: the marks against the cache line, and the client's exit codes | the two scripts of the same names, beside `ad4cdc5`'s |
| `unproven-cells.txt` | 2026-12-22: the cells of record with no command "proven ok", and what marked their commands | `unproven_cells.py`, beside `ad4cdc5`'s |
| `claude-pooled-2026-09-22.tsv` | Claude lane pooled | the working copy committed as `8d413ae` (09:27) |

The two Gemini pooled readings differ slightly (plain `git` 986 vs 972 completed invocations), and both give
81.4 %. The paper quotes `agy-out-all.txt`.

**Edited for publication:** in the four `agy-out-*.txt` files, the home-directory prefix of the `glob:` on line 1
was replaced by `~/`. Nothing else was changed. The originals' sha256/16: all `83fd5de0dc07093a`, b4
`7c6e9d1ab6d40d15`, l5 `27c768871d02e1a7`, s3 `9ee49ea716291d8d`.

## What it shows, and what it does not
`git` hazard, salt-diet minus plain, in percentage points:

| reading | plain | salt-diet | difference | file |
|---|---|---|---|---|
| Gemini, pooled | 81.4 % | 96.7 % | +15.3 | `agy-out-all.txt` |
| Gemini, block b4 | 100.0 % (n 29) | 96.7 % (n 302) | −3.3 | `agy-out-b4.txt` |
| Gemini, block l5 | 63.3 % (n 289) | 94.3 % (n 511) | +31.0 | `agy-out-l5.txt` |
| Gemini, block s3 | 100.0 % (n 58) | 97.6 % (n 254) | −2.4 | `agy-out-s3.txt` |
| Claude, pooled | 91.1 % (n 775) | 92.9 % (n 1,614) | +1.8 | `claude-pooled-2026-09-22.tsv` |

For comparison, the `other` class (every command that is not `git` or `python3`):

| reading | plain | salt-diet | file |
|---|---|---|---|
| Gemini, pooled | 61.2 % (n 2,284) | 30.4 % (n 8,011) | `agy-out-all.txt` |
| Claude, pooled | 89.4 % (n 3,039) | 83.2 % (n 7,024) | `claude-pooled-2026-09-22.tsv` |

On the Gemini lane `git` and `python3` fail far more often than `other`, so a tool-specific breakage shows (⚠️ corrected above:
the tool-specific thing is the shims' cache line). On the Claude
lane, where the client's error flag is the measure, every class reads between 83 and 93 %, so that file cannot separate a
breakage of `git` from the rest. kent's read of PR #351 (rider 1) raised this.

The pooled Gemini row also holds roots that carry only one arm. Of the three blocks read here that carry both, one (l5)
shows a large gap and the other two show a small gap the other way, against a plain arm whose `git` invocations
all failed (29 of 29 and 58 of 58), so those two sit at a ceiling and are not a vote. The Claude lane's per-block reading was taken
on 2026-09-22 but its output was not kept, so only the pooled Claude row is on file. **So no arm difference
in `git` hazard is established on either lane, and the question NR asks stays open.** No census of the existing
streams can settle it.

The `other` class (49 to 83 % of an arm's invocations in these blocks) has a lower hazard under salt-diet in all
three Gemini blocks read here (b4 23.9 vs 70.5 %, l5 34.3 vs 85.2 %, s3 30.3 vs 61.5 %). `other` is a mixed class whose composition differs by arm, so that difference is a question
about composition, not evidence of a hazard effect.

These files declare no arm effect. Rows marked `!` have fewer than 20 completed invocations and are anecdotes.

⚠️ **Corrected 2026-12-21.** This page said that b4, l5 and s3 are "the three" Gemini blocks with both arms. They are three of six: levels 6, 7 and 8 have
cells of record in both arms too (`../o37-agy-tmpclaude-2026-11-15/cellmap-join.tsv`, column `stream_families`), and no per-block reading of them had been taken here. So the
per-block table above covers half of those blocks. (Read 2026-12-22: the table at the top of this page.) The pooled figures and the conclusion do not move. Found by a non-author reader of the paper.
