# Block TWA (O37, agy lane × WHT/NTT × statement): the table of record and its generator

The registration is `harness/systems-v3/AMENDMENT-O37-statement-wht-ntt-agy-2026-11-23.md` (cited as TWA; ADDENDUM 2 the release,
ADDENDUM 3 the Flash price re-cut); its price files are in `../blockTWA-2026-11-23/`. §TWA6 asks for a result of record per model, the
per-cell statement line, and the census's O37 section re-cut in the same commit. This directory holds the inputs and the generator; the
RESULT file is written when the chain ends.

⚠️ **BUILT AHEAD, 2026-11-28, on the six Flash WHT cells.** At this commit 6 of 24 cells are scored and 18 read UNSCORED. Nothing here
is a result until the RESULT file exists and quotes these lines.

**Tracked copies of the hand's record** (`twa_collect.py SCORE_DIR MANIFEST_DIR RUNS_DIR`; it computes nothing, it copies or reads fields):
- `manifests/`: the four registered chain manifests, byte copies. Each copy's sha256/16 must equal the one ADDENDUM 2 prints, which the
  collector reads from the amendment's text. They ARE the population (24 rows).
- `tally.tsv`: the hand's tally, a byte copy, one row per scored cell. Its `statement` column is the hand's automatic reading and is not
  the category of record (see `categories.tsv`).
- `cell_facts.json`: `wa_facts.py` per scored cell (read on the run box from each cell's own `ctl/`). Its `cut_turns` counts
  `print timeout` LINES (3 per timeout event), never turns.
- `receipts.tsv`: per cell, from its `score_wave_v3.sh` receipt: verdict, TESTS, the scorer's truncated-turn figure, interface, and the
  receipt's sha256/16. The receipts are not copied (their first lines name the scorer's private tool paths).
- `meters.tsv`: `agy_meter_v3.py` per cell: requested and served models, verdicts, T, hook and fence denials. Its hook-denial count is a
  needle ("denied by pre-tool hook" on an ERROR step in the client's stream) that does NOT see this export's hook: the hook replies in the
  step's own text ("BLOCKED by the harness: 'swarm' ..."), in the brain. Measured: twawfs101 and twanfs301 each hold one swarm call answered
  that way, and the meter reads 0 for both. The summary prints it as "the meter's needle", beside `hook.tsv`'s count.
- `census.tsv`: the hand's shell census per cell: commands made/succeeded/refused, exit 71, BypassSandbox, the settings' agentMode.
- `harvest.tsv`: the hand's harvest reads per cell: timeout EVENTS (`^AGY_ERROR`), the served line, the used-position read (every
  contracted exec fn ensured inside `verus!`, by line position) and the subject's own last verus result.
- `ledger.tsv`: each fired cell's `CONDITION-*` line from its supervisor's ledger: end token and a503 count. A cell can be ENDED and
  not yet scored.

**The lead's files:**
- `categories.tsv`: the statement category per scored cell, a READING of the subject's code in block T's categories under block T's
  11-22 rule, each row naming the lines read. A category is not a score. A scored cell with no row reads UNRULED and is counted.
- `postend.tsv`: the LEAD's ruling that a cell's AGY_ERROR lines were all written after its end, with the evidence. One row:
  `twanas201`, whose one line (a proxy refusal, no reason field) was written at 07:33:40Z by the cell's client after its end (07:31:03Z),
  when the hand's harvest (07:32:17Z) had already read the file empty; the chain's quiet gate saw that client live at 07:31:42Z and gone at
  07:33:42Z. The generator admits a ruling only where the harvest saw no line, the ruled count equals the census's, and no ruled line names
  a timeout; it refuses a ruling for a cell with no mismatch or not scored.
- `twa_stmt.py` and its output `stmt-flash-wht.out`: per cell, how many of the Statement's non-comment lines occur verbatim in each `.rs`
  file, and which Statement names each file defines. Every cell's `interface.rs` already holds 24 of the 99 lines (the signatures), so
  24 is the floor. At the chain end it was re-run on the run box over all 24 cells (`stmt-all.out`); a cell in two output files must agree,
  and the six Flash WHT blocks are equal in both.
- `twa_events.sh` and its output `events.tsv` (read on the run box, read-only): per cell, every AGY_ERROR line in `ctl/agy-stderr-1.txt`
  classified by its OWN `reason` field. A timeout EVENT is a line whose reason names a timeout; any other reason is printed by name and
  is never a truncation; the `[agy] print timeout` lines and each distinct wording print beside. It exists because the referee's
  TRUNCATED keys on one wording: `twanfs101`'s print_timeout came in another and the referee read TRUNCATED 0. When `events.tsv` is
  present it is the generator's truncation instrument, and its line count must equal the harvest's or the cell refuses. Validated on a
  local fixture (both wordings counted, an UNAVAILABLE reason not counted, an unparseable line counted apart, an absent file UNREAD).
  The census of record, and the brain and hook censuses beside it, were taken at the chain end, 2026-11-29 08:21Z, over all 24 cells.
- `twa_brain_census.sh`: §TWA4 item 3, read on the run box at the chain end into `brain.tsv`: per cell, the agy client's own record read
  for `swarm` and `invoke_subagent` steps and for non-agy model names. A cell with no brain reads UNREAD, never clean. Validated on a
  local fixture (a planted name read back with its count; a clean brain `-`; an absent one UNREAD). Only its `nonagy_models` column is
  read: its `swarm` and `blocked_by_harness` columns count needle hits over every file under the brain, which holds each transcript in
  four copies (transcript, transcript_full and a chunk of each), and a denied step carries the hook's reply twice. So twawfs101's one
  swarm call reads swarm 4 and blocked 8 there. Those columns are presence flags, never counts.
- `twa_hook_census.sh` and its output `hook.tsv` (read on the run box, read-only): per cell, the hook's replies counted per STEP in ONE
  copy of each brain session's record (`logs/transcript.jsonl`), by tool, with the planner's `swarm` calls and the meter's needle beside
  them. A cell with no brain reads UNREAD. Its positives are real: the two cells above, one reply and one swarm call each. A reply
  counts only on a step whose status is ERROR (a planner step that QUOTES the reply is DONE and does not count), and the swarm call
  matches with or without a space after the colon (kent's INFO-1 and INFO-2). On a local fixture holding a spaced call, its denial and
  a quoting planner step, the first version read 2 replies and 0 calls and this one reads 1 and 1.

**The generator:** `twa_result_gen.py` reads the files above and the two price files, and nothing else.
`python3 twa_result_gen.py > cells.tsv` writes the per-cell table (24 rows); `--summary` prints every figure line the RESULT quotes;
`--check <result>` asserts each occurs there verbatim and that `cells.tsv` equals the table printed now. Its reading rules are in its
docstring, each with the clause it comes from: served ≠ requested VOIDS a cell; truncated means at least one timeout EVENT, and a truncated
cell leaves every comparison; CAP-TOKENS and CELL-KILLED come from `done_reason`; predictions (i) and (iii) are read in cells.

`twa_gen_selftest.sh` drives every refusal and reading rule on copies of these files (this directory is read, never written): 52 arms,
then 30 mutants, each restoring a weaker rule in a copy of the generator, each turning its own arm red. **The arms read
`selftest-fixture/`, never the live inputs:** every expectation was written against the record at 2d8256e0, and the chain end's
`twa_collect.py` re-run turned 17 of 42 arms red with no rule changed. The fixture is those inputs byte for byte, each blob checked
equal to 2d8256e0's when it was cut; the scripts the arms run are the live ones. `selftest-fixture/blockTWA-2026-11-23/` freezes
the price and re-cut files the same way (kent's INFO-3). No arm reads a re-cut value today: with main's argon re-cut file planted in
the live directory, or the Flash re-cut's 7299 changed to 7298 there, the previous selftest still read 46 / 46. So this freeze moves no
arm; it fixes the inputs to any arm that will read one. The mutants run only when every
arm is green, because a red arm under a mutant proves nothing when it was red before. An unread value never prints as a number in a
figure line: a count over cells with one unread reads `UNREAD (k of n cells)`, a problem pair with an unread value is not complete and
prediction (i) is not read on it, and (iii) names its unread cells (kent's non-author read, 2026-11-28). `--check` matches WHOLE lines.
