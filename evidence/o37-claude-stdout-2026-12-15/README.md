# O37: from 2026-10-17, in the Claude lane, most `cat` calls failed and python3 mostly printed nothing when a command's output went straight to the agent (2026-12-15)

**Finding.** Claude Code keeps each Bash command's output in a file under `/tmp/claude-<uid>/`, and the Claude cells' fence denies `/tmp`
(the same denial as census ADDENDUM 55, `evidence/o37-claude-exitcode-2026-12-15/`). A program that examines its own stdout before it writes is
refused. When a command's output went straight to the client's file, most plain `cat FILE` calls failed with `cat: stdout: Operation not permitted`, and the
developer tools' python3 mostly printed nothing and exited 0, with no message. A command whose output was piped or redirected (`… 2>&1 | tail -3`)
was not affected. The cells' own `bin/declare` is a python3 script, so a direct
`bin/declare landing …` printed no receipt. It holds in both arms, in every Claude-lane cell from 2026-10-17 on, and in none before.

**The cause, driven.** ADDENDUM 55's `drive/` (the pinned clients 2.1.259 and 2.1.280 against a mock of the Messages API on the loopback, no model,
no spend) shows it in its results 9, 11 and 13; with `CLAUDE_CODE_TMPDIR` set to a directory the fence allows (its second setting) both print. The
x86 lane's cells ran with it set inside the cell (`harness/systems-x86/RESULT-x86-crc32-claude-none-2026-09-26.md`, its TMPDIR confound); the v3
cells were kept in the pilot's environment by a harness decision of 2026-09-25, so they never had it. **Why by 2026-10-17:** the run box moved from macOS 15.8.1 to 27.0.1 on 2026-10-03 (`catcause.sh`, `catcause.out`: its install history and
the fences, which deny `/tmp` the same way on both sides; its third section, one cell's launch environment on each side, printed nothing). By day (`stdout-census.out`): v3 cells 2026-09-25 to 10-01 (macOS 15), 0 cat errors in 615 calls;
x86-lane cells on 2026-10-05 and 10-06 (macOS 27, the variable set), 0 in 60; v3 cells on 2026-10-17 (macOS 27, not set), 29 in 35. ⚠️ The OS half is an inference from those dates: no macOS 15 box was driven, and
no `cat` call by a cell without the variable falls between 2026-10-01 and 10-17, so the records date the start only to that window.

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
project has results in both eras. One row per cell project from 2026-10-17, by block and arm: `stdout-cells.tsv` (279 projects, 23 blocks; two of the 279,
named `…f4mut-r273` and `…o90net-r242`, are copies made for a test, not cells of their own). The drive explains a call that failed. Why the others in the right-hand column did not is not
explained: 204 of the 1,138 cat calls carry no such error (28 of them ended 0, and all 28 printed; for the other 176, which ended otherwise, whether they
printed is not recorded), and 163 of the 490 python3 calls printed.

## Did it move a landing, an end or a cost? (`decljoin.py`, `decljoin.out`)
The REAL `bin/declare landing|done` calls, 830 of them (the command word parsed, so a `grep` or `echo` that mentions it is not a call), each joined to its own
cell's record (the calls of 2 more sessions, whose cell repo could not be read, are not among the 830, and their number was not kept): a `landed-N` tag whose commit time lies inside the call's window, or a `.seat/declare.log` refusal there; then the session's `ctl/end-<p>`.
- **No landing and no end moved, in the sessions joined.** A session that never called `bin/declare` is not among them (Limits). From 2026-10-17, 8 sessions met a refused landing they were not shown; all 8 landed by a later call and ended LANDED.
  The one session from 2026-10-17 that ended unlanded after a refusal (CAP-COST) was shown it, as were the two of before 2026-10-06 (one CAP-COST, one DONE). Every joined session with a real call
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
its output carries a terminal's `\r\n` line ends). From 2026-10-17, over 23,449 command results: `cat: stdout: Operation not permitted` 0 times, and 0 in any of the 52,900 tool results
read, commands or not; python3 exit 0 with nothing printed, 0 of 770; `bin/declare` exit 0 with nothing printed, 0 of 883. Of 198 cat calls that exited 0, 3 printed
nothing, all three `bin/bus --help || cat bin/bus`, where the first command succeeded and cat did not run. 257 results carry no exit line (218 of them a
background task's notice). Before 2026-10-17 its older records do not pair call to result reliably, so nothing is claimed for that era.

## Controls, each shown able to fail
- The join against every receipt the subject could see: SHOWN landed → RECORD LANDED 459 of 459 (to 2026-10-06) and 157 of 157 (from 2026-10-17); SHOWN
  REFUSED → REFUSED 97 of 97 and 33 of 33; `done` 5 of 5. `mutants.sh`, `mutants.out`: declare.log's local time read as UTC, 130 visible receipts disagree,
  KILLED; the window ended before the call, 744, KILLED; the script as published, 0.
- From the record's side, where a missed call would print nothing: from 2026-10-17, 240 of 245 landing tags (a copied repo's included) and 51 of 51 refusals lie
  inside a call found (matched on the kind and the second, not on the cell, so a record could count through another cell's of the same second);
  the 5 are the O90 stage-2 cells, which land by `../land`, a bash script that prints with `echo`; all 7 of their land calls showed their line
  (`o90land.py`, `o90land.out`). Before 2026-10-06, 560 of 561 and 120 of 120 (the one is a declare run in the background and read back by `cat`).
- The parser: `parse_check.py` 23 of 23 and `outs_check.py` 9 of 9 (`parser-checks.out`); the heredoc, multi-line quote and `timeout`/`nice`/`env` shapes
  each failed first, and the first version missed 310 printed receipts (`timeout 580 bin/declare …`, and reads of declare's own source).
- The price: `pricecheck.sh`, 4 of 4 single-session cell projects, this script's COST and T EQUAL `cell_meter.py`'s own (`pricecheck.out`).
- The reach, derived from the cells (`coverage.py`, `coverage.out`): of 318 Claude-lane cell phases ended from 2026-10-17, 302 belong to a cell repo the census
  holds transcripts of (counted by repo, not phase by phase; a landing in a phase it missed would show in the control above as a tag with no call); the 16
  without are one root's reader cells, all ended after the census was taken.
- The 13 RESULT files' limits: `limits.py` writes each from `stdout-cells.tsv` and `decljoin.out`, and `--check` reads each file against its own (`limits.out`:
  `--selftest`, five plants each refused by name, then `--check`).

## Limits
- **Not joined: every session that never called `bin/declare`,** and with them nearly every one the cost cap stopped: of the 41 census phases that ended
  CAP-COST from 2026-10-17 (`coverage.out`), 1 is among the sessions read (`decljoin.out`, END KIND). Also the 16 reader phases above, and 2 sessions with a call
  and no readable cell repo. "No landing and no end moved" says nothing about any of them, and whether the fault moved a capped end is NOT measured.
- **The two arms were not hit alike** from 2026-10-17, plain against salt-diet: a cat error in 6.5 % against 3.9 % of Bash results; python3 ended 0 and printed
  nothing 176 of 250 against 132 of 210; first landing silent in 41 of 129 against 16 of 82 sessions. Whether that moved a comparison is NOT measured.
- **One RESULT compares across the fault:** `RESULT-O37-aeneas-lzw-2026-11-09.md` (its Lean cells under it, both its comparison sets before it).
- 4 silent calls are UNMATCHED (no tag and no refusal inside the window); each session ended LANDED. Read as a declare that exited before writing any
  record; not driven. 6 commands needed the regex fallback. A `done` call is classed by its end
  file, not by time (5 calls). A declare inside `( … ) | tail` is classed direct.
- What the subjects did when `cat` or python3 printed nothing, other than after a landing, is NOT measured, nor whether any outcome moved through it.
- The method's own scripts that print through python3 are not read here.

**Decided by the harness (2026-12-15):** a block already running keeps its condition and states this limit; a Claude-lane block registered from
2026-12-15 on sets `CLAUDE_CODE_TMPDIR` to the cell's own directory and names it in its registration.
**Corrected 2026-12-22:** the cell's own directory gives the output back, and not the exit status: its path is too long. The client keeps to the directory only while
`<dir>/claude-<uid>` is at most 44 bytes (`../o37-claude-exitcode-2026-12-15/README.md`, the correction of 2026-12-21). So a registration names a short directory for each cell.

**Regenerate** (on the run box, read-only, no spend): `METER=<the release export>/harness/systems-v3 bash run_all.sh <census-exitcode.tsv> <config dir>...`.
