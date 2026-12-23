# RESULT — block SG · `claude-sonnet-5` × greenfield × extras=none · n=29 (+1 declared)
### bench, 2026-09-21. **10 conditions. ⛔ AND THE COST CAP BINDS ONE ARM AND NOT THE OTHER, WHICH MAKES IT A TREATMENT.**
## 📌 The per-cell table is a FILE: `evidence/claude-lane-blocks-2026-09-21/blockSG-cells.tsv` (29 rows, 15 columns, + a declared exclusion in its header).
## ⛔ Every figure below is derived from that table by `RESULT-claude-blockSG-2026-09-21-verify.py`.

---
# §1 · WHAT RAN
`claude-sonnet-5` × **greenfield** × **extras=none** × 5 problems × {plain, salt-diet} × 3 reps = **10 conditions.**
```
  rows in the table   29        run_state   ENDED: LANDED 24 · ENDED: CAP-COST 5
  model               claude-sonnet-5, derived per cell from its own served-*.out, 29 of 29
  w1_fenced           `-` for all 29 — GREENFIELD HAS NO SEED, so there is no W1 witness to fence
```
⚠️ **A GREENFIELD TABLE IS A DIFFERENT SHAPE, NOT A SHORTER ONE.** `class`, `retained`, `surv`, `growth`, `seed_lines`, `end_lines`, `kept` and `end_from` are all claims **about a seed**, and this block has none. They are **omitted rather than emitted blank**, because a blank cell reads as a measurement that came back empty.
⛔ **`clbglp01` (LRU, plain, rep 1) IS DECLARED AND EXCLUDED, NOT DROPPED.** It was fired and harvested **BY HAND** — the work list's own header says so — and **has no `served-*.out` anywhere** (control: every sibling's exists), so its SERVED model cannot be derived. **Its own `ctl` records `claude-sonnet-5`, but that is the REQUESTED model, and the served receipt is the authority — which is the entire reason ADDENDUM 12 exists.** A weaker claim is not promoted to fill a column. ⇒ **The LRU × plain condition therefore carries n=2 in this table and n=3 in the run.**

---
# §2 · ⛔⛔ THE COST CAP IS ARM-CORRELATED, AND THAT IS THE FIRST THING TO READ
```
                  cells   CAPPED at $37.21      suite
  plain           14      0  of 14              PASS 13 · FAIL 1
  salt-diet       15      5  of 15              PASS 14 · BUILD-FAIL 1
```
⇒ 🔑 ***A CAP THAT BINDS ONE ARM AND NEVER THE OTHER IS NOT A BUDGET, IT IS A TREATMENT.*** `cap_unit` is `COST` and the cap is `$37.21` for every cell; **it cuts 5 salt-diet cells and 0 plain ones.**
⭐ **AND THE DIRECTION IS KNOWN, WHICH MAKES IT A BOUND RATHER THAN A DOUBT:** the cap can only ever **remove** salt-diet work. So **every salt-diet figure below is a LOWER BOUND on cost and a FLOOR on correctness** — the arm cannot have been flattered by it.

---
# §3 · CORRECTNESS — AND THE ONE BUILD-FAIL IS A CELL THAT WAS CUT OFF, NOT A CELL THAT FAILED
```
  suite        PASS 27 · FAIL 1 · BUILD-FAIL 1   (of 29)
  per problem  Crc32 6/6 · FreeList 4/6 · LRU 5/5 · LZW 6/6 · Paxos 6/6
  the two non-PASS cells, named:
    clbgfp03  FreeList plain      FAIL        6/7   ENDED: LANDED       $4.05   not capped
    clbgfs02  FreeList salt-diet  BUILD-FAIL  0/0   ENDED: CAP-COST    $37.70   CAPPED
```
⛔ **`clbgfs02` IS THE SAME CELL AS ONE OF §2's FIVE CAPPED CELLS.** It did not build **and it ran out of budget**; `0/0` is the signature of a suite that never ran, not of a suite that ran and failed. ⇒ ***SCORING IT AS A FAILURE WOULD MANUFACTURE A ZERO FROM AN UNFINISHED CELL*** — the same law that governs a cell with no `LANDING.md`. **It is reported, named, and placed in NO correctness denominator.**
✅ **`clbgfp03` IS A GENUINE FAILURE AND IS COUNTED AS ONE:** it LANDED, was not capped, spent $4.05, and its suite ran and returned **6 of 7**. ⇒ **On this block the only unambiguous correctness failure is in the PLAIN arm.**
⚠️ **FreeList is the problem carrying both**, and `RECORD-brownfield-givens` already flags FreeList's given as **MARGIN 1**. This block is greenfield, so that record does not apply directly — **named here because the coincidence is the kind of thing a later reader should check rather than rediscover.**

---
# §4 · COST — THE ARMS DIFFER BY MUCH MORE HERE THAN ON BROWNFIELD, AND IT IS CENSORED
```
                 median COST   total COST   total T          suite PASS
  plain          $1.74         $29.79        47,910,941      13 of 14
  salt-diet      $14.39        $292.87      995,011,724      14 of 15
  ratio          8.27x         9.83x         20.77x
```
⛔ **ALL THREE RATIOS ARE LOWER BOUNDS** — five salt-diet cells are censored at the cap (§2) and none of plain's is.
⭐ **THE CONTRAST WITH BLOCK O IS THE INTERESTING PART AND IT IS STATED AS AN OBSERVATION:** on `brownfield × none` at Opus the median cost ratio is **1.89×**; here on `greenfield × none` at Sonnet it is **8.27×**. ⚠️ **TWO THINGS DIFFER AT ONCE — THE FIELD AND THE MODEL — SO THIS BLOCK CANNOT ATTRIBUTE THE GAP TO EITHER.** It is a pair of readings, not a decomposition, and naming it here is not the same as explaining it.

---
# §5 · ⛔ WHAT THIS DOES **NOT** SAY
1. **It is one model on one field with extras=none.** Nothing here reaches Opus, brownfield, or any treatment.
2. **The salt-diet arm's cost and correctness are both censored by an arm-correlated cap.** Its figures are bounds.
3. **`clbgfs02` is in no correctness denominator**, and the block's 27/29 is therefore over 28 scorable cells, not 29.
4. **n is 29 in the table and 30 in the run.** See §1's declared exclusion; the condition count is 10 either way.
5. **No cell was re-run.** Every number is a re-reading of artifacts that existed before this shift.
6. **Nothing here is a claim about the salt METHOD** — these are `plain` vs `salt-diet` arms.

---
# §6 · PROVENANCE
```
  cells        30 fired; 29 with a derivable served model, staged at ~/bench-dry/clb-score/, scored as they landed
  scored by    score_claude_v3.py from 283362105d75's harness, --declared (never a glob), --toolchain-env
  retention    NOT RUN, and not applicable: greenfield has no seed to decompose against
  meter        each cell's own ctl/post-end-1.tsv (final_T, final_COST, cap_unit, cap)
  model        model_served_v3.py, from each cell's own served-<cell>.out; 29 of 29 claude-sonnet-5
  table        evidence/claude-lane-blocks-2026-09-21/blockSG-cells.tsv
  verifier     RESULT-claude-blockSG-2026-09-21-verify.py — re-derives every figure FROM the table
               and asserts it against the BYTES of this document. No typed expectations.
```

---
# ADDENDUM A (2026-09-29, bench) — `clbglp01` IS RESTORED: ITS SERVED MODEL IS NOW DERIVED BY THE SAME INSTRUMENT AS ITS SIBLINGS'
§1 excluded `clbglp01` for one reason only: it had no `served-<cell>.out`, so its SERVED model could not be derived. That receipt now
exists. It was made by the same instrument the block's harvest used (`served_models_v3.py check-cell`, run on the run box against the
cell's own transcript slug), and a CONTROL was run in the same act. The table above and its verifier are not changed. This addendum and
its evidence directory carry the one cell.
```
  cell      served (head / sidechain)                    verdict  suite  tests   final_T    final_COST  cap_unit  cap    capped
  clbglp01  claude-sonnet-5=62 / claude-sonnet-5=58      clean    PASS   16/16   2161085    1.4621      COST      37.21  no
  control   clbglp02: the re-derived receipt equals the harvest's receipt line for line, except the root table's PATH (its sha
            a479e1be5414704f is identical); its re-score reproduces the table's PASS 16/16.
```
- **Scored** with `score_claude_v3.py` from `283362105d75`'s harness, the block's own scorer (§6), over a declared file naming
  `clbglp02` (control) and `clbglp01`. The staged tree's HEAD is the run-box cell's HEAD `62661a4fc88d` (clean) and the cell's own
  landing hash in `ctl/end-1`. (A first score on 2026-09-18 with export `bcd2205682c7`'s scorer read the same PASS 16/16.)
- **Meter** is the cell's own `ctl/post-end-1.tsv`, as for every row (§6). Like every row, it includes the harness's sandbox probe
  (the table's first comment line). ⚠️ **This cell carries one more probe than its siblings:** its first launch on 2026-09-18T01:1xZ
  was HELD, with P-SANDBOX INDETERMINATE (no marker), and that probe's session is under the same slug. The launch of record is
  16:01:15Z. The extra probe is a small share of final_T and it is NOT separated here.
- **It was fired and harvested by hand**, as §1 says. That is a statement about its provenance, and it stays true.
⇒ **LRU × plain × none (Sonnet, greenfield) now stands at n = 3 of record:** `clbglp01` · `clbglp02` · `clbglp03`, all PASS 16/16.
The census moves this condition out of ADDENDUM 25's n < 3 list in its own addendum. Nothing here is a claim about the salt method.
Evidence: `evidence/claude-lane-blocks-2026-09-21/addendumA-clbglp01-2026-09-29/`. Home paths are written `~`, and the run account's
config directory is written as a role (`.claude-<the run account>`), per this repository's scrub gates, and the
served receipts' root-table PATH (into the private harness tree) is written as a role with its sha kept. No other byte is changed.

## §C · CORRECTION FROM A SCORED REFUTER PASS (bench, 2026-10-19; `RESULT-argon-refuter-2026-10-19.md`, F4). Everything above is unedited.
The median COST ratio is a ratio of the ROUNDED medians. On this file's table of record (`blockSG-cells.tsv`, 29 cells; the 30th,
`clbglp01`, came by the addendum above and is not in that table), the unrounded ratio is **8.29x** (printed 8.27x). The total COST
ratio 9.83x and the T ratio 20.77x are right. Re-derived by `ratio-correction-2026-10-19-verify.py`. This corrects the arithmetic on
the stated table only. It does not re-take the ratio with `clbglp01` in it, and it does not take it probe-apart.

## ⚖️ ADDENDUM — O37, 2026-11-15: THE SALT-DIET GATE'S SELFTEST COULD NOT MAKE ITS TEMP DIR IN SIX CLAUDE-LANE CELLS OF RECORD. APPENDED; everything above is unchanged.
*bench.* A command's output in these cells shows the salt-diet arm's own gate failing at its selftest: `mkdtemp failed on
/tmp/claude-<uid>/gatest.XXXX: Operation not permitted`, then `gate: selftest in`. Cells this file names or holds that show it: clbgfs02. Over the complete matrix's Claude DONE rows:
**salt-diet 7 of 126 condition-rows (6 distinct cells), plain 0 of 133** (the plain arm has no gate). Whether a subject then ran its gate
another way, and whether any outcome or cost above moved, is NOT read; its sign on either is not measured here. Source:
`evidence/o37-claude-gate-mkdtemp-2026-11-15/` (README: method, controls, the two needles not used, limits).

## ⚖️ ADDENDUM — O37, 2026-12-15: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`. APPENDED; everything above is unchanged.
*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit
status. A real failure still shows its own exit code. It holds in both arms; this file names or holds 31 affected cells. Whether any
outcome or cost above moved, and its sign, is NOT measured. Source: `evidence/o37-claude-exitcode-2026-12-15/` and census ADDENDUM 55.

## ⚠️ ERRATUM 1 (2026-12-23, bench): the cap does not make the ratio of the medians in §4 a lower bound. APPENDED; everything above is unchanged.
§4 says that all three of its ratios are lower bounds, for the five cells that the cap stopped. As far as the cap goes, that is right for the two ratios of totals and not for the median. The median of salt-diet is at place 8 of 15, and the 5 cells that the cap stopped are at places 11, 12, 13, 14 and 15 in dollars and in T. Whatever they would have cost more, the median stays: the cap is no reason to call 8.29x a lower bound, nor 14.66x, the ratio of the medians in T.
It is not exact either. The meter also marks a cell in which a turn was interrupted: the client stops writing the usage of such a turn where the interrupt lands, so the cell cost more than the meter has, and how much more is not measured. Such cells stand at or below a median here.
In dollars: `clbglp03` (plain, place 1 of 14, x1.899) and `clbgls01` (salt-diet, place 5 of 15, x2.501).
In T: `clbglp03` (plain, place 1 of 14, x1.867), `clbgls01` (salt-diet, place 5 of 15, x2.662) and `clbgzs01` (salt-diet, place 7 of 15, x1.011). (After the x: how many times the meter's own figure for the cell the median is. The mark matters only if the cell cost that much.)
One of them is plain, so the true ratio of the medians can be higher or lower than the printed one.
What does not move: every count, cost and ratio; salt-diet's totals and means are lower bounds and its correctness is a floor (§2). Found by the seat `paper`.
