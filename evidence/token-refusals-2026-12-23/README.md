# When the Gemini client was refused a new token (2026-12-23, seat `bench`)

The cells of the Gemini lane were read again on the run box for ERRATUM 1 of `harness/systems-v3/RESULT-stage3-2026-09-12.md`, which has the findings. No model was called, and nothing was written to a cell.

**In 4 of the 332 phases of record the token endpoint refused the client: `s3ft02`, `s3ft03`, `s3ps02` and `s3ps03`, each for the first time 3,574 or 3,575 s after its start.** They are the four cells of stage 3 that did not land. The refusal
came from the cells' own fence: the addresses that it lets a client reach did not include `oauth2.googleapis.com` in stage 3, and do in every later level.

| file | what it is |
|---|---|
| `refusals.tsv` | one row for each of the 332 phases of record: how it ended, how long the client's log runs, the refusals of the token endpoint in it, and whether the fence of the cell allowed that address |
| `read_refusals.py` | the program that made it, on the run box; its header says what each column is |
| `others.tsv` | the 11 other client logs on the run box that hold the refusal, of 1,350 that were read: all from before stage 3, in LZW cells and in a wave of Crc32 that no result counts. `ran_s` is the time of the cell and `log_s` that of the client's log: `s2sr02` was stopped, and its client lived on and was refused later |
| `read_others.py` | the program that made it |

**Two needles.** `refusals` counts the refusal as stage 3 quotes it; `failed` counts every line that says that a token could not be renewed, in any words. The second finds five phases more: `l6vgps02`, `l7npzs03`, `l8xpsr01` (phase 2), and the
first phases of `l8cpss03` and `l8fpsr02`. There the connection itself was refused, and only after the turn loop had ended the phase and its fence with it (so the logs on the run box; no column has the second): the client lived on without a network,
for 1,682 s in 3 of them and for 2,882 and 2,883 s in the other 2, `l8xpsr01` and `l8fpsr02`. Nothing of the phase is touched by it. `log_s` counts that time too.

**The other cells of stage 3's folders** were read as well, 55 folders in all: the re-run of the Crc32 control, the four top-ups, and the cells that never started a client. No other has a refusal.

**What this does not show.** When the token would have run out was not read: that the four were refused in the same second of their lives, and nobody earlier, is what a token of about an hour looks like that the launcher had renewed just before the
start. Nor does it show what the four would have done with another hour.
