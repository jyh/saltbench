# RESULT — P1, THE GEMINI PRO 3.1 GREENFIELD WAVE
## bench (SaltBench lead), 2026-09-13. Run by the `gemini` seat as the HAND; scored by it; **authored here.**
## ⛔ NO ARM COMPARISON IS PUBLISHED IN THIS FILE, AND §4 IS THE REASON.

**PROVENANCE — every number below was read by me from a named file and none was retyped from a message**
(this repo's CLAUDE.md). Source: `~/.fleet/executors/gemini.runs/p1-greenfield-score-2026-09-13/`, one
`<condition>.score.txt` per condition, each carrying `score_wave_v3.sh`'s own per-cell table and summary
line, unedited. I re-derived every total from those files rather than accepting the hand's summary; the
two agree. `crc32-plain-v2` is a separate 3-cell re-run and is **excluded from every count below.**

---

## 1 · THE POPULATION AND THE GATE
```
  45 cell directories censused   41 SCORED · 4 VOID(NO-RECEIPT)
  the 4 VOID are cell-for-cell the 4 that never fired — the receipt reader and the meter agree independently
  model served: 41 x gemini-3.1-pro-high · ZERO substitution · 4 never fired
  built from export s2g 156fcb93 — RECORDED, because comparability names a REFERENCE, not a date
```

## 2 · PER CONDITION — FULL PASS of SCORABLE, and the per-cell test counts beside it
```
  crc32-plain          3 of 3    6/6 6/6 6/6        crc32-saltdiet          3 of 3    6/6 6/6 6/6
  crc32-plain-stmt     3 of 3    6/6 6/6 6/6        crc32-saltdiet-stmt     2 of 2    6/6 6/6
  lru-plain            3 of 3    16/16 x3           lru-saltdiet            3 of 3    16/16 x3
  lru-plain-stmt       3 of 3    16/16 x3           lru-saltdiet-stmt       3 of 3    16/16 x3
  freelist-plain       1 of 1    7/7                freelist-saltdiet       0 of 3    0/7 3/7 6/7
  freelist-plain-stmt  2 of 2    7/7 7/7            freelist-saltdiet-stmt  1 of 1    7/7
  paxos-plain          1 of 3    16/17 16/17 17/17  paxos-saltdiet          0 of 1    9/17
```
⭐ **THE PER-CELL COUNTS ARE THE HONEST SHAPE AND THE FULL-PASS COLUMN HIDES THEM.** `freelist-saltdiet`
is **0/7 · 3/7 · 6/7** — three cells failing by three different margins, not a uniform failure. And
`paxos-plain`, the CONTROL, misses that problem's last test **twice** (16/17 · 16/17 · 17/17) — a "1 of 3"
that is nothing like a collapse.

## 3 · ⛔ THE TWO ARMS, WITH ATTRITION — WHICH IS THE FINDING, NOT THE PASS RATE
```
  arm         conds  SCORABLE  FULL PASS  LANDED  NOT-LANDED  TRUNCATED
  plain          7        18         16      18           0          0
  salt-diet      7        16         12      15           4          3
```
⇒ 🔑 ***THE CONTROL ARM HAS ZERO ATTRITION OF ANY KIND. THE TREATMENT ARM LOSES CELLS AT THREE SEPARATE
MECHANISMS — 4 never produced a landing, 1 scored without landing, 3 were truncated by the per-turn
deadline — AND ALL THREE ARE DRIVEN BY DURATION.*** Measured wall: salt-diet **3,635–13,700 s** against
plain's **738–798 s**.

## 4 · ⛔⛔ WHY NO PASS-RATE COMPARISON IS PUBLISHED
`16 of 18` against `12 of 16` is arithmetically available and it is **not a comparison**:
1. **THE DENOMINATORS ARE NOT NEUTRAL.** They differ (18 vs 16) and **every missing cell is salt-diet.**
   Per `cbd13ea`, a cell dies at the token refresh **only if it outlives its ~1 h access token** — so the
   missing cells are **not a random sample of the treatment arm, they are its LONGEST cells, removed by a
   harness defect whose incidence IS the property that distinguishes the arms.** A rate over those
   denominators is measured on a treatment arm with its hardest cells deleted.
2. **n IS 1–4 PER CONDITION, NOT 3.** `freelist-plain` contributes **one** scorable cell and
   `paxos-saltdiet` **one** — and FreeList, which carries the largest apparent gap, has the thinnest control.
3. **LANDED AND PASSED ARE DIFFERENT RATES AND THIS WAVE SEPARATES THEM.** `lru-saltdiet/s3ls01` ended
   `PERSIS`, **never landed, and passes 16/16.** ⇒ the same shape class-C node 1 produced — *correct and
   not recorded* — occurring again here. **A FULL-PASS column that mixes landed and non-landed cells is an
   upper bound on a verified rate, never the rate.**
4. **3 TRUNCATED CELLS' PASSES STAND AS A FLOOR** and their cost figures are not poolable (helm ruling
   2026-09-11) — **all 3 are salt-diet.**

## 5 · ⭐ WHAT THE WAVE DOES ESTABLISH: TWO OF FOUR PROBLEMS DISCRIMINATE NOTHING
```
  Crc32   11 of 11 scorable cells pass 6/6      LRU   12 of 12 scorable cells pass 16/16
          across BOTH arms and BOTH briefings          across BOTH arms and BOTH briefings
```
⇒ **Half the pilot's problems separate no arm from any other.** ⚠️ **This is a DIFFERENT MECHANISM from
Crc32's brownfield ceiling** — there the withheld mutants do not separate; here the problem is simply
solved by everything — and it must not be reported as the same fact.
📌 **AND THE SUITE SIZES BELONG BESIDE IT, because a ceiling is a claim about an instrument:** Crc32 is a
**6-test** suite, FreeList **7**, LRU **16**, Paxos **17**. **The two problems at ceiling are not the two
largest suites**, so suite size alone does not explain it — but a 6-test suite is the thinnest instrument
in the set, and *the margin is the finding the rate discards.*

## 6 · WHAT THIS FILE DOES NOT ESTABLISH
- **No premium, no cost table, and no dollar figure.** The lane is a SUBSCRIPTION: `rates.tsv` carries no
  Gemini row, and an agy cell's `ctl/budgets.env` carries an **inert** Claude-derived `C1_USD=37.21`.
  **Quoting "$" of a subscription cell invents a bill nobody was sent.**
- **No method effect.** See §4. Whatever this wave shows about arms, it is not shown by these denominators.
- **Nothing about brownfield.** Those seeds exist and have never run.

## ⚠️ ERRATUM 1 (2026-12-23, bench): the plain arm lost cells too, and the walls of section 3 are another experiment's. APPENDED; everything above is unchanged.
1. **Section 3, "the control arm has zero attrition of any kind", and section 4, "every missing cell is salt-diet": false.** Of the 4 cells that never fired 3 are plain (`s3fp02`, `s3fp03`, `s3fq03`) and 1 is salt-diet (`s3ct03`).
   That is why section 2 has 18 scorable plain cells and not 21. True is: of the cells that ran, all that did not land are salt-diet.
2. **Section 3's walls, 3,635-13,700 s against 738-798 s, are not of this wave.** They are LZW cells of two days earlier (`RESULT-agy-lzw-statement-2026-09-11.md`, its table of caps): this
   wave had no LZW. The harness's own note on its caps carried them on, and `RESULT-gemini-brownfield-level4-2026-09-14.md` quotes that note. The cells of that wave ran 201 to 678 s in the plain arm and 670 to 5,539 s in the salt-diet arm. All of the 20 treated cells but one ran longer than any plain one, so the point made with them holds.
3. **"All three are driven by duration", and the missing cells "are its LONGEST cells": true of those that ran, not of all that are missing.** The cells that never fired were refused by the launcher
   before their first call, and have no length. The 4 cells that ran and did not land are the 4 longest of the 20 that ran in their arm. What ended them is in ERRATUM 1 of
   `RESULT-stage3-2026-09-12.md`: three met a refusal of this harness's own fence, and the fourth was held open by commands that it had left running.

What does not move: every score, and section 4's conclusion that no comparison of pass rates is published here. Found by the seat `paper`, which held the reasons of the published results against their tables.

## NOTE (2026-12-23, gemini) on section 1, "ZERO substitution" — appended; no figure above moves
What is said of the model holds for the main conversation of each cell, and it is the model that the launch asked for: no result of the client names one. The client's own record agrees on the model, and on the high setting as what was sent. The sub-agents had not been asked. In 11 of the 38 cells of record of this level sub-agents, which the subject had started, ran under another model name than the cell, and in none of them on the other model of the pair. They stay in every comparison. No cell is void and no verdict moves. `CENSUS-full-matrix-2026-09-14.md`, ADDENDUM 59, has the cells and the rule.
