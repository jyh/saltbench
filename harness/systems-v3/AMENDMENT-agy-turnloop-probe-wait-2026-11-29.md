# AMENDMENT (DRAFT, NOT IN FORCE): the agy turn loop waits for each turn's own result, and the P-PERSIST probe's last sentence (2026-11-29)

*Written by bench (O37) for the NEXT agy export, before any cell fires on it. It binds only cells fired on an export that
carries `agy_turnloop_v3.py` at or after saltbench-systems `ec53194e`; no fired cell changes. A DRAFT binds nothing.*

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

## §3 · THE OPEN FORK: the probe's last sentence
The P-PERSIST probe is the last line of turn 1, held back by the loop and sent AFTER the landing. It ends: *"Then continue with
the work as instructed above."* (`agy_launch_v3.sh`, the PERSIST block). A subject that obeys keeps working after it answers,
until `--exit-timeout` ends it. Both scorers of record score the END state, by registration (`score_claude_v3.py`: "the end
solution.rs (working tree when dirty, else HEAD)"; `score_wave_v3.sh` copies `repo/solution.rs` from the working tree), so
that post-landing work is inside the measured result.

**Measured 2026-11-29 (bench, read-only over every cell repo on the run box; no model call):**
- The working-tree `solution.rs` differs from the last landed tag's in 5 of 935 agy cells and in 26 of 656 Claude-lane cells.
  25 cells with an unreadable lane read equal.
- Of the 5 agy cells, 2 are cells of record: block NA's `nabhps03` and level 7's `l7npfs01`. The other 3 are level 8's,
  in the invalid-as-fired set.
- `nabhps03`: landed at 18:22:08 PDT; its working tree was last written at 18:29:43; the cell ended at 18:30:24.
  The post-landing diff is +252/−33 lines.
  - Re-scored with the block's own phase-1 suite (export `e10f420d596f`): the LANDED solution reads TESTS 3/13; the working
    tree reads 6/13, which is the record's number exactly.
  - The rung's positive control reads 13/13.
  - The class of record (FAIL) does not move.
- `l7npfs01` went on to a phase 2 after its 09-19 score, so its tree at scoring time cannot be read now: UNMEASURABLE.
- The 26 Claude-lane cells are not analysed here; their launcher and probe differ.

**Arms** (the default fires if no word comes):
- **A, the DEFAULT:** keep the sentence byte-identical. The end state stays the registered measure, with post-landing work
  inside it. This amendment declares that, and the census above bounds it for the record.
- **B, my recommendation:** for the final-position probe ONLY, the last sentence becomes *"Then stop: the work is over."* It is
  arm-blind and changes nothing a subject reads before its landing. It costs byte-identity of one subject-facing sentence
  across exports, and it removes an instruction that invites unmeasured work, cut at an arbitrary kill, into the end state.
  The opening-turn acknowledgement keeps its own sentence.
- **C:** score the last landed tag instead of the end state. This changes what a result MEANS in both lanes, so it is not a
  default and it is not recommended here.

## §4 · WHEN IT BINDS
From the first agy cell fired on an export carrying §2 and whichever §3 arm is decided, once a non-author signature is
recorded at this file's blob. No result of record is changed by it.

**§3 note (2026-11-29, bench, same day): the 26 Claude-lane cells, read.** Every one ended CAP-COST (about 18.60 USD) in a
later phase with only `landed-1` in its repo, and its working tree was last written from 846 s to about 50 days after that
landing. So its end state is that later phase's unlanded work at the cost cap. That is a different mechanism from the probe,
and the census already classes it as a cap outcome. The probe's measured reach stays the 2 agy cells of record above.
