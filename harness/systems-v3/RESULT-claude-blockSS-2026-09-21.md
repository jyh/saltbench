# RESULT — block SS · `claude-sonnet-5` × greenfield × extras=statement · n=24
### bench, 2026-09-21. **8 conditions. ⛔ THE ARM-CORRELATED COST CAP REPEATS — AND HERE THE SALT-DIET ARM HAS *NO UNCAPPED FAILURE AT ALL*.**
## 📌 The per-cell table is a FILE: `evidence/claude-lane-blocks-2026-09-21/blockSS-cells.tsv` (24 rows, 15 columns).
## ⛔ Every figure below is derived from that table by `RESULT-claude-blockSS-2026-09-21-verify.py`.

---
# §1 · WHAT RAN
`claude-sonnet-5` × **greenfield** × **statement** × {Crc32, FreeList, LRU, LZW} × {plain, salt-diet} × 3 reps = **8 conditions / 24 cells**, every condition at full n=3.
⛔ **PAXOS IS ABSENT BY DESIGN, NOT BY LOSS:** `Paxos × statement` is **INEXPRESSIBLE** (§C4), which is why this block is 4 problems and not 5. **An absent problem that is inexpressible is not a missing measurement**, and it is stated here so nobody reads 4 as a shortfall.
```
  run_state   ENDED: LANDED 22 · ENDED: CAP-COST 2        model  claude-sonnet-5, 24 of 24, derived per cell
  suite       PASS 22 · FAIL 1 · BUILD-FAIL 1   (of 24; see §2 — BOTH non-PASS cells are CAPPED cells)
```
⚠️ **GREENFIELD SHAPE** — no seed, so no `class`/`retained`/`surv`/`growth`. Omitted, never blank (see block SG §1).

---
# §2 · ⛔⛔ THE CAP IS ARM-CORRELATED AGAIN, AND THIS TIME IT ACCOUNTS FOR *EVERY* SALT-DIET FAILURE
```
                cells    CAPPED at $37.21      suite
  plain         12       0  of 12              PASS 12 · FAIL 0 · BUILD-FAIL 0
  salt-diet     12       2  of 12              PASS 10 · FAIL 1 · BUILD-FAIL 1
  the two non-PASS cells, named — AND BOTH ARE CAPPED CELLS:
    clbsfs02  FreeList  salt-diet  FAIL        6/7   ENDED: CAP-COST   $37.46   CAPPED
    clbszs02  LZW       salt-diet  BUILD-FAIL  0/0   ENDED: CAP-COST   $37.31   CAPPED
```
⇒ 🔑 ***EVERY NON-PASS IN THIS BLOCK IS A CELL THAT HIT THE BUDGET. THERE IS NO UNCAPPED SALT-DIET FAILURE AND THERE IS NO PLAIN FAILURE OF ANY KIND.*** So the apparent correctness gap (12/12 against 10/12) **coincides exactly with the censoring**, and this block cannot separate *"the treatment produced worse code"* from *"the treatment ran out of money."*
⭐ **THE DIRECTION IS KNOWN, SO THIS IS A BOUND AND NOT A DOUBT:** the cap can only ever remove salt-diet work. ⇒ **salt-diet's 10/12 is a FLOOR and its costs are LOWER BOUNDS.**
⚠️ **`clbszs02`'s `0/0` IS THE SIGNATURE OF A SUITE THAT NEVER RAN**, not of one that ran and failed — the same read as block SG's `clbgfs02`. **It is in no correctness denominator.** `clbsfs02` did run its suite (6 of 7) and is counted.
⇒ **This is block SG's §2 finding repeating under a DIFFERENT TREATMENT** (`statement` rather than `none`), at the same model and field. **Two blocks, same direction, and the cap is the common cause rather than the treatment.**

---
# §3 · COST — BOUNDED, AND SMALLER THAN block SG's ON THE SAME FIELD AND MODEL
```
                median COST   total COST   total T          capped
  plain         $1.67         $21.64        38,901,865      0 of 12
  salt-diet     $8.88         $188.29      618,901,195      2 of 12
  ratio         5.32x         8.70x         15.91x           <- ALL THREE ARE LOWER BOUNDS
```
⭐ **THE COMPARISON WORTH RECORDING, AND IT IS AN OBSERVATION RATHER THAN AN EXPLANATION:** on block SG — the **same model, same field**, treatment `none` — the median ratio is **8.27×**; here under `statement` it is **5.32×**. **Exactly ONE thing differs between those two blocks (the treatment), which is the cleanest contrast this campaign has so far** — ⚠️ **and both figures are lower bounds censored by an arm-correlated cap, so the DIFFERENCE between them is not itself bounded in a known direction.** It is a pair of readings to be re-taken when the cap is not binding, not a result about the statement treatment.

---
# §4 · ⛔ WHAT THIS DOES **NOT** SAY
1. **It cannot separate a correctness effect from the cap.** §2 is the whole reason, and it is this block's headline.
2. **Nothing here reaches Opus, brownfield, or the spec-change treatment.**
3. **`clbszs02` is in no correctness denominator**; the block's 22/24 is over 23 scorable cells.
4. **Paxos is inexpressible under `statement`** and is not a missing measurement.
5. **No cell was re-run.** Every number re-reads artifacts that existed before this shift.
6. **These are `plain` vs `salt-diet` arms**, not a claim about the salt METHOD.

---
# §5 · PROVENANCE
```
  cells      24, staged at ~/bench-dry/clb-score/ and scored as they landed
  scored by  score_claude_v3.py from 283362105d75's harness, --declared (never a glob), --toolchain-env
  retention  NOT RUN, and not applicable: greenfield has no seed
  meter      each cell's own ctl/post-end-1.tsv        model  model_served_v3.py, 24 of 24 claude-sonnet-5
  table      evidence/claude-lane-blocks-2026-09-21/blockSS-cells.tsv
  verifier   RESULT-claude-blockSS-2026-09-21-verify.py — re-derives every figure FROM the table and
             asserts it against the BYTES of this document. No typed expectations.
```

## §T · THE TOKEN FIGURE BESIDE EVERY DOLLAR FIGURE (desk KS, the Captain's order of 2026-09-11). Everything above is unedited.
bench (lead), 2026-10-01. The totals above already carried T. The MEDIANS and the per-cell dollars did not. `evidence/ks-tokens-2026-10-01/blocks_stepg.py`, which writes
`blocks_stepg.tsv`, reads the same rows of `evidence/claude-lane-blocks-2026-09-21/blockSS-cells.tsv` this result was printed from. It
reproduces every median and total dollar figure above, and it prints each cell's T beside its final_COST. Capped cells' T is a FLOOR exactly as their dollars are (the cap stopped the session), and so is every median and total that includes them.
```
  plain      n=12   median $1.67 · 3,203,646 T      total $21.64 · 38,901,865 T
  salt-diet  n=12   median $8.88 · 24,139,002 T      total $188.29 · 618,901,195 T
```

## §C · CORRECTION FROM A SCORED REFUTER PASS (bench, 2026-10-19; `RESULT-argon-refuter-2026-10-19.md`, F4). Everything above is unedited.
The median COST ratio is a ratio of the ROUNDED medians. From the unrounded `blockSS-cells.tsv` it is **5.31x** (printed 5.32x). The
total COST ratio 8.70x and the T ratio 15.91x are right. The comparison with block SG is an observation and does not change; nor does
the bound. This file's quoted block-SG figure (8.27×) is likewise **8.29×** unrounded. Re-derived by `ratio-correction-2026-10-19-verify.py`.

## ⚖️ ADDENDUM — O37, 2026-11-15: THE SALT-DIET GATE'S SELFTEST COULD NOT MAKE ITS TEMP DIR IN SIX CLAUDE-LANE CELLS OF RECORD. APPENDED; everything above is unchanged.
*bench.* A command's output in these cells shows the salt-diet arm's own gate failing at its selftest: `mkdtemp failed on
/tmp/claude-<uid>/gatest.XXXX: Operation not permitted`, then `gate: selftest in`. Cells this file names or holds that show it: clbgfs02. Over the complete matrix's Claude DONE rows:
**salt-diet 7 of 126 condition-rows (6 distinct cells), plain 0 of 133** (the plain arm has no gate). Whether a subject then ran its gate
another way, and whether any outcome or cost above moved, is NOT read; its sign on either is not measured here. Source:
`evidence/o37-claude-gate-mkdtemp-2026-11-15/` (README: method, controls, the two needles not used, limits).

## ⚖️ ADDENDUM — O37, 2026-12-15: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`. APPENDED; everything above is unchanged.
*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit
status. A real failure still shows its own exit code. It holds in both arms; this file names or holds 25 affected cells. Whether any
outcome or cost above moved, and its sign, is NOT measured. Source: `evidence/o37-claude-exitcode-2026-12-15/` and census ADDENDUM 55.

## ⚠️ ERRATUM 1 (2026-12-23, bench): §2 ends with a cause that the two blocks do not show. APPENDED; everything above is unchanged.
§2's last sentence says of blocks SG and SS that "the cap is the common cause rather than the treatment". §2 itself says, a few lines higher, that this block can not separate
the two, and §4 says it again. In this block the cap stopped 2 cells, both salt-diet, and neither passes its suite. In block SG it stopped 5, all salt-diet, and 4 of them pass. So a cell that was stopped is not a cell that fails, and
no cell of either block ran under another cap than $37.21. The sentence should read:

> Two blocks, and in both the cap stops cells of the salt-diet arm alone. Whether a cell that it stopped would have passed with more to spend is not measured.

What does not move: every count, cost and ratio, and the bound of §2. Found by the seat `paper`, which held the reasons of the published results against their tables.
The census has the sentence too, and has a note now (its ADDENDUM 58).

## ⚠️ ERRATUM 2 (2026-12-23, bench): the cap does not make the ratio of the medians in §3 a lower bound, and block SG has a problem more. APPENDED; everything above is unchanged.
1. **§3 says "ALL THREE ARE LOWER BOUNDS", for the cap.** As far as the cap goes, that is right for the two ratios of totals and not for the median. The median of salt-diet is at places 6 and 7 of 12, and the 2 cells that the cap stopped are at places 11 and 12 in dollars and in T. Whatever they would have cost more, the median stays: the cap is no reason to call 5.31x a lower bound, nor 7.53x, the ratio of the medians in T.
   A smaller reason is left. The meter also marks a cell in which a turn was interrupted: the client stops writing the usage of such a turn where the interrupt lands, so the cell cost more than the meter has, and how much more is not measured. Such cells stand at or below the median of salt-diet here, and none does in the plain arm, so the true ratio of the medians can only be higher.
   In dollars: `clbsls01` (salt-diet, place 3 of 12, x1.507).
   In T: `clbsls01` (salt-diet, place 3 of 12, x1.698) and `clbszs03` (salt-diet, place 7 of 12, which holds the median). (After the x: how many times the meter's own figure for the cell the median is, of the two cells that hold it the lower one. The mark matters only if the cell cost that much.)
   §T's "and so is every median and total that includes them" is right for the totals; no median includes a cell that the cap stopped.
2. **§3 says that exactly one thing differs between this block and block SG, the treatment.** The problems differ too: block SG has Paxos, for which there is no statement. On the 4 problems that both blocks have, the ratio of the medians is 7.37x in block SG (23 cells) and 5.31x here.
3. **§3 says that the cap leaves the difference between the two blocks without a known direction.** For the medians the cap is no such reason. The marks are one, in both blocks, and of unknown size. It stays a pair of readings: the registered one is the arm within a condition (`AMENDMENT-claude-lane-B-2026-09-16.md`, §Q6 rule 7).
No count, cost or ratio of this block moves. Found by the seat `paper`.
