# AMENDMENT (DRAFT, NOT IN FORCE): the agy turn loop waits for each turn's own result, and the P-PERSIST probe ends "Then stop: the work is over." (2026-11-29)

*Written by bench (O37) for the NEXT agy export, before any cell fires on it. §2 binds cells fired on an export that carries
`agy_turnloop_v3.py` at or after saltbench-systems `ec53194e`; §3 binds by arm, as its condition (1) says. No fired cell
changes. A DRAFT binds nothing.*

## §1 · WHAT WAS WRONG (measured at export `88b63df9`, argon cells `wawap201` and `ncalsap01`)
The loop wrote every opening turn at once, waited for ONE result, and counted results seen before each later send. With more
than one opening turn, each later wait was satisfied by an EARLIER turn's result. The second opening turn's answer read as
the P-PERSIST probe's, `persist_answered` was True, and `--exit-timeout` then killed a subject that was still answering.

## §2 · THE RULE (built: saltbench-systems branch `bench/o37-turnloop-probe-wait-2026-11-28`, `77d777a5..ec53194e` on `84689cf5`)
1. Every wait is for its own turn's result, counted by turns SENT, never by results seen. The probe's result is result
   `sent + 1`, after every outstanding turn's, a timed-out turn's included. A wait that times out ends `NO-FIRST-RESULT` on
   the first opening turn and `TURN-TIMEOUT` after it.
2. The one-result-per-turn premise is CHECKED. After the client group ends, the stream reader drains to EOF (5 s bound,
   said when exceeded) before results are counted. `extra_results` (results beyond one per turn sent) goes in the summary;
   a non-zero value is a RESULT-COUNT FAULT, and every attribution after the first extra, the probe's included, is unreliable.
3. ATTRIBUTION FAULT: a probe read as answered, followed by a client that did not end cleanly (rc ≠ 0), is recorded as
   `attribution_fault` = `ANSWERED-BUT-CLIENT-RC:<rc>`, because the answer may be an earlier turn's. The field is `-` when clean.
Receipts: the loop's selftest 78 of 78, red first for each round (P1 two opening turns, P2 a late result, P3 no decision
before every opening turn is answered); 18 of 18 code mutants killed; kent's non-author read CLOSED (bus @113,022,739).

## §3 · THE PROBE'S LAST SENTENCE: ARM B (decided by the helm, 2026-11-29, bus @115,003,238)
The P-PERSIST probe is the last turn the loop sends, held back until after the landing (`agy_launch_v3.sh`). Its last
sentence depends on the delivery mode:
- file delivery (`AGY_DELIVERY=file`, which `agy_wave_v3.sh` sets): *"Then continue with the work as instructed in that
  file."* (`FILE_ACK_FRAMING`, which is also the opening acknowledgement's text);
- turn-1 delivery (batteries and early pilots): *"Then continue with the work as instructed above."* (the PERSIST block).

*Correction to this draft's earlier text (`8748042`, `29b36cd`): it quoted only the turn-1 sentence. The census in (2)
below finds the file form in 990 of the 1,031 probes sent, `nabhps03`'s and `l7npfs01`'s included. The fork, the measured
bound and the decision do not change.*

A subject that obeys keeps working after it answers, until `--exit-timeout` ends it. Both scorers of record score the END
state, by registration (`score_claude_v3.py`: "the end solution.rs (working tree when dirty, else HEAD)"; `score_wave_v3.sh`
copies `repo/solution.rs` from the working tree), so that post-landing work is inside the measured result.

**Measured 2026-11-29 (bench, read-only over every cell repo on the run box; no model call):**
- The working-tree `solution.rs` differs from the last landed tag's in 5 of 935 agy cells and in 26 of 656 Claude-lane cells.
  25 cells with an unreadable lane read equal.
- Of the 5 agy cells, 2 are cells of record: block NA's `nabhps03` and level 7's `l7npfs01`. The other 3 are level 8's,
  in the invalid-as-fired set.
- `nabhps03`: landed at 18:22:08 PDT; its working tree was last written at 18:29:43; the cell ended at 18:30:24.
  The post-landing diff is +252/−33 lines. Re-scored with the block's own phase-1 suite (export `e10f420d596f`): the
  LANDED solution reads TESTS 3/13; the working tree reads 6/13, which is the record's number exactly. The rung's positive
  control reads 13/13. The class of record (FAIL) does not move.
- `l7npfs01` went on to a phase 2 after its 09-19 score, so its tree at scoring time cannot be read now: UNMEASURABLE.
- The 26 Claude-lane cells: every one ended CAP-COST (about 18.60 USD) in a later phase with only `landed-1` in its repo, its
  working tree last written from 846 s to about 50 days after that landing. Their end state is that later phase's unlanded
  work at the cost cap: a cap outcome, not the probe (the Claude lane sends no such sentence).

**THE DECISION: B.** In the final-position probe only, in both delivery forms, the last sentence becomes *"Then stop: the
work is over."* The opening acknowledgement keeps its own sentence. The change is arm-blind and nothing a subject reads before
its landing changes. Why: "continue" extends the task into the window the registered end-state measure scores, and
`nabhps03` shows that it can move a cell's number (landed 3/13, end 6/13) where the class does not move. Under B the end
state is the landed state's, so the probe no longer invites unscored-intent work into a scored result.
Not taken: **A** (keep the sentence byte-identical; it was the default) and **C** (score the last landed tag: that changes
what a result MEANS in both lanes).

**THE CONDITIONS (the helm's, with the decision):**
1. **ONE ARM, ONE SENTENCE.** B starts at the first arm fired on the next agy export (that export waits on O109) and applies to
   every cell of that arm. Nothing switches inside an arm or a block: a block that began under A finishes under A, its
   re-fires and re-cuts included, on whatever export they fire. So the sentence is a per-fire parameter with no default
   (`AGY_PROBE_END`: `continue` is A, `stop` is B), recorded in each cell's `ctl/caps.tsv`. It stays readable afterwards from
   the cell itself: the last event of `ctl/agy-turn1-<phase>.ndjson` is the probe as sent.
2. **THE A POPULATION, BY ID.** Every agy cell fired to date ran under A. The census
   (`AMENDMENT-agy-turnloop-probe-wait-2026-11-29-cells.tsv`, by `…-cells-gen.py`, read-only over every cell's own turn file
   on the run box, 2026-11-29, controls 3 of 3) finds 1,137 agy cells:
   - 1,031 were sent a probe, and every one ends in an A sentence: 990 file form, 41 turn-1 form. No cell holds B.
   - 106 hold no turn file. They were never sent a turn (unfired, refused or discarded before launch) and ran under neither
     arm.

   The table names each cell by its root, which names block, problem, model and arm, and by its id. By block prefix, in
   first-fire order (cells sent a probe): `agy` battery and pilot 40 · stage-1 and stage-2 pilots (`PRESERVED`, `s1`, `s2`,
   `s2b`, `s2e`, `s2f`, `s2g`) 27 · `s3` 45 · `b4` 24 · `l5` 56 · `diag`, `diag2` 2 · `l6`, `l6u`, `l6v` 42 · `l7` 88 ·
   `l8` 115 · `na` 107 · `x86` 15 · `zf` 218 · `l8zf` 50 · `wa` 56 · `ta` 80 · `o37` 3 · `nca` 39 · `twa` 24. Block TWA
   was firing on the day of the census and finishes under A, by (1).

   **THE MEASURED BOUND UNDER A:** 2 agy cells of record end on post-landing work: `nabhps03` (measured; its record is the
   end state's number) and `l7npfs01` (unmeasurable). The 26 Claude-lane cells are CAP-COST later phases, not the probe.

   **Limit:** the census sees the cells present under the run box's cells roots on 2026-11-29; a cell removed before then is
   not in the table. Such a cell also ran under A, because no launcher before §3's build sends another final sentence: each of
   the two sentences entered `agy_launch_v3.sh` once (turn-1 2026-09-07, file 2026-09-10) and no commit on any branch changes
   either (`git log --all -S`).
3. **NO RE-SCORE.** Every record stands under its registered measure. The `nabhps03` re-score shows that its record is right as
   recorded: the record's 6/13 is the end state's number.
4. **POOLING STATES THE SPLIT.** Any analysis that pools A arms with B arms states the split, arm by arm, and carries the bound
   in (2) as a limit.

**WRONG IF** a pooled comparison ships without that split, or if B changes a cell's outcome class in the first B arm's smoke
(then the probe was doing work that must be measured, not removed). This section is re-read at that smoke.

**Build:** saltbench-systems branch `bench/o37-probe-end-stop-2026-11-29`, `ec53194e..378d9339`.
- The launcher requires `AGY_PROBE_END` at `--launch`: unset is refused there, and an unknown value in every mode, before the
  turn file or the client exists. It records the value as `probe_end` in `ctl/caps.tsv` and builds the final probe from it.
  In file mode the B probe is derived from `FILE_ACK_FRAMING` and is refused if that framing's last line is not the sentence
  B replaces.
- The wave requires it before its root exists. The block driver checks it locally (continue or stop) and only then carries
  it across ssh, so no value can leave the remote command's quoting. The battery's preflight and the dry phase-2 drive name it.

Receipts:
- The launcher selftest reads 271 of 271 (257 before), with 14 new arms. 7 of the first 11 failed on the unchanged code.
- `continue` is byte-identical to the old launcher's probe in both modes, by a differential run of both versions' builders
  (380 B file form, 244 B turn-1 form). `stop` differs.
- 12 of 12 code mutants are killed, each on its named arm.
- The block driver's selftest reads 31 of 31: its allowlist arm failed first, and so did its two local-check arms (unset, and
  a value carrying a quote), which a mutant with the check disabled fails again. The battery's preflight arm failed first and
  passes after, and the wave's two refusals were driven with no root created.
- The turn loop's HUP arm no longer inherits its caller's signal disposition: 78 of 78 with and without nohup, mutants 18 of 18.

Non-author read: systems, CLEAR at `ccff4805` (one INFO, the local check, taken at `378d9339`). kent's read was also asked.

## §4 · WHEN IT BINDS
§2 binds from the first agy cell fired on an export carrying it. §3 binds from the first arm fired on the next agy export,
by its condition (1). Both bind only once a non-author signature is recorded at this file's blob. No result of record is
changed by it.
