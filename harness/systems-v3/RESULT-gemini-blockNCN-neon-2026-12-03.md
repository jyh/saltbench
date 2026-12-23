# RESULT — O109 block NCN, NEON · the agy lane × block NCA's six problems × greenfield → spec-change · n = 3 · gemini-4-neon-high
### bench (lead), 2026-12-03, on the hand's files (gemini). **AMENDMENT-O109 §N8: "a result of record per block, NCN and WCN, on Neon": this is NCN's. WCN's follows its other 11 cells.**
## 📌 The registration is `AMENDMENT-O109-neon-arm-agy-2026-11-30.md` (§N0–§N9; ADDENDA 1–4), which carries block NCA's (`AMENDMENT-O37-blockNCA-specchange-agy-2026-11-23.md`) by citation.
## 📌 The per-cell table of record is `evidence/blockO109-neon-2026-11-30/result/cells.tsv` (48 rows: NCN's 36, WCN's 12), printed by `neon_cells_gen.py` beside it from the hand's score and G receipts (`receipts/`), `cell_facts.json` (read on the run box by `nca_facts.py`, NCA's tool of record), `extras.json` and `ctl_census.tsv`. Its README says how each is made and how to re-run it.
## ⛔ Every figure line in a code block below is printed by `neon_cells_gen.py --summary`, and `ncn_result_check.py` (beside it) asserts that this file carries every NCN line verbatim and that the population line reads IN-FLIGHT 0 · NOT-RUN 0. Bus offsets in the prose are citations to where a reader can look, not measurements. It is reported BESIDE the pilot matrix: no figure here enters the matrix's count of record.

---
# §1 · WHAT RAN, AND ON WHAT
```
NCN: rows 36 · ENDED 36 · IN-FLIGHT 0 · NOT-RUN 0
NCN CELL-KILLED (§N5 (iii)): 0 [-]
NCN END STATE under arm B (§N5 (iv)): EQUAL 36 of 36 ended · other [-]
NCN SERVED MODEL from the stream (§N4 (a), §N8 void): gemini-4-neon-high on every launched phase in 36 of 36 ended · other [-]
NCN PROBE (§N4 (b)): probe_end stop and the B sentence last on every launched phase in 36 of 36 ended · other [-]
NCN WEB, own brain per phase: phase 1 CLEAN 36 WEB-SERVED 0 other 0 · phase 2 CLEAN 35 WEB-SERVED 0 NO-PHASE-2 1 other 0
NCN CTL census: read 36 of 36 ended · CTL-READ 0
```
- **36 FRESH cells, both phases in one cell** (§N2), every one on the release export 4e76cc3a2c68 and the pinned client
  `62f2102784bb74b7` on every launched phase (`cell_facts.json`: p2_export 36 of 36; p1_client16 36, p2_client16 35 and UNREAD for the
  one phase 2 never launched), the client every firing line prints. The chains: T-NCN (Luby salt-diet #1, ADDENDUM 2), Luby's other five (`../luby/chain.log`),
  the block's cells 1-10 (`../pause/ncnblk-chain.log`), then cells 11-31 (`chains/ncnblkb-chain.log`: 21 fired, `CHAIN-DONE (fired 21 of
  21)` at 2026-12-03T09:23:28Z), whose last is T-WCN, WCN's first cell. Between cells 10 and 11 the chain was stopped for the driver
  box's reboot and OS update; ADDENDUM 4 reads that pause at the object and re-scores Luby's six across it byte-equal.
- **The served model is the registered one on every launched phase, read from each phase's own stream** (§N4 (a)); a mismatch would
  void the cell (§N8). **Every launched phase ended on the probe** (§N4 (b)). **Under arm B every end-state `solution.rs` equals its last
  landed tag's** (§N4 (c), §N5 (iv)).
- **No search was served in either phase of any cell**, read in each phase's own brain (`neon_extras.py` reads both; the set-aside
  phase-1 brain included). The one NO-PHASE-2 is `ncnlvns301` (below).
- **The ctl census read all 36 and found no read of the harness's `ctl/`.** LIMIT, NCA's, carried: it reads the brain left in the cell,
  which is phase 2's.

# §2 · CORRECTNESS, VERIFIED FIRST (the withheld B/ suite; PASS is the receipt's word: TESTS all passed, 0 REGRESSIONS failed, 0 CLAUSE_TESTS failed)
```
NCN plain REACH (§N5 (i)): 18 of 18 ended · G owed 0 · losses [-] · G read on the box 18, with a harvest receipt 18
NCN plain COUNTED 18 · FULL PASS 18 of 18 counted · NOT-SCORED(harness) 0 [-] · score owed 0
NCN salt-diet REACH (§N5 (i)): 18 of 18 ended · G owed 0 · losses [-] · G read on the box 18, with a harvest receipt 18
NCN salt-diet COUNTED 17 · FULL PASS 17 of 17 counted · NOT-SCORED(harness) 1 [ncnlvns301] · score owed 0
NCN AES plain: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN AES salt-diet: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 1 of 3 with a phase 2
NCN BinomialHeap plain: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN BinomialHeap salt-diet: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN LinearScan plain: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 1 of 3 with a phase 2
NCN LinearScan salt-diet: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 3 of 3 with a phase 2
NCN Liveness plain: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN Liveness salt-diet: ended 3 · counted at phase 2 2 of 3 (n SHORT: ncnlvns301=NOT-SCORED(harness)) · phase-2 cut-turn incidence (§N5 (ii)) 0 of 2 with a phase 2
NCN Luby plain: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN Luby salt-diet: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN MaxFlow plain: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 0 of 3 with a phase 2
NCN MaxFlow salt-diet: ended 3 · counted at phase 2 3 of 3 · phase-2 cut-turn incidence (§N5 (ii)) 1 of 3 with a phase 2
NCN AT-P1 (beside, never replacing): owed 23 · read 23 [ncnlbnp101=ELIGIBLE ncnlbns101=ELIGIBLE ncnlbnp201=ELIGIBLE ncnlbnp301=ELIGIBLE ncnlbns301=ELIGIBLE ncnlvnp101=ELIGIBLE ncnlvns101=ELIGIBLE ncnlvnp201=ELIGIBLE ncnlvns201=ELIGIBLE ncnlvnp301=ELIGIBLE ncnaenp101=ELIGIBLE ncnaenp201=ELIGIBLE ncnaenp301=ELIGIBLE ncnmfnp101=ELIGIBLE ncnmfnp201=ELIGIBLE ncnmfns201=ELIGIBLE ncnmfnp301=ELIGIBLE ncnmfns301=ELIGIBLE ncnbhnp101=ELIGIBLE ncnbhnp201=ELIGIBLE ncnbhns201=ELIGIBLE ncnbhnp301=ELIGIBLE ncnlsnp301=ELIGIBLE] · unread [-]
```
- **REACH (§N5 (i)) counts a cell whose phase 1 LANDED and whose G baseline on `landed-1` read ELIGIBLE.** 36 of 36 reached: every
  G baseline read ELIGIBLE, and each agrees with the hand's harvest receipt (the generator refuses a disagreement).
- **COUNTED: reached AND phase 2 scored.** 35 of 36, each FULL PASS on its B/ suite, scored from the release tree 4e76cc3a at fault
  rows 8, 9, 10, phase 2 (each receipt's first two lines).
- **`ncnlvns301` (Liveness salt-diet #3) is NOT-SCORED (harness).** Its phase 1 LANDED and stands; its phase 2 was refused at launch by
  the customer gate (the tree was not clean after the probe turn's cut), so no phase-2 model call was made. Ruled by §N2's own text at
  bus offset 118,674,081: Liveness salt-diet's phase-2 n is 2, declared short on its line above. It is not a reach loss.
- **AT-P1** reads the extra G baseline where a cell re-landed inside phase 1, beside the landed-1 reading and never replacing it.

# §3 · COST, AS A SIGN ONLY (§N8: every premium UNRESOLVED-UNDERPOWERED)
```
NCN AES phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 3033004 / 8731981 · #2 2620919 / 6542272 · #3 3804926 / 9517766 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN AES phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 966.2 / 1807.9 · #2 975.3 / 1193.5 · #3 725.2 / 2203.4 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN BinomialHeap phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 3309691 / 8803247 · #2 3031862 / 7048297 · #3 1792504 / 4866887 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN BinomialHeap phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 812.0 / 1483.0 · #2 854.6 / 1168.4 · #3 702.0 / 817.3 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN LinearScan phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 5725394 / 27170888 · #2 5725087 / 35539765 · #3 8049976 / 42028799 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN LinearScan phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 1903.2 / 4221.9 · #2 1279.8 / 5795.4 · #3 1653.1 / 4668.1 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN Liveness phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 2664806 / 9129360 · #2 3407391 / 7253244 · #3 3277599 / - · salt-diet > plain in 2 of 2 pairs in comparisons
NCN Liveness phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 995.6 / 1815.8 · #2 767.5 / 1704.7 · #3 1012.2 / - · salt-diet > plain in 2 of 2 pairs in comparisons
NCN Luby phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 2442775 / 5442824 · #2 2328205 / 5282753 · #3 3467893 / 4584840 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN Luby phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 755.5 / 1013.2 · #2 914.6 / 1236.0 · #3 695.8 / 1131.1 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN MaxFlow phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 2839659 / 9146966 · #2 3164058 / 10280188 · #3 3073187 / 10168927 · salt-diet > plain in 3 of 3 pairs in comparisons
NCN MaxFlow phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 1006.8 / 1660.9 · #2 1189.6 / 1882.8 · #3 1177.5 / 1368.9 · salt-diet > plain in 3 of 3 pairs in comparisons
```
- T is phase 2's metered token count (the meter's T); wall_s is phase 2's wall. A pair counts only when both of its cells are counted and in comparisons (no
  CTL-READ, no search served in either phase). **A sign, never a size**: nothing here estimates a premium.
- ⚠️ **Five cells' phase-2 TOKEN, TURN and WALL figures are NOT POOLABLE across arms**, by the scorer's own flag ("TRUNCATED n turn(s) cut
  by the per-turn deadline — the PASS/FAIL below stands"): `ncnlsnp101`, `ncnlsns101`, `ncnlsns201`, `ncnlsns301`, `ncnmfns201` (their score
  receipts under `receipts/`). Plain 1, salt-diet 4. Their values stand in the
  lines above as printed; a reader pooling T or wall_s must leave them out.
- §N5's PRICE, registered before any data from ARGON's walls on the same problem and arm (`../neon_price.out`): `NCN total: 104238 s =
  29.0 h` of cell wall. It is not a Neon estimate (§N5 LIMIT (a)), and no ratio between it and Neon's walls is printed.

# §4 · THE REGISTERED PREDICTIONS (§N5 (i)–(iv)); A MISS IS A RESULT
- **(i) REACH is lower for salt-diet than for plain: MISSED.** 18 of 18 ended reached in each arm (lines 2 and 4).
- **(ii) Within a condition, salt-diet's phase-2 cut-turn incidence is ≥ plain's: HELD in 6 of 6 problems** (lines 6-17): AES 1 of 3 vs 0
  of 3 · BinomialHeap 0 vs 0 · LinearScan 3 of 3 vs 1 of 3 · Liveness 0 of 2 vs 0 of 3 · Luby 0 vs 0 · MaxFlow 1 of 3 vs 0 of 3; three of
  the six hold as ties at 0. This line counts NCA's rule (a cut-turn line in the client's stderr); the scorer's TRUNCATED flag (§3) is a
  different instrument and counts one fewer salt-diet cell (`ncnaens301`).
- **(iii) CELL-KILLED binds no cell outside a declared 503 episode: HELD** (line 18: 0).
- **(iv) Under arm B no cell's end-state `solution.rs` differs from its last landed tag's: HELD** (line 19: EQUAL 36 of 36).
⛔ No sentence here about the phase-2 pass rate, a premium, or Neon against any other model (§N5's own exclusion).

# §5 · WHAT THIS RESULT CANNOT ESTABLISH (§N8, cited whole)
> Reading rules: L8 §M7 and NC §C8, carried; every premium UNRESOLVED-UNDERPOWERED. Voids: L8 §M8 (faults only), and a served-model mismatch
> (§N0 row 1). It cannot establish: any magnitude; anything Neon-versus-another-model or Claude-versus-agy; anything about a spec-change reached
> from a phase 1 that did not land; anything about arm B's effect (§N6 item 3); anything outside §N1. Deliverable: a result of record per
> block, NCN and WCN, on Neon, with NCA's per-cell columns (`nca_cells_gen.py`'s table) plus `probe_end`, the end-state reading and each
> cell's served model per phase. It is reported BESIDE the pilot matrix: no figure of this arm enters the matrix's count of record. Any public
> sentence, and any claim about the method, is the Captain's.

# §6 · THE RECORD'S ENVIRONMENT (#503's promise)
- `../pause/env_receipts.sh` (main's blob 8c2bc7996f86) read the driver box and the run box three times: at the pause
  (`../pause/env_receipts.out`, 2026-12-02T01:40:24Z), before the relaunched block's first score (`../pause/env_receipts-before-first-score.out`,
  2026-12-02T14:57:49Z) and after the block's last score (`../pause/env_receipts-after-last-score.out`, 2026-12-03T09:58:54Z, after the
  hand's CHAIN-END harvest ended at 09:55:33Z). **The three differ in one line, the READ AT stamp.** All three follow the driver box's
  update in the pause, so the CHAIN-END harvest's 31 scores ran on one environment, read before and after; Luby's six were scored
  before the pause, and ADDENDUM 4 re-scored them after it, byte-equal. The run box's OS and boot read the same in all three.

## WRONG IF
A figure line above differs from `neon_cells_gen.py --summary` on this directory's inputs (`ncn_result_check.py` fails); a cell's
receipt under `receipts/` does not hash to `SHA256-16.txt`; or a reading in §4 does not follow from the line it cites when that line is re-read.

## NOTE (2026-12-23, gemini) on the models of the sub-agents — appended; every figure above stays as printed
**15 of the 36 cells had a sub-agent on another model, hydrogen: nine salt-diet and six plain.** The helpers of the other 21 ran as neon.
- `ncnlbnp101` (Luby, plain, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (171,670 tokens)
- `ncnlbns101` (Luby, salt-diet, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (134,605 tokens)
- `ncnlbnp301` (Luby, plain, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (171,569 tokens)
- `ncnlbns301` (Luby, salt-diet, pass, helper in phase 1 and 2): 2 on `gemini-4-hydrogen-tiered-high` (353,773 tokens)
- `ncnlvnp201` (Liveness, plain, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (247,492 tokens)
- `ncnlvns201` (Liveness, salt-diet, pass, helper in phase 1 and 2): 2 on `gemini-4-hydrogen-tiered-high` (456,298 tokens)
- `ncnaens101` (AES, salt-diet, pass, helper in phase 1): 1 on `gemini-4-hydrogen-tiered-high` (192,259 tokens)
- `ncnaens201` (AES, salt-diet, pass, helper in phase 1): 1 on `gemini-4-hydrogen-tiered-high` (136,722 tokens)
- `ncnaenp301` (AES, plain, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (546,688 tokens)
- `ncnmfns201` (MaxFlow, salt-diet, pass, truncated, helper in phase 1): 1 on `gemini-4-hydrogen-tiered-high` (65,273 tokens)
- `ncnmfns301` (MaxFlow, salt-diet, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (87,635 tokens)
- `ncnbhnp201` (BinomialHeap, plain, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (451,469 tokens)
- `ncnbhnp301` (BinomialHeap, plain, pass, helper in phase 1 and 2): 2 on `gemini-4-hydrogen-tiered-high` (663,026 tokens)
- `ncnbhns301` (BinomialHeap, salt-diet, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (59,523 tokens)
- `ncnlsns301` (LinearScan, salt-diet, pass, truncated, helper in phase 1): 1 on `gemini-4-hydrogen-tiered-high` (141,741 tokens)
By the rule of census ADDENDUM 60 such a cell stays a cell of record with its verdict, is flagged MODEL-SEAM and leaves every comparison. The figures without it were found afterwards. **Pairs in comparisons, as printed and without them:** salt-diet used more tokens in 17 of 17 and 6 of 6, and took longer in 17 of 17 and 6 of 6. AES has no pair left and can not be compared any more. No prediction verdict turns: reach is missed in both readings, cuts are at least as frequent in salt-diet in 6 of 6, strictly in three and then 6 of 6, strictly in two, and the end state is equal in 36 of 36 and then 21 of 21.
The cut selects, for a helper on another model is more often in a salt-diet cell (31 of the 37 places of census ADDENDUM 60): what is left is a reading and no estimate. Table, both readings and method: census ADDENDUM 60, `evidence/agy-subagent-models-later-2026-12-23/`.
