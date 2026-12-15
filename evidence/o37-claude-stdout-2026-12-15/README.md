# O37: from 2026-10-17, in the Claude lane, `cat` failed and python3 printed nothing whenever a command's output went straight to the agent (2026-12-15)

**Finding.** Claude Code keeps each Bash command's output in a file under `/tmp/claude-<uid>/`, and the Claude cells' fence denies `/tmp`
(the same denial as census ADDENDUM 55, `evidence/o37-claude-exitcode-2026-12-15/`). A program that examines its own stdout before it writes is
refused. When a command's output went straight to the client's file, plain `cat FILE` failed with `cat: stdout: Operation not permitted`, and the
developer tools' python3 printed nothing and exited 0, with no message. A command whose output was piped or redirected (`… 2>&1 | tail -3`)
was not affected. The cells' own `bin/declare` is a python3 script, so a direct
`bin/declare landing …` printed no receipt. It holds in both arms, in every Claude-lane cell from 2026-10-17 on, and in none before.

**The cause, driven.** ADDENDUM 55's `drive/` (the pinned clients 2.1.259 and 2.1.280 against a mock of the Messages API on the loopback, no model,
no spend) shows it in its results 9, 11 and 13; with `CLAUDE_CODE_TMPDIR` set to a directory the fence allows (its second setting) both print. The
x86 lane's cells ran with it set inside the cell (`harness/systems-x86/RESULT-x86-crc32-claude-none-2026-09-26.md`, its TMPDIR confound); the v3
cells were kept in the pilot's environment by a harness decision of 2026-09-25, so they never had it. **Why 2026-10-17:** the run box moved from macOS 15.8.1 to 27.0.1 on 2026-10-03 (`catcause.sh`, `catcause.out`: its install history and
the fences, which deny `/tmp` the same way on both sides). By day (`stdout-census.out`): v3 cells 2026-09-25 to 10-01 (macOS 15), 0 cat errors in 615 calls;
x86-lane cells on 2026-10-05 and 10-06 (macOS 27, the variable set), 0 in 60; v3 cells on 2026-10-17 (macOS 27, not set), 29 in 35. ⚠️ The OS half is an inference from those dates: no macOS 15 box was driven.

## How often (`stdout_census.py`, over exactly ADDENDUM 55's census: 3,402 transcripts, `census-exitcode.tsv` there; `stdout-census.out`)
The last command of a Bash call, its output to the client (no redirect); "ended 0" = the call ran to its end (ADDENDUM 55's teardown line):
```
                                         to 2026-10-06              from 2026-10-17
  cat: a stdout error / calls            0 of 3,439                 934 of 1,138
  python3, ended 0: printed nothing      0 of 1,414                 327 of 490
  bin/declare, ended 0: printed nothing  0 of 97                    42 of 43
  bin/rt, ended 0: printed nothing       0 of 395                   3 of 14
```
Bash results with a cat error anywhere, from 2026-10-17: plain 657 of 10,174 (6.5 %), salt-diet 569 of 14,647 (3.9 %); before, 0 in every arm. No cell
project has results in both eras. One row per cell project from 2026-10-17, by block and arm: `stdout-cells.tsv` (279 projects, 23 blocks).

## Did it move a landing, an end or a cost? (`decljoin.py`, `decljoin.out`)
Every REAL `bin/declare landing|done` call, 830 of them (the command word parsed, so a `grep` or `echo` that mentions it is not a call), joined to its own
cell's record: a `landed-N` tag whose commit time lies inside the call's window, or a `.seat/declare.log` refusal there; then the session's `ctl/end-<p>`.
- **No landing and no end moved.** From 2026-10-17, 8 sessions met a refused landing they were not shown; all 8 landed by a later call and ended LANDED.
  The one session from 2026-10-17 that ended unlanded after a refusal (CAP-COST) was shown it, as one was before 2026-10-06. Every session with a real call
  from 2026-10-17 ended LANDED (211), CAP-COST (1) or EXIT-FORCED (2, both after a landing they were shown).
- **Work after a landing.** After a silent landing, 55 of 57 sessions went on working (median one more tool call, at most six); after a shown landing, 0 of
  156 (and 0 of 459 before 2026-10-06). Two declared again and landed again; each second landing differs from the first only by declare's own BUS.md line,
  so the code is the same. All 57 ended LANDED.
- **Its cost** is in the cost of record (a block's `final_COST` is read after the client exits). Priced by the harness's own `cell_meter.py` (sha256/16
  `faf81afbbd7062c0`, the release export's, rates `c091cf50eab8294f`), against the shown sessions of the same block and arm: plain $1.33 over 41 sessions
  (1.7 % of their $79.66), salt-diet $2.13 over 16 sessions (1.0 % of $210.93). An estimate: some blocks have one or two shown sessions. ⚠️ Pooled across
  blocks the comparison is confounded (54 of the 57 silent landings are in the S blocks NCS NFS TS TWS WCS WS; each of them that has a RESULT names
  claude-sonnet-5), so only the within-block figure
  reads the effect.
- **The mechanism, in the cells:** a declare whose output went straight to the client was silent 62 of 63 times from 2026-10-17 (3 of 117 before, by redirect);
  piped or redirected, it was shown 189 of 202 times.

## The agy lane (`agycensus.py`, `agycensus.out`)
The same census in the agy client's own records (each cell's brain transcripts; that client reports a command's exit code and output itself, and
its output carries a terminal's `\r\n` line ends). From 2026-10-17, over 23,449 command results: `cat: stdout: Operation not permitted` 0 times, and 0 in any of the 52,900 results paired
or not; python3 exit 0 with nothing printed, 0 of 770; `bin/declare` exit 0 with nothing printed, 0 of 883. Of 198 cat calls that exited 0, 3 printed
nothing, all three `bin/bus --help || cat bin/bus`, where the first command succeeded and cat did not run. 257 results carry no exit line (218 of them a
background task's notice). Before 2026-10-17 its older records do not pair call to result reliably, so nothing is claimed for that era.

## Controls, each shown able to fail
- The join against every receipt the subject could see: SHOWN landed → RECORD LANDED 459 of 459 (to 2026-10-06) and 157 of 157 (from 2026-10-17); SHOWN
  REFUSED → REFUSED 97 of 97 and 33 of 33; `done` 5 of 5. `mutants.sh`, `mutants.out`: declare.log's local time read as UTC, 130 visible receipts disagree,
  KILLED; the window ended before the call, 744, KILLED; the script as published, 0.
- From the record's side, where a missed call would print nothing: from 2026-10-17, 240 of 245 landings and 51 of 51 refusals lie inside a call found;
  the 5 are the O90 stage-2 cells, which land by `../land`, a bash script that prints with `echo`; all 7 of their land calls showed their line
  (`o90land.py`, `o90land.out`). Before 2026-10-06, 560 of 561 and 120 of 120 (the one is a declare run in the background and read back by `cat`).
- The parser: `parse_check.py` 23 of 23 and `outs_check.py` 9 of 9 (`parser-checks.out`); the heredoc, multi-line quote and `timeout`/`nice`/`env` shapes
  each failed first, and the first version missed 310 printed receipts (`timeout 580 bin/declare …`, and reads of declare's own source).
- The price: `pricecheck.sh`, 4 of 4 single-session cell projects, this script's COST and T EQUAL `cell_meter.py`'s own (`pricecheck.out`).
- The reach, derived from the cells (`coverage.py`, `coverage.out`): of 318 Claude-lane cell phases ended from 2026-10-17, 302 are in the census; the 16
  without are one root's reader cells, all ended after the census was taken.

## Limits
- 4 silent calls are UNMATCHED (no tag and no refusal inside the window); each session ended LANDED. Read as a declare that exited before writing any
  record; not driven. 6 commands needed the regex fallback; 2 sessions with a call have no readable cell repo. A `done` call is classed by its end
  file, not by time (5 calls). A declare inside `( … ) | tail` is classed direct.
- What the subjects did when `cat` or python3 printed nothing, other than after a landing, is NOT measured, nor whether any outcome moved through it.
- The method's own scripts that print through python3 are not read here.

**Decided by the harness (2026-12-15):** a block already running keeps its condition and states this limit; a Claude-lane block registered from
2026-12-15 on sets `CLAUDE_CODE_TMPDIR` to the cell's own directory and names it in its registration.

**Regenerate** (on the run box, read-only, no spend): `METER=<the release export>/harness/systems-v3 bash run_all.sh <census-exitcode.tsv> <config dir>...`.
