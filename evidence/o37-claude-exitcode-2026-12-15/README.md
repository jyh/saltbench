# O37: in the Claude lane, most SUCCESSFUL shell commands reached the subject as `Exit code 1` (2026-12-15)

**Finding.** The Claude cells' fence denies the host's shared `/tmp`. After a Bash command succeeds, Claude Code's own wrapper writes the
shell's directory to `/tmp/claude-<uid>/cwd-<x>`; the fence refuses that write, and the refusal becomes the call's exit status. So the
subject sees `Exit code 1`, flagged as an error, followed by the command's real output and one line, `zsh:1: operation not permitted:
/tmp/claude-<uid>/cwd-<x>`. A command that really fails never reaches that write: it shows its own exit code and no such line.
The refused write itself was on record here as a declared, arm-identical cost (`harness/systems-x86/RESULT-x86-crc32-claude-none-2026-09-26.md`, the TMPDIR
confound), but not that it replaces the exit status. That had been noticed twice while reading single cells, in September and on 2026-12-04, and was
not carried into this repository; the cause, the control and the count by arm are new here.

**The cause, driven** (`drive/`). The pinned clients, 2.1.259 (the matrix's) and 2.1.280, were run against a mock of the Messages API on the
loopback that hands back thirteen commands of known exit status and output, with the cells' sandbox keys and a hand-written denial of the shared
`/tmp` (not a cell's rendered fence). No model, no credential, no spend. `drive/exitcode-client-2.1.259.out` and `-2.1.280.out`, each headed by
its client's own version and hash, read the same: with `/tmp` denied, `true` and `echo ok` read `Exit code 1`;
`false` reads `Exit code 1` without the line; `(exit 3)` reads `Exit code 3`; a `grep` that matches is not flagged, because the client treats
exit 1 from `grep` as "no match", but the line is there. The control, the same with `/tmp` not denied, reports all thirteen correctly.

**A second effect, seen in the same drive and NOT counted here.** Results 9, 11 and 13: with `/tmp` denied, `cat f` and `true | cat` fail with
`cat: stdout: Operation not permitted` and no teardown line, and the developer tools' `python3` prints nothing at all and exits 0. The client
keeps each command's output file under `/tmp/claude-<uid>/`, and these programs examine their own stdout before they write. With
`CLAUDE_CODE_TMPDIR` set to an allowed directory both print (the drive's second setting); the exit status is lost all the same. In the cells it
appears only from 2026-10-17 on, so in none of the 259 rows below. Its count, by date, block and arm, is census ADDENDUM 56
(`evidence/o37-claude-stdout-2026-12-15/`).

**How often** (`census_exitcode.py`, read-only on the run box, over every Claude-lane session transcript of a cell, sub-agent transcripts
included: 3,402 at 02:44 PST on 2026-12-15, when other cells were still starting on the box; results of Bash calls only). D = the line is there, so the command succeeded; D and exit1 = it succeeded and read as failed:
```
  all transcripts (census-exitcode.out)      bash results 76,535    D 68,865    D and exit1 59,608
```
Joined to the matrix's Claude DONE rows (`join_exitcode.py`, the join of `evidence/o37-claude-gate-mkdtemp-2026-11-15/`, cell map of
2026-09-27; one row per condition-row in `exitcode-join.tsv`, sums in `exitcode-join.out`). Every one of the 259 rows has it. A cell that serves two rows
is counted in both (23 Opus cells); each cell once, the Opus shares are 88.6 % and 90.6 % (`exitcode-join.out`, second table):
```
  model            arm        rows   bash results   succeeded (D)   read as failed   of the succeeded
  claude-opus-5    plain       65        7,994          7,239           6,380             88.1%
  claude-opus-5    salt-diet   66        8,712          8,158           7,377             90.4%
  claude-sonnet-5  plain       68        3,192          2,878           2,638             91.7%
  claude-sonnet-5  salt-diet   60        8,811          8,127           6,410             78.9%
```
The rest of the succeeded are `grep`-like commands (`lastword.out`, over the same transcripts:
9,198 of the 9,257 unflagged D results end in one, 29 of the 59,608 flagged ones do).

**What the subjects did with it.** (1) The very next Bash call repeats the same command after a false failure in 0.27 % (Opus plain), 2.41 %
(Opus salt-diet), 2.39 % (Sonnet plain) and 5.65 % (Sonnet salt-diet) of them; after any other result, in 0.62 %, 0.45 %, 2.53 % and 3.96 %
(`exitcode-join.out`, last two columns). A repeat is not always a retry: polling a long build repeats too. (2) `notes-census.out`: in 66 of the
108 Opus cells a note the SUBJECT wrote (`BANK.md`, `memory/`) names the line, and in 61 the text beside it also speaks of the exit status
(for example *"judge a command by its OUTPUT, not its exit code"*); in 2 of the 128 Sonnet cells. No file the harness gives a cell names it.
The search is for the path (`/cwd-`) in the cell's top-level and `memory/` Markdown files: a note that says it in words only, or elsewhere, is missed.

**Not established.** That any outcome, cost or landing moved, or the sign of it. That a subject with no such note was misled. Whether the
method's own tools, which the salt-diet arm runs more often, were read by exit status or by what they print. Anything about the agy lane, which
runs another client under another fence. The share differs by arm within Sonnet (91.7 % and 78.9 %) because the salt-diet cells end more
commands in `grep`; that is a reading of the counts, not a test.

**Limits.** The join covers DONE rows of the 2026-09-27 cell map; the later Claude blocks are in `census-exitcode.tsv` by project name and show
the same. A zero exit that the wrapper does not see (`exit 0`) prints no line and is not counted as succeeded. The text beside a note was
matched by words within 300 characters, not read one by one.

**The two census scripts take the config dirs to read as arguments** and refuse if none is named. The run of record listed the home directory
instead; re-run on the run box in the present form, both give the same: all 3,402 rows of `census-exitcode.tsv`, and `lastword.out` byte for
byte. (`census-exitcode.out` says 56 "config dirs read": the old form counted matching file names too. There are 27.)
Receipt of that re-run, read 2026-12-16 from its kept outputs: `lastword.out` sha256/16 `b4b642361595e2f6` on both sides; the census re-run
(sha256/16 `180947d4307add7a`, 3,421 rows) holds all 3,402 committed rows unchanged, none missing, and 19 transcripts the committed table does
not have; the dirs, counted again: 27 of 56 matching names are directories the re-run reads.

Files: `census_exitcode.py` → `census-exitcode.tsv` (one row per transcript), `.out` · `join_exitcode.py` → `exitcode-join.tsv`, `.out` ·
`lastword.py` → `lastword.out` · `notes_census.py` → `notes-census.out` · `result_files_map.py` → `result-files-map.tsv` · `drive/`.
Re-run of the drive: in a directory holding `bin/` (the client binary) and `src/` (the four files of `drive/`),
`R315_BIN=<client> python3 -I src/exitcode.py`. The two `.out` files are its result lines.

## CORRECTION, 2026-12-21: the exit status is NOT lost for good; it depends on the length of the directory's path

Above, under "A second effect", this file says of `CLAUDE_CODE_TMPDIR`: "the exit status is lost all the same". **That was true of the directory that drive
used, and not in general.** The client writes the shell's directory under `CLAUDE_CODE_TMPDIR` only while `<dir>/claude-<uid>` is at most 44 bytes long. With a longer path it
falls back to `/tmp/claude-<uid>`, which the fence denies, and says nothing. Another seat of this project measured the bound first, on 2.1.280.

Driven here on both pinned clients (`cure-2026-12-21/`), through a scratch cell's own rendered fence, with no model:
```
  <dir>/claude-<uid>             `true` reads      `cat f` after a write reads      python3's print      `exit 7` reads
  variable unset                 Exit code 1       cat: stdout: not permitted       lost                 Exit code 7
  40, 43, 44 bytes               no error          its output, no error             printed, no error    Exit code 7
  45, 46, 47 bytes               Exit code 1       its output, as Exit code 1       printed, as a failure  Exit code 7
```
(2.1.280 unset and at all six lengths, `cure-client-2.1.280.out`; 2.1.259 unset, at 44 and at 45, the same, `cure-client-2.1.259.out`. In both files the home directory is written `<home>`,
so a path there is not as long as it was; the byte count beside it is the measured one. The script's `LAUNCH ENV` line, which shows that the launcher itself sets no `CLAUDE_CODE_TMPDIR`, is left out of
both. The runs of 2026-12-21 had `mock.py` beside the script; since 2026-12-22 the script takes it from `drive/`, and was run once so.) The 46-byte row is the cell's own `tmp/`, the directory a launcher would pick first.

**What it changes.** Nothing in a count, a landing or a table: no finished cell of this lane had a directory short enough, so every figure above stands. It changes what a later
registration can do: a per-cell directory with a short path gives the subject its real exit codes under the same fence.
**What it does not say.** `$TMPDIR` as the subject sees it is still refused for writing at every length. The bound is read from behaviour, not from the client's source, and only for these two versions.

**Note, 2026-12-23.** `result-files-map.tsv` counts the cells that a file NAMES (and the root of a block), not all the cells its figures rest on:
seven files were left out and four counts were too low. See `evidence/o37-exitcode-holds-2026-12-23/` and census ADDENDUM 62.
