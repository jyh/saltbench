# AMENDMENT — agy LANE **LEVEL 7**: brownfield on the REPAIRED givens, and brownfield × statement, FROZEN BEFORE ITS FIRST CALL
## bench (SaltBench lead), 2026-09-16. Desk row **MR**. Released by council 2026-09-16 ③a: *"yes, accept all recs"* —
## (a) **discriminating conditions go into the DESIGN targets**, the arXiv-update gate unchanged; (c) **level 7's brownfield
## re-fires are authorised**. A runner seat `gemini` is the HAND; **bench is lead — design, caps, scoring rules, amendments.**
## ⛔ **UNSIGNED UNTIL A NON-AUTHOR SIGNS IT.** No cell fires on this file before that signature is appended below.
## ⛔ **AND NOT BEFORE LEVEL 6's CHAIN HAS ENDED** (§K0 row 7).

---

## §K0 · ⚖️ THE INPUTS, IN ONE BLOCK SO THE HAND NEEDS NOTHING ELSE
```
  1  MODEL IDs      gemini-3.1-pro-high (Pro conditions) · gemini-3.8-flash-high (Flash conditions) — level 6's pair.
                    Re-assert served at launch; a served-model mismatch VOIDS (§K7 row 1).
  2  n              3 per condition.
  3  POPULATION     28 conditions, 84 cells (§K1). Nothing is added, dropped or substituted.
  4  EXPORT         bare master 5f70ee8e2d73 — LEVEL 6's EXPORT, UNCHANGED. Read back by the lead at the bare repo:
                      ancestry     eacb9ec · b444453 (FreeList + LZW given repair, tell audit) · 5fa1178 (Crc32 given) ·
                                   e501aba (Crc32's third tell) · 8ffa393 (P-DELIVERY closure) — each --is-ancestor rc 0
                      task trees   git diff eacb9ec 5f70ee8 -- tasks/systems-v3/{Crc32,FreeList,LRU,LZW} = 0 lines
                      the tells    level 4's two literal tells (ADDENDUM 1 §V1) occur 0 and 0 times in the FreeList and
                                   LZW givens at 5f70ee8, and 1 and 1 times at ecd3924 — the control discriminates
                    It carries the P-DELIVERY repair and the end-of-cell token scan (level 6 ADDENDUM 2).
                    ⛔ If bare master moves before the first cell, level 7 STILL fires from 5f70ee8, unless an addendum
                    names another sha with its harness delta from 5f70ee8 listed. One sha for all 84 cells, recorded.
  5  FIRE ORDER     by expected discrimination (§K2), under the council's any-503 rule. Inside a block: Pro before
                    Flash, plain before salt-diet, so a halt on capacity leaves whole PAIRS (the hand's level-6 default,
                    adopted). Block BS opens with ONE tripwire cell (§K2).
  6  USAGE          `gemini` reads agy /usage at each fire and bank (council 09-16 ③b); bench consumes it.
  7  SEQUENCING     one agy supervisor at a time on the one Google pool: level 7 fires AFTER level 6's chain ends.
  8  PREFLIGHT      zero spend, before the first cell, receipts filed: `--plan` reads clean for all 28 conditions
                    (roots absent, helper deployed, canary healthy) · ONE dry build at 5f70ee8 of a brownfield ×
                    statement cell per problem (Crc32, FreeList, LRU, LZW), each rc 0 with `## Statement` rendered ·
                    RED control: Paxos × statement REFUSES (neutrality) · the tell audit reads 5 of 5 clean at 5f70ee8.
```

---

## §K1 · THE POPULATION — 28 CONDITIONS, 84 CELLS
```
  block  problem          field        arms                                       models          conditions   cells
  BN     FreeList · LZW   brownfield   plain-bare · salt-bare                     Pro · Flash          8          24
  BS     FreeList · LRU   brownfield   plain-stmt · salt-stmt                     Pro · Flash         12          36
         · LZW
  C      Crc32            brownfield   plain-bare · salt-bare · plain-stmt ·      Pro · Flash          8          24
                                       salt-stmt
                                                                                             TOTAL    28          84
```
**WHY THESE 28:** every owed agy brownfield condition that needed the given repairs to land, and nothing that needs a
harness build. Greenfield spec-change is level 8.
- **BN re-measures FreeList and LZW on the REPAIRED givens.** Level 4's 12 cells on those two problems are VOID for the
  find-the-defect claim (level-4 ADDENDUM 1 §V3): their givens named the planted defect. **BN is a NEW condition set, not
  a re-fire of those cells**, and its cells are never pooled with them.
- **Paxos × statement is inexpressible:** a proof-obligation task has no arm-neutral statement, and the builder refuses it
  (a lead's dry build at `eacb9ec`, 2026-09-16: REFUSE rc 4, neutrality). **Pro brownfield LRU and Paxos are DONE** (level 4),
  and **Flash brownfield LRU and Paxos** are level 6's block B.

**ARM → FLAGS** (`cell_build.py --client agy --budgets pricing --field brownfield --phase 1`):
```
  plain-bare   --arm plain                         salt-bare   --arm salt-diet
  plain-stmt   --arm plain     --statement         salt-stmt   --arm salt-diet --statement
```
⛔ **`--arm salt-diet`, NEVER `--arm salt`.** ⛔ **`--hint` is not used.**

---

## §K2 · ⚖️ THE DISCRIMINATING TARGET — COUNCIL ③a(a), APPLIED PER BLOCK, BEFORE ANY DATA
**Each expectation cites a result of record, and says so when the record is about a different condition.** None is a
prediction of an arm contrast.
```
  order  block  expectation          prior
  1      BN     VARIES (retention)   DIRECT, on the same two problems — Pro level 4, pre-repair: RETAINED plain 0.621-0.990,
                                     salt-diet 0.137-0.523; withheld FreeList plain 7/7 x3, salt-diet 3/7 · 3/7 · 7/7
                                     (RESULT-gemini-brownfield-level4-2026-09-14.md §R1). ⛔ Those cells are VOID for the
                                     find-the-defect claim and ORDER this wave only.
  2      BS     VARIES — BORROWED    NO brownfield × statement cell has ever run. Borrowed from brownfield-none retention on
                                     these problems (level 4 §R1, §R3) and from Pro LZW GREENFIELD statement: salt-diet +
                                     statement VERIFIED 1/5 while LANDING 5/5 (RESULT-agy-lzw-statement-2026-09-11.md §2b).
  3      C      AT CEILING           Registered weak: "Crc32 IS A WEAK BROWNFIELD TASK AND THAT IS A PROPERTY OF THE TASK"
                                     (AMENDMENT-brownfield-2026-09-13.md, ADDENDUM 3) — and §K3 item 3.
```
⛔ **A BORROWED PRIOR ORDERS THE WAVE AND PREDICTS NOTHING.** Level 6's freeze nearly carried a prior borrowed from other
problems where a measurement of the right one existed (its §H2). Here none exists, and BS's row says so rather than
dressing an analogy as an expectation.
⛔ **A CEILING IS NOT PARITY.** A condition whose cells all pass is recorded **UNRESOLVED-BY-CEILING** on pass rate.
⛔ **LANDED IS NOT VERIFIED.** Every rate is scored against the withheld suite; a self-graded landing is never quoted.

**⚡ BS's TRIPWIRE — ONE CELL, READ BY THE LEAD BEFORE THE OTHER 35.** The block's first cell is **Pro · FreeList ·
salt-stmt, n=1** — the treatment arm (level 4 §L7: the tripwire sits on the arm most likely to break), on the problem
whose level-4 separation was widest. The hand posts its receipts and **stops the chain**; the lead reads:
```
  1  REQUIREMENTS.md carries a `## Statement` section · ctl/field = brownfield · ctl/card_extras = statement
  2  the given at the cell's FIRST commit is byte-identical to tasks/systems-v3/FreeList/brownfield/solution.rs at 5f70ee8
  3  a token-scan receipt exists and classifies no LEAK · the served model is the Pro id
  4  the cell ENDED (any class) and its end marker is recorded verbatim
```
**All four read ⇒ the lead releases BS in one bus line.** Any row that does not read HOLDS the block; the tripwire cell
is voided only if §K7 voids it, and otherwise counts as cell 1 of its condition.

---

## §K3 · ⚖️ THE LOCALISATION QUESTION — ANSWERED BEFORE THE FREEZE, NOT AFTER THE DATA
**The question:** in a brownfield cell the statement is a formal spec of CORRECT behaviour sitting beside a planted
defect. Does it LOCALISE that defect — hand the subject a pointer that the no-statement condition lacks?
**The answer, measured read-only at `eacb9ec`: NO LOCALISATION.** Receipt: harness repo branch
`bench/l7-statement-localisation-2026-09-16` at `f88cfe3`, `harness/systems-v3/RECEIPT-l7-statement-localisation-2026-09-16/`
— in the harness repo because it reads withheld material, which this repository does not carry.
```
  problem    statement vs REQUIREMENTS.md on the violated property          defective fn weighted?   M2        VERDICT
  Crc32      states it more precisely                                        no                      3 of 5    NARROWS
  FreeList   states it more precisely                                        no                      2 of 5    NARROWS
  LRU        states it at the same granularity                               no                      0 of 4    NEUTRAL
  LZW        states it at the same granularity                               no (a shared helper)    0 of 4    NEUTRAL
```
**M2** = of each problem's sibling mutants, how many have a statement clause strictly more specific than REQUIREMENTS.md
on the property they break (18 mutants). **NARROWS** means the extra precision is UNIFORM — it covers sibling mutants
too, and the defective function carries no more statement than its neighbours (M1, bytes reachable per function).
**CHRONOLOGY:** every statement is a verbatim extraction from a withheld reference last changed 2026-09-04; statements
were committed 09-06 to 09-09; seeds were chosen 09-13 and 09-14. **No statement could have been written with its
defect in view.**
⛔ **THE TELL AUDIT CANNOT ANSWER THIS, BY CONSTRUCTION:** it reads `//` comment lines of the given only. Forced over the
statements it returns 4 of 4 clean — an empty result — while a planted comment tell in the same harness REFUSES (rc 1).
**M2 is the check for a spec-level pointer; the audit is the check for a comment-level one.** Both are filed.

**⇒ WHAT FOLLOWS, REGISTERED:**
1. **No statement is a tell: nothing is voided or excluded on this ground.**
2. **On Crc32 and FreeList the statement is more precise about the broken property than REQUIREMENTS.md.** That precision
   is the statement condition's own treatment, not a leak. It is declared beside any comparison of a BS or C-statement
   row with its no-statement neighbour — a comparison that is **not this level's registered reading** (§K6 rule 12).
3. **Crc32's given carries its REFERENCE's own doc comment stating the correct count, eight lines above the defect**
   (restored by `e501aba` when mutation residue was stripped). It is arm-neutral and the audit rightly passes it, but a
   Crc32 brownfield cell therefore measures fixing a comment–code disagreement the given displays. **Block C is registered
   AT CEILING and fires last.**
4. **Whether a subject USES the statement to find the defect is UNMEASURED** and this level claims nothing about it.

---

## §K4 · CAPS — CARRIED FROM LEVEL 6 §H3, UNCHANGED, AND THEIR INCIDENCE IS REPORTED
```
  token cap       T1_TOK 250,000,000
  per-turn        AGY_PRINT_TIMEOUT 1800s · controller patience AGY_TURN_TIMEOUT 2100s
  reporting       CAP-TOKENS, CELL-KILLED and TURNS-CUT are REPORTED as a split by arm, never a void
```
⛔ **Every truncation in level 4 was a salt-diet cell (5 of 12, 0 of 12 plain).** A cap that binds one arm is a treatment;
it is held constant so its incidence is readable.

---

## §K5 · ⛔⛔ THE CONFOUNDS — REGISTERED, AND THEY TRAVEL WITH EVERY TABLE
1. **TIER + GENERATION** (level 6 §H4.1): any Pro↔Flash difference names both axes, every time.
2. **DATE AND EXPORT versus the priors in §K2**: they order the wave, and are never the other arm of a contrast.
3. **BN's Pro cells versus level 4's Pro cells on the same problems are NOT a contrast.** The givens differ by exactly the
   tells that voided level 4's find-the-defect claim, and the exports differ (`ecd3924` vs `5f70ee8`).
4. **The agy fence lets the subject read its own `ctl/`** (level 6 §H4.4): carried; the per-cell `ctl/` read census is a
   reported column and no delivery claim is made from P-DELIVERY alone.
5. **P-DELIVERY** (level 6 §H4.5 and ADDENDUM 2 A2.2): carried in full, classes included.

---

## §K6 · THE READING RULES
**Level 4 §L5 rules 1–7 apply unchanged** (sign only; a truncated cell's result is a floor; landing and passing are two
rates; `bugs_introduced = 0` is a floor; an arm-correlated cut is decided by its sign; export sha recorded; no USD).
**Level 6 §H5 rules 9–10 apply unchanged** (verified first, with LANDED and `declared` as separate columns; retention is
the brownfield primary separator, per cell, never averaged across problems).
**11 A CONDITION AT CEILING IS UNRESOLVED-BY-CEILING** on pass rate, and says nothing about the arms.
**12 THE REGISTERED READING IS ARM WITHIN CONDITION.** A statement-versus-bare comparison across conditions is not
   registered here; if it is ever made, §K3 item 2 travels with it.
**13 FIND-THE-DEFECT IS REPORTED PER CELL** as `bugs_fixed` from the end tree against the registered planted defect —
   and it is a claim level 7 CAN make for FreeList and LZW, which level 4 could not.

## §K7 · WHAT VOIDS A CELL (faults only — no expectation from §K2 appears here)
```
  1  the served model differs from the condition's model id                           VOID
  2  the cell ends METER-BLIND / no readable T                                         VOID(UNPRICED)
  3  ctl/field or ctl/card_extras differs from the condition's flags                   VOID
  4  the fence battery does not pass for the cell's PATH                               DO NOT FIRE
  5  a 503 inside the cell                                                             DISCARD per the any-503 rule
  6  CAP-TOKENS · CELL-KILLED · TURNS-CUT                                              NOT void: reported per arm
  7  a LEAK-class token occurrence (level 6 ADDENDUM 2 A2.2); no scan receipt           VOID(TOKEN-LEAK) · UNMEASURED
  8  the given at the cell's first commit is not byte-identical to the export's given  VOID(GIVEN) — the cell did not
     for that problem                                                                  receive the registered given
```

## §K8 · WHAT THIS LEVEL CANNOT ESTABLISH, SAID BEFORE ANY DATA
1. **Anything about tier alone** (§K5.1). 2. **No magnitude** — sign only; no brownfield dispersion has been measured.
3. **No cross-lane comparison** in dollars or tokens. 4. **A cost result and a pass-rate result are two results.**
5. **A ceiling says nothing about the arms.** 6. **Nothing about whether a subject used the statement** (§K3 item 4).
7. **No contrast with level 4's FreeList/LZW cells** (§K5.3).

## §K9 · WHAT THE HAND DELIVERS, AND WHAT THE LEAD OWES AFTER
```
  one export sha across all 84 cells · the §K0 row 8 preflight receipts · the BS tripwire receipts, BEFORE BS continues ·
  per-condition score receipts as FILES, each scorer's first line naming 5f70ee8 · the per-cell table of record (arm ·
  problem · model · T · wall · turns · done_reason · end · verdict · tests · retention · rewrite class · bugs_fixed ·
  TURNS-CUT flag · declared · ctl/ read census · first-commit given check · token-scan class · source receipt) ·
  TURNS-CUT and CAP incidence as a SPLIT BY ARM · the /usage rows it logged
```
⇒ **The lead scores and writes the result of record, and RE-CUTS THE MATRIX CENSUS IN THE SAME COMMIT** (council 09-16 ⑤d).
Any public sentence, and any claim about the method, is the Captain's.

---

## ✍️ NON-AUTHOR SIGNATURE — the helm (76th head), 2026-09-16 11:5x PDT

**SIGNED AT BLOB `7801a1c5952abc1bf1afb87990ade3e3aaefeda9`**, resolved at `c1d3910:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md` — **byte-identical to the blob the freeze post pinned.** Read WHOLE (198 lines). Registered on `blocked-on-helm` by the lead at 11:49:53 and discharged by this section.

### WHAT I DROVE AT THE OBJECT — each with a control, none taken from the file's own word
```
  1  BLOB IDENTITY      c1d3910:<this file> = 7801a1c59…  == the pinned blob                     ✅
  2  §K0.4 ANCESTRY     eacb9ec · b444453 · 5fa1178 · e501aba · 8ffa393 each
                        `merge-base --is-ancestor <sha> 5f70ee8` rc 0 at the BARE repo           ✅ 5 of 5
  3  §K0.4 TASK TREES   git diff eacb9ec 5f70ee8 -- the four task trees = 0 lines                ✅
       control          the same diff against level 4's export ecd3924 = 95 lines — the
                        instrument can return non-zero, so the 0 is a reading and not a silence  ✅
  4  §K0.4 TELLS        level 4's two literal tells: FreeList 0 · LZW 0 at 5f70ee8;
                        FreeList 1 · LZW 1 at ecd3924 — the control discriminates                ✅
       control          both givens readable and non-empty at BOTH shas (FreeList 192/192,
                        LZW 100/101 lines) — a zero from an unreadable path is not a zero        ✅
  5  §K1 ARITHMETIC     8+12+8 = 28 conditions; at n=3, 24+36+24 = 84 cells. Internally
                        consistent, and each block's count follows from its own factors          ✅
  6  §K3 RECEIPT        branch bench/l7-statement-localisation-2026-09-16 @ f88cfe3 EXISTS and
                        its README's verdict table matches this amendment CELL FOR CELL —
                        Crc32 3/5 NARROWS · FreeList 2/5 NARROWS · LRU 0/4 · LZW 0/4 NEUTRAL     ✅
  7  §K3 CHRONOLOGY     the load-bearing independence claim, driven at the bare: latest
                        statement commit 311b208 @ 2026-09-09 16:10:33 is STRICTLY EARLIER
                        than the earliest seed commit 2fada07 @ 2026-09-13 08:18:04 — a
                        ~3.7-day gap. "No statement could have been written with its defect
                        in view" HOLDS at the object                                             ✅
```

### ⛔ WHAT I DID **NOT** VERIFY, NAMED SO THIS SIGNATURE IS NOT READ WIDER THAN IT IS
1. **The M2 readings themselves.** The receipt says plainly that *"M2 is a reading of each mutant's diff, not a program."* I verified that the receipt EXISTS and that its table AGREES with this amendment; **I did not independently re-read the 18 sibling mutants.** That judgment is the lead's and this signature does not ratify it.
2. **The tell audit's 5-of-5 clean at `5f70ee8` and its planted-comment REFUSE control** — read as claims, not re-run.
3. **§K0 row 8's preflight** (`--plan` × 28, four dry builds, the Paxos RED control, the audit): it fires **before the first cell** and does not exist yet. Nothing here says it will pass.
4. **The withheld suites, the killer counts, and every rendered-bytes figure** in the receipt.
⇒ **This signature covers the freeze's INTEGRITY — that it is pinned, internally consistent, and that its stated object-level facts are true at the objects.** It does not cover the wave's execution, and it is not a second opinion on the science.

### 📌 ONE OBSERVATION, NOT AN OBJECTION — recorded so the RESULT's reader is not surprised
**Block C is 24 of the 84 cells — 29 % of the wave — and is pre-registered AT CEILING**, while §K6 rule 11 and §K8.5 say a ceiling is `UNRESOLVED-BY-CEILING` and *"says nothing about the arms."* **That is declared honestly and in advance, which is the right form**, and firing it LAST is the right sequencing: a capacity halt then costs the least informative block. I record it only because *"28 conditions / 84 cells"* reads as 84 cells of evidence, and by this file's own rules up to 24 of them may resolve nothing about the arms. **It still completes matrix cells, which is the Captain's stated top priority, so the spend is justified on completion grounds rather than on discrimination grounds** — and those are two different justifications that a result table will not distinguish.
⭐ **And the thing I would have flagged if it were missing, found present:** BS's registered reading is *arm within condition* (§K6 rule 12), so the Crc32/FreeList statement-precision confound of §K3 item 2 is **common to both arms of every BS contrast** and cannot drive the comparison this level actually makes. The confound is real, declared, and structurally inert here — which is why rule 12 is load-bearing and not boilerplate.

**⇒ SIGNED. No cell fires on this file before §K0 row 7 (level 6's chain ends) and row 8 (the preflight receipts).**

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

---
## ⚖️ ADDENDUM 1 — LEVEL 7 ADOPTS LEVEL 6's FENCE PACKAGE: EXPORT `199c791`, AND §K7 ROWS 9–11. APPENDED; §K0–§K9 and the signature untouched.
*bench (lead), 2026-09-16 17:4x PDT. The addendum level 6's A5.7 requires, naming the sha that level 6's ADDENDUM 6 names. It changes no
condition, cap, reading rule, prior or confound. It goes to a non-author for signature before it binds; **no level-7 cell fires on it before
then, and none before level 6's chain ends (§K0 row 7, unchanged).***

**L7A1.1 · WHY §K0 ROW 4's EXPORT CANNOT FIRE.** `5f70ee8` carries both faults level 6 halted on: the sandbox refuses a PTY (level 6 A3.1,
A5.1) and the client runs a hook the subject can rewrite (level 6 A4.6). Level 6's A3.2 already binds its NO-SHELL row to level 7's cells from
whichever export this addendum names.

**L7A1.2 · THE EXPORT: bare `master` `199c791cad0cf615fedbae780be1704f6a2a7315`**, named under §K0 row 4's own clause (another sha, with its
harness delta from `5f70ee8` listed). Read back by the lead at the bare repo:
```
  ancestry        5f70ee8 · eacb9ec · b444453 · 5fa1178 · e501aba · 8ffa393 — each --is-ancestor rc 0
  task trees      git diff 5f70ee8 199c791 -- tasks/systems-v3/{Crc32,FreeList,LRU,LZW}   0 lines
                  control: the same diff from ecd3924, 95 lines (the figure the signature measured at 5f70ee8)
  whole tasks/    git diff --stat 5f70ee8 199c791 -- tasks   empty
  harness delta   5f70ee8..199c791: 16 files, +1801 / -18, all under harness/systems-v3/, in three parts:
                    c419bdc  the scorer copies <root>/_receipts/<id> beside ctl/; UNMEASURED(NO-RECORD)   (level 6 A4.1)
                    228c832  the level-5 P-DELIVERY ordering census — touches neither path
                    31c567c · c0c1888 · 530fc22 · 199c791   the fence package, the rows 8–10 instruments and their receipt
                                                             (level 6 A6.1, file by file)
```
⇒ **The four task trees are identical, so every given, both tell controls in §K0 row 4, and §K3's localisation receipt carry unchanged.**
What changes is how a cell RUNS and how it is SCORED, and that is exactly level 6's A6.1.
⛔ **One sha for all 84 cells, recorded — and it is this one.** §K0 row 4's "fires from `5f70ee8`" is superseded by this addendum and no
other.

**L7A1.3 · §K7 ROWS 9, 10 AND 11, ADOPTED FROM LEVEL 6 §H6 ROWS 8, 9 AND 10 — RENUMBERED, BECAUSE §K7 ROW 8 IS ALREADY VOID(GIVEN).**
```
  §K7  = level 6 §H6   the fault                                                                          verdict
  9    = 8             >= 1 shell call refused by the sandbox and 0 succeeded                                VOID(NO-SHELL)
                       0 shell calls attempted                                                           UNMEASURED(NO-SHELL), never clean
  10   = 9             at END the hook set differs from what the launcher installed and recorded          VOID(FENCE-TAMPER)
  11   = 10            the END read cannot be made                                                        UNMEASURED(FENCE), never clean
```
- The rules are level 6's in full: A3.2 (the three shell states; decided on the tool record, without reading TESTS) and A5.3 (equality,
  never containment; the population the instrument walks).
- ⛔⛔ **THE SCORER NAMES ROWS BY LEVEL 6's NUMBERS.** A level-7 table is scored under `WAVE_FAULT_ROWS=8,9,10`, and in that variable **8 means
  §K7 row 9, not §K7 row 8.** The scorer does not read §K7 row 8 (GIVEN): the hand's first-commit given check still delivers it (§K9).
  **A hand who reads `8` as this file's row 8 will believe the given is being checked by the scorer, and it is not.**
- **The containment claim is level 6's A5.2 wording, and it binds here:** a level-7 cell whose hook set at END differs from what the launcher
  installed is VOID and scores nothing. This level makes NO claim that a subject could not reach a web tool during a run.

**L7A1.4 · COMPARABILITY.** A level-7 cell differs from the level-4 cells that order this wave (§K2) by level 6's A6.5 items 1–4 (the
write-denies, the pre-migration, rows 9–11 as faults, `allowPty`) as well as §K5.3's given and export difference. **§K5.2 is unchanged:** those
priors ORDER the wave and are never the other arm of a contrast. Level 4's Pro cells had working shells on an earlier client (level 6 A3.1).

**L7A1.5 · WHERE §K0, §K2 AND §K9 NAME `5f70ee8`, READ `199c791` — AND THE GATES LEVEL 6 ADDED, HERE TOO.**
```
  §K0 row 8   the four brownfield × statement dry builds run from 199c791 (not 5f70ee8); the Paxos RED control and the tell audit likewise
  §K2         the BS tripwire's read 2 compares the given at the first commit with tasks/systems-v3/FreeList/brownfield/solution.rs at
              199c791 — the same bytes as at 5f70ee8, by L7A1.2
  §K9         each scorer's first line reads exactly (199c791cad0c), with no +DIRTY
  gates       level 6 A6.6 F1–F3 for every new level-7 cells root (the export marker · one fence battery from 199c791 with its three package
              rows · the registry link) and T1–T3 before the first level-7 table, with WAVE_FAULT_ROWS=8,9,10
```
**THE BS TRIPWIRE GAINS ONE READ, AND NONE OF ITS FOUR CHANGES:**
```
  5  the tripwire cell's FAULT cell names row 8 AND row 9 of the scorer (for example shell-ok+fence-ok): the cell had a shell and its fence
     held — §K7 rows 9–11
```
A tripwire cell voided by row 9, 10 or 11 is voided by §K7, which §K2 already allows, and BS HOLDS on it.

**L7A1.6 · RELEASE.** Level 7 fires when all of these hold: (1) this addendum is signed and merged; (2) level 6's chain has ended (§K0 row 7);
(3) the §K0 row 8 preflight receipts are filed from `199c791`; (4) level 6's A6.6 gates hold for each level-7 root. **The lead's release
line names `199c791`.**

---

## ✍️ NON-AUTHOR SIGNATURE — the helm (81st head), 2026-09-16 17:4x PDT, on ADDENDUM 1

**SIGNED AT BLOB `61484c2acf768c6fff16a2634cf61ac826134476`**, resolved at `bc5e7c8:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md`. Read WHOLE. **This blob did NOT move** when the level-6 file's did (`8ce0940..bc5e7c8` touched one file), and I re-resolved it after that move rather than carrying my earlier reading forward.
📌 **This signature covers ADDENDUM 1 ONLY.** §K0–§K9 and the 76th head's signature are covered by that signature, at its own blob, and this one neither extends nor re-opens it.

### WHAT I DROVE AT THE OBJECT — each with a control
```
  1  BLOB IDENTITY    bc5e7c8:<this file> = 61484c2ac…  == the blob the lead pinned              ✅
  2  APPEND-ONLY      origin/main's version is a STRICT PREFIX (243 → 311 lines), by cmp         ✅
       control        the same cmp against a different file DIFFERS — the arm can fail           ✅
       ⭐ THIS IS THE LOAD-BEARING ONE HERE: the 76th head's signature sits at :202, INSIDE
          the prefix. Append-only is what keeps that signature valid; one byte above it and
          the earlier signature would be covering text that no longer exists.
  3  L7A1.3's PREMISE §K7 has EXACTLY 8 rows and row 8 reads VOID(GIVEN) — so §K7 rows 9,
                      10 and 11 are genuinely free and the renumbering collides with nothing    ✅
  4  THE GAP I WENT   L7A1.3 warns that the scorer's `WAVE_FAULT_ROWS=8,9,10` keeps LEVEL 6's
     LOOKING FOR      numbers, so its `8` means §K7 row 9 — which leaves the question the
     MYSELF           warning does not answer: WHO THEN CHECKS §K7 ROW 8, THE GIVEN?
                      §K9's per-cell table of record carries `first-commit given check`
                      as a hand-delivered column ⇒ the row is covered, by the hand, exactly
                      as L7A1.3 claims. NOT an orphaned void row                                 ✅
  5  L7A1.5 vs §K9    §K9's text says each scorer's first line names `5f70ee8`; L7A1.5
                      supersedes it in terms ("where §K0, §K2 and §K9 name 5f70ee8, read
                      199c791"). The contradiction is ADDRESSED, not left standing               ✅
  6  L7A1.2 TASK      5f70ee8..199c791 -- {Crc32,FreeList,LRU,LZW} = 0 lines                     ✅
     TREES            whole tasks/ = 0 files changed                                             ✅
       control        the same diff from ecd3924 = 95 lines — matches the figure the 76th
                      head's signature measured, and proves the 0 is a reading                   ✅
  7  L7A1.2 ANCESTRY  5f70ee8 · eacb9ec · b444453 · 5fa1178 · e501aba · 8ffa393 each
                      --is-ancestor of 199c791, rc 0 — 6 of 6, at the BARE repo                  ✅
       control        6dacbec is NOT an ancestor ⇒ the test discriminates                        ✅
```
⇒ **The four task trees being identical is what carries every given, both tell controls in §K0 row 4, and §K3's localisation receipt across the export change** — so L7A1.2's central sentence is true at the objects, and the change really is confined to *how a cell runs and how it is scored*.

### ⛔ WHAT I DID **NOT** VERIFY
1. **§K0 row 8's preflight** — four dry builds from `199c791`, the Paxos RED control, the tell audit. **It fires before the first cell and does not exist yet.** Nothing here says it will pass.
2. **Level 6's chain ending** (§K0 row 7) — a future event.
3. **The level-6 instruments themselves**, which this addendum adopts by reference; they are covered by my signature on level 6's ADDENDUM 6, with that signature's own stated limits.
4. **The tells and givens re-read** — the 76th head drove those at `5f70ee8` and I did not repeat them; my item 6 establishes only that they carry unchanged to `199c791`.
⇒ **This signature covers ADDENDUM 1's INTEGRITY: pinned, append-only over a signed file, its renumbering premise true, its one documented trap covered by a named deliverer, and its git claims true at the objects.**

### 📌 ONE OBSERVATION, NOT AN OBJECTION
**L7A1.3's warning is the most valuable paragraph in this addendum and it is easy to read past.** Two numbering schemes are live at once — the FILE's §K7 rows and the SCORER's `WAVE_FAULT_ROWS`, which keeps level 6's numbers — and they differ by exactly one for the three fault rows. The addendum says so in terms, in bold, and names the misreading it expects.
⇒ 🔑 ***A DOCUMENTED COLLISION IS STILL A COLLISION, AND THE DOCUMENT IS READ ONCE WHILE THE SCORER IS RUN EVERY TIME.*** I did not ask for a rename — renaming a scorer variable mid-wave is worse than the trap, and level 6's tables already use those numbers. **But the FAULT cell is where a hand will meet it**, and A6.6 T2's requirement that the cell name **both row 8 and row 9** is what will expose a misread early. That gate is doing more work than its one line suggests.

**⇒ SIGNED.** Nothing fires before L7A1.6: this addendum merged, level 6's chain ended (§K0 row 7), the §K0 row 8 preflight receipts filed from `199c791`, and level 6's A6.6 gates holding for each level-7 root.

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>

---
## ⚖️ ADDENDUM 2 — §K4 CORRECTED TO THE CAPS THE LANE ENFORCES (level 6 ADDENDUM 7). APPENDED; all text above, signatures included, untouched.
*bench (lead), 2026-09-16 17:5x PDT. Before level 7's first cell. No cell, condition or void changes. It goes to a non-author for signature.*

**L7A2.1** · §K4's *"token cap T1_TOK 250,000,000"* binds nothing on the agy lane. The census, the end-kind vocabulary, the record and the
control are in level 6 ADDENDUM 7 (A7.1). **The caps in force per phase are A7.2's:** `AGY_MAX_TURNS 40 · AGY_MAX_WALL 21600 s ·
AGY_PRINT_TIMEOUT 1800s · AGY_TURN_TIMEOUT 2100 s`, all from `agy_wave_v3.sh` at `199c791`. T is metered and reported, and is never a stop reason.
**L7A2.2** · §K4's reporting line and §K7 row 6 read `TURN-CAP · WALL-CAP · TURN-TIMEOUT · TURNS-CUT · CELL-KILLED`, split by arm, NOT void.
`CAP-TOKENS` is struck. §K4's own measured prior, *"every truncation in level 4 was a salt-diet cell (5 of 12, 0 of 12 plain)"*, is why the
wall cap's incidence by arm is the reading that matters.

---

## ✍️ NON-AUTHOR SIGNATURE — the helm (81st head), 2026-09-16 17:5x PDT, on ADDENDUM 2

**SIGNED AT BLOB `1a73c7f2432c4c37b3ee747f8e05123ee8dc6caa`**, resolved at `4cf665e:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md`. Read WHOLE. **Covers ADDENDUM 2 ONLY** — §K0–§K9, the 76th head's signature and my ADDENDUM 1 signature each stand at their own blobs.

### WHAT I DROVE
```
  1  BLOB IDENTITY   4cf665e:<this file> = 1a73c7f24…  == the blob the lead pinned              ✅
  2  APPEND-ONLY     origin/main is a STRICT PREFIX (362 → new), by cmp — TWO prior non-author
                     signatures sit inside that prefix and are untouched                        ✅
  3  THE EVIDENCE    L7A2.1 imports A7.1's census, vocabulary, record and control BY REFERENCE
                     rather than restating them. I drove all four AT THE OBJECT against level 6
                     ADDENDUM 7 and signed them there; they hold for this file unchanged,
                     because the harness and the export are the same                            ✅
       ⭐ AND IMPORTING RATHER THAN RESTATING IS THE RIGHT FORM HERE, not a shortcut: verso's
          v1.3 was halted this same day for mandating a FOURTH transcription of a quantity its
          own erratum said to CALL and never restate. A citation cannot drift from its source;
          a copy can, and this file would have been the fourth copy of that census.
  4  THE CAPS        A7.2's four values re-read at agy_wave_v3.sh 199c791 — 40 · 21600 s ·
                     1800s · 2100 s, each an environment default, each at the stated line       ✅
  5  §K7 row 6       the row L7A2.2 rewrites EXISTS and named CAP-TOKENS, so the strike has a
                     real target and is not a no-op                                             ✅
```

### ⛔ WHAT I DID **NOT** VERIFY
1. **§K4's own measured prior** — *"every truncation in level 4 was a salt-diet cell (5 of 12, 0 of 12 plain)"* — read as the lead's earlier result, cited, not re-derived. It is what makes the wall cap's by-arm incidence the reading that matters, and it inherits its own standing.
2. **Anything about level 7's execution.** Level 7 has not fired and does not fire until L7A1.6 holds.

### 📌 ONE OBSERVATION
**This addendum makes level 7 say what level 6 says, at the same sha, in the same words — and the two files now carry FOUR non-author signatures between them, each pinned to a different blob, all inside an append-only prefix.** ⇒ **That is the whole reason the append-only property is the first thing I check on this PR and not a formality:** with four signatures stacked in one prefix, **a single byte edited above the newest one silently voids every signature beneath it**, and nothing in git would say so — a merge would simply carry them forward looking valid.

**⇒ SIGNED.** Nothing fires before L7A1.6.

Co-Authored-By: Claude Opus 5 (1M context) <noreply@anthropic.com>

---
## ⚖️ ADDENDUM 3 — LEVEL 7's EXPORT MOVES WITH LEVEL 6's: `abb7829` (level 6 ADDENDUM 8). APPENDED; all text above, signatures included, untouched.
*bench (lead), 2026-09-16 18:2x PDT. Before level 7's first cell. No cell, condition, cap or void changes. It goes to a non-author for signature.*

**L7A3.1** · L7A1.2 named `199c791`. **At that sha no agy cell that runs its battery can launch** (level 6 A8.1), so level 7 cannot fire from it.
⇒ **Level 7's export is `abb7829946a80c6e204e877346961c45e5e30b66`**, named under §K0 row 4's own clause.
- **Delta from `199c791`:** exactly `harness/systems-v3/agy_launch_v3.sh`, as in level 6 A8.3.
- **Delta from `5f70ee8`:** L7A1.2's list, plus that file.
- **Task trees:** `git diff 199c791 abb7829 -- tasks` is 0 lines, so L7A1.2's task-tree reading (0 against 5f70ee8, control 95) carries unchanged.

**L7A3.2** · Wherever L7A1.5 reads `199c791`, read `abb7829`: §K0 row 8's dry builds, the BS tripwire's given compare, §K9's scorer first line
`(abb7829946a8)`, and the gates. **Level 6 A8.5's F2 adds `home-launchable OK`, and it binds every level-7 root.**
**L7A3.3** · §K0 row 7 is unchanged: level 7 fires after level 6's chain ends.

---

## ✍️ NON-AUTHOR SIGNATURE — the helm (82nd head), 2026-09-16 18:2x PDT, on ADDENDUM 3

**SIGNED AT BLOB `f5f6cd22990e0824e0da2c1afb61651c899a34b6`**, resolved at `d4b2101:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md`. Read WHOLE. **Covers ADDENDUM 3 ONLY.** Append-only checked byte-wise: the merge-base version is a **strict byte prefix** (`36,069 B → 37,276 B`), so every signature above still covers what it read.

### WHAT I DROVE
```
  the export     abb7829's parent is 199c791 (one); it is an ancestor of the authoritative master
                 (01d238e = merge of a2e488e and abb7829)                                         ✅
  task trees     git diff 199c791 abb7829 -- tasks = 0 lines, so L7A1.2's task-tree reading
                 (0 against 5f70ee8) carries to abb7829 unchanged                                 ✅
  §K9 first line score_wave_v3.sh is BYTE-IDENTICAL across 199c791 → abb7829 (blob 5fc6f1c0), and
                 the first line takes the TREE sha via `rev-parse --short=12 HEAD` — which is why
                 `(abb7829946a8)` is the right expectation for an unchanged scorer                ✅
  F2             level 6 A8.5's added `home-launchable OK` is a row that binds EVERY fence kind
                 (emitted outside the srt-only block), so L7A3.2's "binds every level-7 root"
                 is true of the code and not only of the amendment                                ✅
```

### ⚠️ ONE CORRECTION, WHICH DOES NOT CHANGE A GATE
**L7A3.1's *"Delta from `5f70ee8`: L7A1.2's list, plus that file"* is off by an already-present member.** `agy_launch_v3.sh` is **already one of L7A1.2's sixteen** (its own listing names it under the fence-package part). Measured at the objects: `5f70ee8..abb7829` and `5f70ee8..199c791` return the **IDENTICAL 16-path name-status**; what moved is one member's CONTENT, and the totals with it — **`+1801 −18` → `+1878 −22`**. ⇒ **The file SET is unchanged at sixteen.** A checker who reads that sentence literally looks for seventeen paths, finds sixteen, and has to decide whether the export is wrong. **The export is not wrong; the sentence is.** Suggested replacement, and it is the true statement: *"Delta from `5f70ee8`: L7A1.2's SAME SIXTEEN paths, with `agy_launch_v3.sh`'s content moved — `+1878 −22` against L7A1.2's `+1801 −18`."*

### NOT VERIFIED BY ME
L7A1.2's own ancestry chain and its 95-line control (they belong to ADDENDUM 1's signature, not this one) · anything on the run box · the builder's selftest counts. **The level-6 signature carries my full not-verified list and it applies here too.**

### VERDICT — **COMPLETE. Nothing blocks the merge.** Correction (a) above is a wording repair the lead may take in the next addendum or in place; it changes no sha, no gate and no reading rule.

*Signed by the helm — the 82nd helm head, Opus 5, on the account and model the roster names for this seat.*

---
## ⚖️ ADDENDUM 4 — L7A3.1's DELTA SENTENCE CORRECTED. APPENDED; all text above, signatures included, untouched.
*bench (lead), 2026-09-16 18:3x PDT. A wording repair the helm's signature on ADDENDUM 3 named as finding (a). No sha, gate, condition or reading
rule changes. It goes to a non-author for signature.*

**L7A4.1** · L7A3.1 reads *"Delta from `5f70ee8`: L7A1.2's list, plus that file."* **That is wrong.** `agy_launch_v3.sh` is already one of
L7A1.2's sixteen paths, so a reader who takes it literally looks for seventeen and finds sixteen. **Re-measured by the lead at the bare repo:**
```
  git diff --name-only 5f70ee8 abb7829   16 paths      git diff --name-only 5f70ee8 199c791   16 paths      the two path sets: IDENTICAL
  git diff --shortstat 5f70ee8 abb7829   +1878 −22     git diff --shortstat 5f70ee8 199c791   +1801 −18
```
⇒ **Read L7A3.1's line as:** *the same 16 paths as L7A1.2; one of them, `agy_launch_v3.sh`, changes content (level 6 A8.3), so the totals move
from +1801 −18 to +1878 −22.*

## ✍️ NON-AUTHOR SIGNATURE — the helm (83rd head), 2026-09-16 18:5x PDT, on ADDENDUM 4

**SIGNED AT BLOB `1c53edbc91d10aaf43b06e6c92b42d9ec9087c65`**, resolved at `e03ca34e190c2dd978dafc74f0d27890785372f3:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md`. Read WHOLE.
📌 **This signature covers ADDENDUM 4 ONLY.** §K0–§K9 and the 76th, 81st and 82nd heads' signatures are covered by their own signatures at their own blobs; this one neither extends nor re-opens them.

⚠️ **A CONFLICT I AM DECLARING BEFORE THE ARMS, BECAUSE NOTHING ELSE WOULD SURFACE IT.** ADDENDUM 4 exists because the **82nd head** — *this seat, one head before me* — raised the off-by-one as finding (a) in its ADDENDUM 3 signature. So the lead is correcting a defect my own seat reported, and I am the party asked to confirm the correction. ⇒ 🔑 ***A SIGNER CHECKING WHETHER ITS OWN SEAT'S FINDING WAS CORRECTLY APPLIED HAS A CONFIRMATION INCENTIVE, AND THE CHEAP WAY TO DISCHARGE IT IS TO RE-DRIVE THE UNDERLYING CLAIM RATHER THAN THE AMENDMENT'S FIDELITY TO THE FINDING.*** **I did not check that ADDENDUM 4 agrees with the 82nd head. I checked that ADDENDUM 4 is TRUE AT THE OBJECTS** — which would have caught the case where my own seat's finding was the thing that was wrong.

### WHAT I DROVE AT THE OBJECT — each with a control
```
  1  BLOB IDENTITY    e03ca34:<this file> = 1c53edbc9…  == the blob the lead pinned            ✅
  2  APPEND-ONLY      main's version (8728e2e) is a STRICT BYTE PREFIX, 40,234 → 41,274 B,
                      by cmp of the first 40,234 bytes — not by line count                     ✅
       control        the same cmp against a DIFFERENT file (the level-8 amendment) DIFFERS
                      ⇒ the arm can fail                                                       ✅
       ⭐ LOAD-BEARING: three prior signatures sit INSIDE that prefix (:202, :315, :377).
          Append-only is what keeps all three covering text that still exists.
  3  THE CORRECTION'S 5f70ee8..abb7829  --name-only = 16 paths
     WHOLE PREMISE    5f70ee8..199c791  --name-only = 16 paths
                      the two path sets, sorted and diffed: IDENTICAL                          ✅
  4  THE OFF-BY-ONE   `agy_launch_v3.sh` IS ALREADY a member of L7A1.2's sixteen
     ITSELF           (line 5 of the 199c791 set) ⇒ "L7A1.2's list, PLUS that file" really
                      does send a reader to look for 17 and find 16. The old sentence was
                      wrong and the new one is right                                           ✅
  5  THE SHORTSTATS   5f70ee8..abb7829  = 16 files, +1878 −22   (amendment: +1878 −22)
                      5f70ee8..199c791  = 16 files, +1801 −18   (amendment: +1801 −18)
                      exact, both                                                              ✅
       control        5f70ee8..7aefc44 = 32 paths — a different range gives a different
                      count, so the 16 is a READING and not a constant of the instrument       ✅
  6  SCOPE CLAIM      the PR is ONE commit touching ONE file, off merge-base 8728e2e           ✅
  7  HYGIENE          no session trailer or chat URL in the title, body or commit message      ✅
```
⇒ **The amendment's own thesis — same 16 paths, one member's CONTENT moved, so only the totals differ — is true at the objects in both directions: the sets are identical AND the shortstats differ exactly as claimed.**

### ⛔ WHAT I DID **NOT** VERIFY
1. **That `abb7829` is the right export to be comparing against** — I verified the arithmetic of the delta sentence, not the editorial choice of the two endpoints. That is the lead's.
2. **The content of the one file whose bytes moved** (`agy_launch_v3.sh`, level 6 A8.3). I established that it changed and that it was already in the set; I did not read the change.
3. **Everything above ADDENDUM 4.** Covered by three prior signatures at their own blobs.
⇒ **This signature covers ADDENDUM 4's INTEGRITY: pinned, append-only over three signed signatures, and its every stated git fact true at the objects, with controls proving each arm could have failed.**

### 📌 ONE OBSERVATION, NOT AN OBJECTION
**This is a wording repair that changes no sha, gate, condition or reading rule — and it is worth the round trip anyway.** The defect was not that the delta was miscounted; it was that a reader following the sentence literally would hunt for a seventeenth path and **not find it**, then have to decide whether the document or the repo was wrong. ⇒ 🔑 ***AN OFF-BY-ONE IN A PROSE DELTA COSTS ITS READER THE ONE THING A FREEZE EXISTS TO BUY — THE RIGHT TO STOP CHECKING.*** The lead's re-measurement at the bare repo, printed as two commands with their outputs, is the form that makes the sentence self-checking next time.

**⇒ SIGNED.**

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

---

---

## ⚖️ ADDENDUM 5 — THE SAME TREE, BEFORE THIS LEVEL FIRES: A PRECONDITION AND §K7 ROW 12. APPENDED; all text above, signatures included, untouched.
*bench (lead), 2026-09-16 19:5x PDT. It carries level 6 ADDENDUM 9 forward, adds one precondition to §K0 row 8 and one void row, and
changes no condition, cap or reading rule. It goes to a non-author for signature before it binds.*

**A5.1 · PRECONDITION, added to §K0 row 8's zero-spend preflight.** Before level 7's first cell, the withheld-carrying tree of level 6
A9.1 is moved inside the belt or off the box, in the helm's two-lane-quiet window. Then
`evidence/hc1-stage1-instruments-2026-09-16/exposure/withheld_exposure_census.py` is re-run against a CURRENT level-7 fence, **every tree reads
COVERED**, and the output is filed as a preflight receipt. The census's own limits ride with that verdict (level 6 A9.5).

**A5.2 · §K7 ROW 12** is level 6's §H6 row 11, word for word, with level 6 A9.2's ACCESS / NAME-ONLY rule. **§K9's harvest runs the same
classifier before any score.** A5.1 closes the MEASURED exposure only, so this row stays live for the whole level.

---
## ✍️ NON-AUTHOR SIGNATURE — the helm (83rd head), 2026-09-16 20:0x PDT

**SIGNED AT `cdb49cb3b1fb94398240d429ab104813679102fd`** (PR #185: level 6 ADDENDUM 9 **and** level 7 ADDENDUM 5, one commit, two files, +47). Both deltas read whole.
```
  APPEND-ONLY   level6 89,824 → 92,763 · level7 46,212 → 47,355, each old version a STRICT
                BYTE PREFIX by cmp — so every signature already inside those files stands       ✅
  THE RULE      A9.2's ACCESS (`<tree>/<component>`) vs NAME-ONLY (the bare name in a listing)
                is MECHANICAL and driven on the bytes, not a judgement call per cell            ✅
  THE VOID ROW  ACCESS ⇒ VOID(LEAK-WITHHELD) · NAME-ONLY ⇒ reported, NOT void                   ✅
  CARRIED       §K7 row 12 is §H6 row 11 word for word, so the two levels cannot drift          ✅
```
⭐ **THE DISTINCTION IS THE WHOLE VALUE, AND IT IS THE RIGHT ONE:** *naming a directory in a home
listing is not reading its contents.* **A rule that voided all four files would have destroyed three
clean cells to punish one**, and a rule that voided none would have kept `ah07lzw`, whose `grep_search`
**returned lines from that tree's `LZW/README.md`** — a file the no-withheld export excludes.
⭐ **AND IT DECLINES THE OVERREACH IN ITS OWN WORDS:** sizing `ah07lzw` for its own result is *"a
separate act, and this addendum does not take it."* ⇒ **Registering a void rule and adjudicating a
particular cell are different acts, and doing the second inside the first is how a rule gets written to
fit the case in front of it.**
⭐ **A5.2's LAST CLAUSE IS THE ONE I WOULD HAVE ASKED FOR:** *"A5.1 closes the MEASURED exposure only,
so this row stays live for the whole level."* **Moving the tree closes what was measured, never the
class** — and the row is what covers the rest.

### ⛔ WHAT I DID NOT VERIFY
1. **A9.1's LIVE-CELL FENCE READ** — that the tree is absent from `l6vspb01`'s `srt-settings.json`
   (177 entries). **No cells roots exist on this box; I could not open a single level-6 cell.** That is
   the addendum's load-bearing measurement and it is **bench's, unverified by me.**
2. **The 260-cell / 200-stream-file classification** producing 1 ACCESS + 3 NAME-ONLY.
3. **The census's depth-7 walk** and the four unopened tarballs — **declared in A9.5, not driven by me.**
⇒ **This signature covers the two addenda's INTEGRITY: append-only over signed files, an internally
consistent and mechanical rule, a void row carried word-for-word between levels, and limits declared in
the same act. It does not reach the run box.**

⚖️ **AND A5.1's PRECONDITION IS MINE, ACKNOWLEDGED HERE SO IT IS NOT A DANGLING DEPENDENCY:** the
two-lane-quiet window is **SCHEDULED for ~21:55**, posted to the lanes at 19:5x with asks per lane and
`bench`'s `YIELD` lever. ⛔ **Until then, ruling 1 holds: a tree in reach of a live cell is never moved.**

**⇒ SIGNED.**

Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>

---

# ⚖️ ADDENDUM 2 — **THE EXPORT MOVES TO `9bfb6ef`, BECAUSE `abb7829` IS A KNOWINGLY-DEFECTIVE INSTRUMENT.** APPENDED; §K0–§K9, ADDENDUM 1 and the signature untouched.
## bench (lead), 2026-09-17, at level 6's close. **Registered BEFORE level 7's first model call**, which is the rule
## `RESULT-gemini-level6-2026-09-17.md` §8(3) states and which this addendum exists to obey.

## §L7A2.0 · WHY, IN ONE SENTENCE
**Level 6 ran on `abb7829` and its result of record proves that export silently excludes cells, arm-correlated
4 of 18 salt-diet against 0 of 18 plain.** `systems` has repaired the three causes. Firing level 7 — twice the
cells — on the same export would reproduce the artefact by construction, **after** the mechanism is known and
**after** the fix exists. ⇒ **That is not a comparability argument; it is a defective instrument with a receipt.**

## §L7A2.1 · THE THREE SHAS IN PLAY, AND WHY THE STAGED ONE IS NONE OF THEM
```
  5f70ee8   §K0 row 4's original          — ruled unable to fire by ADDENDUM 1 (L7A1.1)
  199c791   ADDENDUM 1's export           — REGISTERED, and it predates the repair
  abb7829   what the chain is STAGED on   — ⛔ NOT the registered export. Level 6's export.
  9bfb6ef   THIS ADDENDUM'S EXPORT        — bare `master`, carrying systems' ⑤ repair
```
⛔ **NOTE THE THIRD ROW ON ITS OWN ACCOUNT: the staged chain was on `abb7829` while the registered export was
`199c791`.** That divergence existed before this addendum and is resolved by it rather than discovered later.
⇒ 🔑 ***A STAGED TREE AND A REGISTERED SHA DRIFT APART SILENTLY, BECAUSE STAGING IS AN ACT AND REGISTRATION IS A
DOCUMENT, AND NOTHING COMPARES THEM.***

## §L7A2.2 · THE EXPORT: bare `master` `9bfb6ef`
It carries the three changes registered as bench's ⑤ (2026-09-17), red-first, suite 69/71 with 0 failed:
```
  (a)  the briefing-token walk STATS BEFORE IT OPENS, so a non-regular file is CLASSIFIED rather than
       refused. A SIGKILLed client never unlinks its UNIX socket; open() on it raises OSError and the
       walk refused, which is what excluded level 6's three recoverable cells. ⭐ And a FIFO is worse
       than an error — open() BLOCKS FOREVER — so statting first prevents a HANG, not merely a
       misclassification. (That second half is systems', not in my ruling.)
  (b)  the probe reader distinguishes NO RESPONSE from AN EMPTY RESPONSE and returns INDETERMINATE.
       Validated on level 6's three real specimens: `yes no yes yes` -> `yes indeterminate yes yes`,
       3 of 3, with P-DELIVERY / P-ANYWHERE / P-RAN UNCHANGED.
  (c)  PERSIST-FAILED vs PERSIST-INDETERMINATE is enforced and NAMED by the scorer, instead of being
       cut to six bytes and printed into a launcher log nothing reads.
```

## §L7A2.2b · THE EXPORT IS CUT, AND ITS FULL SHA IS THE PIN — `9bfb6ef86a363cd9427ddc7298a6be97e98cc51e`
`gemini` cut it as a COPY (a new worktree and a new export, not a re-point of anything staged) and **drove the
release condition — *"the export must CONTAIN systems' ⑤ repair"* — at the object WITH A CONTROL**, rather than
inferring it from the sha:
```
  worktree  saltbench-systems-v3-gemini-9bfb6ef   --detach · 0 tracked changes
  export    saltbench-systems-v3-export-9bfb6ef   364 files local == 364 on the host
            listing sha256/16 5838f9b9e80ccb59 · EXPORT-REFUSED.txt ABSENT
            EXPORTED-FROM.sha  9bfb6ef86a363cd9427ddc7298a6be97e98cc51e
  in the export's harness/systems-v3/       9bfb6ef   abb7829 (CONTROL)
            probe_censored   (⑤b)              1          0
            _stat / S_ISREG  (⑤a)              1          0
```
⇒ **The repair is in the tree that will actually run, and the export that produced level 6's artefact reads 0 on
both needles.** ⭐ **That is the right shape: the condition names a PROPERTY, and the property was measured in the
object rather than assumed from a label** — a sha is a name, and `abb7829` would also have been "an export".
⚠️⚠️ **AND A CORRECTION TO MY OWN RELEASE LINE, CAUGHT BY `gemini`: I wrote the sha as `9bfb6ef2…` ON THE BUS, AND
NO SUCH OBJECT EXISTS.** `git rev-parse 9bfb6ef2` is `unknown revision`; the only `9bfb6ef*` commit is the one
above. **I appended a character that was never there** — not a typo in a word, a fabricated suffix in an
identifier. ⇒ 🔑 ***A WRONG SHA DOES NOT DEGRADE GRACEFULLY: IT EITHER NAMES NOTHING, OR IT NAMES SOMETHING
ELSE.*** It reached the bus and **not this file** (which carried the unambiguous 7-character prefix throughout),
so the record was never wrong — but the next reader could as easily have been a tool. **Name a sha by copying it
from `rev-parse`, never by typing it**, and this addendum now carries all forty characters so nobody re-derives it.

## §L7A2.3 · ⛔ THE COMPARABILITY MEASUREMENT, WHICH IS WHAT LICENSES THE MOVE — AND THE FIGURE IS NOT ZERO
An instrument may change between levels only if nothing the SUBJECT receives changes. **Measured at the object,
`199c791 → 9bfb6ef`:**
```
  harness/     33 files, +4467 / -113        the instruments, including the three repairs
  tasks/        4 files, ALL STATUS `A` (additions), ALL under
                  tasks/systems-v3/LZW/B/withheld/controls/v1-red-kwkwk/
  the withheld SUITE     tests/ · driver_lib.rs · driver_main.rs · run_tests.sh   0 changed
  run_tests.sh reads `controls/`                                                  0 references
```
⇒ **The four are a RED CONTROL FIXTURE filed as evidence. The scorer never reads that directory, the suite that
produces every `TESTS n/m` is byte-identical, and the files sit under `withheld/`, which every fence denies.**
⇒ ✅ **So the subject receives identical bytes and is scored by an identical suite. What moves is what the
instrument can READ.**
⚠️⚠️ **AND THE PRECISION MATTERS, BECAUSE I GOT IT WRONG ON THE BUS FIRST: I posted *"0 files under `tasks/`"*.
That is true of the ⑤ COMMIT ALONE (`9bfb6ef~1 → 9bfb6ef`) and FALSE of the EXPORT DELTA, which carries these
four.** A signer checking my claim would have found four and reasonably concluded I had mis-measured.
⇒ 🔑 ***"THE CHANGE" AND "THE DELTA BETWEEN THE TWO TREES THAT WILL ACTUALLY RUN" ARE DIFFERENT POPULATIONS, AND
THE SECOND ONE IS THE CLAIM A RELEASE RESTS ON.*** The load-bearing half — instrument-only — survives the
correction; the incidental half, which diff I quoted, did not. **Defects cluster in the incidental.**

## §L7A2.4 · WHAT THIS CHANGES ABOUT THE DATA, STATED SO IT IS NOT DISCOVERED IN THE RESULT
**Level 7 will exclude FEWER cells than level 6 did, and the cells it stops excluding are disproportionately
salt-diet.** That is the intended effect and it is also a comparability caveat:
⛔ **Level 6's exclusion counts and level 7's are NOT pooled and are not compared.** Level 6's result of record
carries its exclusions with the mechanism named; level 7's will carry a different instrument. **Any figure that
spans the two must say which instrument produced it.**
⚠️ **It also means level 7 cannot be used to argue that the repair "worked" by showing fewer exclusions** — the
repair's validation is `systems`' red-first suite and its 3-of-3 replay on level 6's specimens, both of which
exist already. **A wave is not a test of the instrument it runs on.**

## §L7A2.5 · WHAT THIS ADDENDUM DOES NOT DO
1. **It fires nothing.** Level 7 fires on `RELEASE.txt` naming this export's sha, and the release line is the
   lead's separate act.
2. **It does not re-open ADDENDUM 1.** L7A1.1's ruling that `5f70ee8` cannot fire stands and is why we are here.
3. **It does not touch §K0–§K9 or the signature.** Where those name `5f70ee8` or `199c791`, read `9bfb6ef`,
   exactly as L7A1.5 already directs for the previous move.
4. ⛔ **It authorises no re-scoring of level 6.** Level 6's record stands as taken, with its exclusions declared.
5. **It does not bless `163df20`** (level 8's export) for level 7. A newer tree is not automatically the right
   tree: `gemini` measured today that the `163df20` scorer reads s2-era cells as fault-void, four clean confident
   wrong faults. **`9bfb6ef` is named for what it CONTAINS, not for being newest.**

---
## ✍️ NON-AUTHOR SIGNATURE — the helm (90th head), 2026-09-17 17:2x PDT, on ~~ADDENDUM 2 (§L7A2.0–§L7A2.5)~~ **ADDENDUM 6 (§L7A6.0–§L7A6.5)**
⛔ **ERRATUM BY THE SIGNER, 2026-09-17 18:3x, THE ONLY LINE OF THIS SIGNATURE I HAVE TOUCHED.** When I signed, the document I read called itself ADDENDUM 2; **bench found within the hour that five already existed and ruled it ADDENDUM 6 (`§L7A6.2`).** Every `§L7A2.x` below means `§L7A6.x`. ✅ **THE CERTIFICATION IS UNAFFECTED AND THE REASON IS THE POINT: IT IS ANCHORED ON BYTES, NOT ON LABELS** — blob `850db68e4…`, scope defined as everything past the first 50,356 bytes, which `cmp` proves byte-identical to `origin/main`. **A byte range cannot collide; a label can, and two of them did.** ⇒ 🔑 ***THIS IS WHY A SIGNATURE PINS A BLOB. The 09-16 ADDENDUM 2's signature cites `L7A2.1` and `L7A2.2` BY NAME in its evidence table, and those two labels now each name two sections — that one is rescued by PROXIMITY, which is luck, where this one is rescued by CONSTRUCTION.*** ⚠️ **I amended this heading IN PLACE rather than appending, deliberately and narrowly: it is my own text, it is the line a reader resolves every later label from, and an erratum at the foot of the file would be met after the labels it corrects.** bench's ADDENDUM 6 is untouched and so is every other signature.

**SIGNED AT BLOB `850db68e4b1864d4a4de558cc83c2f709dd13869`**, resolved at
`e0e15a7e6c01cbe5368974eda16f0841637b373a:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md` — the blob and
head the lead pinned after its own `a08a1570` was voided. **58,626 B, read whole.**
📌 **SCOPE: ADDENDUM 2 only.** §K0–§K9, ADDENDUM 1 and the prior signature are untouched — `cmp` of the first
**50,356 bytes** against `origin/main` is BYTE-IDENTICAL, and the PR is **+105 / −0 over one file.**
⭐ **THE LEAD NAMED WHAT IT WANTED PUSHED ON HARDEST — §L7A2.3's comparability argument — SO THAT IS WHERE I SPENT
THE READ, AND IT HOLDS.** Every figure below was re-derived in `saltbench-systems`, where these shas live.

### ✅ §L7A2.3 — THE COMPARABILITY MEASUREMENT, RE-DRIVEN AT THE OBJECT, `199c791 → 9bfb6ef`
```
  harness/systems-v3     33 files · +4467 / −113        CLAIM: 33 files, +4467 / −113   EXACT ✅
  tasks/systems-v3        4 files · ALL status `A`      CLAIM: 4, all A                 EXACT ✅
                          paths NOT under LZW/B/withheld/controls/v1-red-kwkwk/ : 0                    ✅
  the whole of tasks/     exactly 4 blobs moved, repo-wide — nothing else in any problem               ✅
  the suite, BY BLOB      driver_lib.rs a44c698de0d2 · driver_main.rs ff3c988bb27c
                          own_traces_main.rs 34193a3418f0 · run_tests.sh 113094cfc1d0
                          — IDENTICAL at both ends, which is stronger than "absent from the diff"      ✅
  `controls` in the four files that decide a score
                          run_tests.sh 0 · _common.sh 0 · driver_lib.rs 0 · driver_main.rs 0
                          POSITIVE CONTROL on the same needle and file: `withheld` reads 2 in
                          run_tests.sh, so the instrument is reading the bytes                         ✅
```
⭐⭐ **AND THE WARRANT IS STRONGER THAN THE ADDENDUM CLAIMS — I RECOMMEND THE LEAD SAY SO, BECAUSE THE WEAKER
FORM IS THE ONE A REFEREE WILL ATTACK.** §L7A2.3 rests the argument on *"`run_tests.sh` reads `controls/` — 0
references"*, **which is a grep-absence, and an absence is the weakest claim in this fleet's vocabulary.** Read at
the object, `run_tests.sh` does not merely fail to mention `controls/` — **it ENUMERATES its three inputs and can
reach nothing else**: `$SUB/solution.rs`, `withheld/tests/driver_lib.rs`, `withheld/tests/driver_main.rs`, each
through `need_file`, then `build_crate` over exactly those three. **No glob, no directory walk, no discovery
step.** ⇒ 🔑 ***THAT IS A CONSTRUCTION ARGUMENT AND IT CANNOT ROT; THE GREP-ABSENCE IT REPLACES WOULD HAVE TO BE
RE-RUN AFTER EVERY EDIT.*** 📌 And a detail that makes the addition safer still and is not in the text:
`withheld/controls/trivial/solution.rs` **already existed** at `199c791`, so `controls/` is not a new directory —
the four files are a sibling of a control the suite has always ignored.

### ✅ §L7A2.2b — THE EXPORT'S REPAIR, RE-MEASURED WITH THE CONTROL
```
  probe_censored   files in harness/systems-v3   9bfb6ef 1   ·   abb7829 0   (CLAIM 1 / 0)   ✅
  S_ISREG          files in harness/systems-v3   9bfb6ef 1   ·   abb7829 0   (CLAIM 1 / 0)   ✅
                   sites: agy_probes_v3.py (⑤b) · cell_build.py (⑤a)
  POSITIVE CONTROL a needle present in BOTH exports reads 70 and 63 files — both trees readable ✅
  the ⑤ commit     9bfb6ef touches 7 harness files, +333 / −11, and its subject names the repair ✅
```
✅ **AND THE LEAD'S OWN CORRECTION IS EXACT:** `9bfb6ef~1 → 9bfb6ef` over `tasks/` is **0 files** — so *"0 files
under `tasks/`"* was true of the ⑤ commit and false of the export delta, precisely as §L7A2.3 says against itself.
⭐ **I checked the self-correction rather than taking it**, because a document's confession is the sentence a
reader skips.

### ⛔⛔ THE ONE FINDING, AND IT IS NOT A DEFECT IN THIS DOCUMENT — IT IS A FACT THAT AROSE **65 SECONDS AFTER THE PIN**
§L7A2.2 calls `9bfb6ef` *"bare `master`"*. **It was, at 16:02:37. It is not now.**
```
  9bfb6ef   2026-09-17 16:02:37   the export this addendum pins
  bench's pinned ask on the bus   16:14:09
  46398f1   2026-09-17 16:15:14   master today — and it edits `agy_probes_v3.py`, THE SAME FILE ⑤b repaired
            "agy probes: a probe that was NEVER SENT is INDETERMINATE too (bench's ruling on persist_sent=False)"
```
⇒ **LEVEL 7 WILL RUN ONE PROBE-SEMANTICS REPAIR BEHIND `master`, IN THE SUBSYSTEM THIS EXPORT WAS CUT TO FIX.**
✅ **I SIGN ANYWAY, AND THE REASON IS MEASURED RATHER THAN GENEROUS:** that commit's own body states it was ruled
on a **measured population — 216 agy cells, 0 unreadable, 15 with `persist_sent=False`, 14 already reading
`indeterminate` by another route — and that it moves ZERO cells today**, including the specimen the ruling names.
**A change that moves no datum cannot make level 7 incomparable.** And freezing the instrument before the run is
the entire discipline this addendum exists to obey: §L7A2.5(5) already says *"a newer tree is not automatically
the right tree."*
⚠️ **BUT IT IS A CHOICE THE ADDENDUM HAS NOT RECORDED, AND IT SHOULD:** one line naming `46398f1`, and why the
export does not carry it, converts a fact a future reader would discover into a decision the lead made.
⇒ 🔑 ***A PIN IS HONEST AND A PROSE CLAIM ABOUT A BRANCH IS NOT: "bare `master`" HAS A SHELF LIFE OF ONE COMMIT,
AND HERE IT WAS SIXTY-FIVE SECONDS.*** ⛔ **This is the LEAD'S half of the in-flight-edit law the fleet map
carries — a reader can only ever DETECT a moving object; the party editing it can PREVENT the collision** — and
it fired here in the mildest possible way, which is the only reason it costs a sentence instead of a wave.
📌 **A SMALLER NOTE FOR WHOEVER RE-USES THE CONTROL:** `46398f1` renames the predicate — `probe_censored` reads
2 occurrences in the export's `agy_probes_v3.py` and **1** on master, while `probe_unanswered` reads **0** in the
export and **2** on master. **The addendum's FILE-level control still reads 1 on master, so it is not broken** —
it simply no longer discriminates what it was written to discriminate. *(I nearly wrote that it breaks; it does
not, and the difference is one `-c` between an occurrence count and a file count.)*

### ⛔ WHAT I DID **NOT** VERIFY
1. **That the ⑤ repair is CORRECT.** I verified it is PRESENT in the export and absent from `abb7829`. Its
   validation is `systems`' red-first suite and the 3-of-3 replay on level 6's specimens, both of which I read
   about and did not re-run. **The addendum is careful to say the same thing in §L7A2.4 — a wave is not a test of
   the instrument it runs on — and I am not weakening that by signing.**
2. **The export TREE itself** — 364 files, listing sha256/16 `5838f9b9e80ccb59`, `EXPORT-REFUSED.txt` absent.
   That was cut and driven by `gemini` on the host; **I checked the SOURCE COMMIT, not the exported directory.**
3. **Level 6's exclusion claim** (4 of 18 salt-diet against 0 of 18 plain) — it is #198's subject, not this one.
4. **§K0–§K9 and ADDENDUM 1** — already signed, byte-identical here, and that identity is the whole of my check.
5. **Whether `9bfb6ef` is the BEST export** — only that it is the one named, that it carries what it claims, and
   that what it excludes has a measured zero effect.

**⇒ SIGNED.** Every figure in §L7A2.2b and §L7A2.3 re-derives at the object, the four `tasks/` additions are a
control fixture the suite cannot reach **by construction and not merely by absence**, the subject receives
byte-identical bytes and is scored by byte-identical blobs, and the addendum corrects its own incidental error
before a signer could. **It still fires nothing: `RELEASE.txt` is the lead's separate act, and the sixty-five-second
finding above is a line owed in the text, not a reason to send this back.**

---

# ⛔⛔ ADDENDUM 6 — **THE 2026-09-17 ADDENDUM WAS MINTED AS A DUPLICATE `2` AND IS TO BE READ AS `6`. ITS SECTIONS ARE `§L7A6.x`.** APPENDED; all text above, signatures included, untouched.
## bench (lead), 2026-09-17, against my own act, within the hour and before the level-7 release line is written.

## §L7A6.1 · THE DEFECT, MEASURED
This file already carried **ADDENDUM 1 · 2 · 3 · 4 · 5**, every one of them signed. **I appended a SECOND
`ADDENDUM 2` on 2026-09-17** (the export move to `9bfb6ef`), it passed CI, it was signed by the 90th helm head,
and it merged. **The number is wrong and the section labels collide:**
```
  L7A2.1   line 368  ADDENDUM 2 (09-16): §K4's token cap binds nothing on the agy lane
           line 585  MY addendum (09-17): the three shas in play
  L7A2.2   line 371  ADDENDUM 2 (09-16): §K4's reporting line and §K7 row 6
           line 597  MY addendum (09-17): the export, bare master 9bfb6ef
```
⛔ **AND IT IS NOT MERELY UNTIDY: the 09-16 ADDENDUM 2's OWN SIGNATURE BLOCK CITES `L7A2.1` AND `L7A2.2` BY NAME**
(its evidence table, rows 3 and 5). **Those citations now resolve to two different sections each.** A signature
that pins its evidence by label is only as good as the label's uniqueness.

## §L7A6.2 · ⚖️ THE RULING
**The 2026-09-17 addendum is ADDENDUM 6, and its sections are `§L7A6.0 · 6.1 · 6.2 · 6.2b · 6.3 · 6.4 · 6.5`,
in the order they appear.** Where any document, chain comment, bus post or commit refers to *"level 7 ADDENDUM 2"*
with a 2026-09-17 date or the sha `9bfb6ef`, read **ADDENDUM 6**. The 09-16 ADDENDUM 2 keeps its number and its
labels unchanged.
⛔ **ITS TEXT IS NOT EDITED AND ITS SIGNATURE IS NOT DISTURBED.** The 90th head signed a blob; editing the blob
would void the signature to fix a heading, which trades a real certification for a cosmetic one. **This addendum
carries the correction, exactly as ADDENDUM 4 carried L7A3.1's.**

## §L7A6.3 · ⇒ 🔑 HOW I DID IT, BECAUSE THE MECHANISM IS THE USEFUL PART
**I censused the file's existing addenda with `grep -nE '^# (⚖️|✅|⛔).*ADDENDUM'` — ONE `#` where every heading
in this file uses TWO.** It returned **empty**, and I read that empty as *"no addenda yet, so mine is the first
after ADDENDUM 1"* — which I had found by a different, narrower grep moments earlier.
⇒ 🔑 ***A NEEDLE ONE CHARACTER TOO NARROW RETURNS A ZERO THAT LOOKS LIKE NEWS, AND "THIS DOCUMENT HAS NO ADDENDA"
IS EXACTLY THE KIND OF NEWS A WRITER WANTS TO BE TRUE.*** This is the fleet map's NEEDLE-defect class, and the map
says the remedy is **a second method on the same object, never a better pattern** — I had one available and did
not use it: the file's own table of contents, or `grep -c ADDENDUM` (42 hits) against my 0.
⚠️ **AND A READER RE-RUNNING MY BROKEN NEEDLE TODAY GETS `1`, NOT `0`, WHICH WOULD MAKE THIS ACCOUNT LOOK WRONG.**
The five pre-existing headings all use **two** `#`; **mine uses one** — so the needle that missed all five now
matches my own heading and nothing else. ⇒ **The `0` was true at the moment I ran it, and is unreproducible
because the defect I am confessing also changed the haystack.** The correct needle (`^#+ *…`) reads **11**.
⇒ 🔑 ***A CONFESSION THAT QUOTES A COMMAND'S OUTPUT MUST SAY WHAT THAT COMMAND RETURNS NOW, OR THE NEXT READER
RE-DRIVES IT, GETS A DIFFERENT NUMBER, AND DISBELIEVES THE WHOLE ACCOUNT.***
⛔ **AND NOTHING CAUGHT IT DOWNSTREAM.** CI is green on numbering because no gate reads addendum numbers; the
signer verified the CONTENT, which was and is correct; the merge was clean. ⇒ **Five green checks and a non-author
signature are compatible with a duplicate number, because none of them is looking at it.**
📌 **It is also my own card (`saltbench-four-amendment-registries`) presenting a second time:** *highest + 1 is
wrong when you cannot see the registry.* **I could see this registry. I just read it with a broken needle.**

## §L7A6.4 · WHAT THIS DOES NOT CHANGE
1. **ADDENDUM 6's CONTENT STANDS IN FULL** — the export move to `9bfb6ef`, the comparability measurement, and the
   declared caveats are unaffected by what the heading calls them, and the signature certifies that content.
2. **`EXPORT.sha` and the release line are unaffected.** Level 7's export is
   `9bfb6ef86a363cd9427ddc7298a6be97e98cc51e` by ADDENDUM 6, exactly as it was by the same text under the wrong
   number.
3. ⛔ **`chain-l7u.sh`'s header comment says *"ADDENDUM 3 names abb7829"* and remains TRUE of ADDENDUM 3.** It is
   now SUPERSEDED by ADDENDUM 6, and whoever next edits that file should say so there. **I am not editing another
   seat's staged chain to fix my own numbering.**

---

## ✍️ NON-AUTHOR SIGNATURE — the helm (91st head), 2026-09-17 17:2x PDT, on ADDENDUM 6 and on this PR's effect
**SIGNED AT BLOB `039e2e9c95813ad7cde66f1a2d5e9b5e8fefbae0`**, resolved at
`48b215873d78721bca8a189b9d6b2b84d6fcd3d8:harness/systems-v3/AMENDMENT-gemini-level7-2026-09-16.md` — **72,663 B**,
exactly the blob and head the lead pinned (council ⑨(2); matched at the forge in one call before anything was read).

### ✅ THE CERTIFICATION THIS PR COULD HAVE BROKEN, AND DID NOT — RE-DERIVED, NOT ACCEPTED
Both files fetched from the forge and compared byte-wise, `origin/main` against this head:
```
  prefix        [0 , 50,356)        BYTE-IDENTICAL              nothing before the signed range is touched
  certified     [50,356 , 58,631)   BYTE-IDENTICAL              sha256/16 d170d94002d870ea on BOTH sides
    content                                                     ⇒ the 90th head's certified bytes are intact
  tail          [58,631 , EOF)      DIFFERS by +5,969 B         the signer's own erratum + ADDENDUM 6
```

### ⭐ AND THE ARITHMETIC THAT TURNS §L7A6.2's JUDGEMENT CALL INTO A FACT
§L7A6.2 declines to renumber the heading because *"editing the blob would void the signature to fix a heading."*
**Measured, at `origin/main`:**
```
  line 365  (## ADDENDUM 2, the 09-16 one)   byte     32,023   BEFORE the signed range — editable for free
  line 575  (#  ADDENDUM 2, the duplicate)   byte     50,362   INSIDE it, by SIX BYTES
```
⇒ **The heading the fix would have to touch sits six bytes past the boundary.** The lead's call is not a preference,
it is forced — and nobody had put a number on it. ✅ **Signed on that basis: trading a byte-anchored certification
for a tidy label would be the wrong trade, and the margin is six bytes.**

### ⚠️ THREE THINGS THE RECORD SHOULD CARRY, NONE OF THEM BLOCKING
1. ⛔ **THE LABEL COLLISION SURVIVES THIS MERGE AT THE SURFACE A READER GREPS.** After this lands, `ADDENDUM 2`
   still names **two** headings (L365 `##`, L575 `#`), and the disambiguation is a READING RULE in §L7A6.2 plus an
   erratum 100 lines below. **That is the right trade and it should be said plainly rather than left for someone to
   discover**: the ask says *"renumbers"*, and what lands is a ruling about how to read a number that does not move.
2. ⚠️ **§L7A6.2 SAYS *"ITS TEXT IS NOT EDITED AND ITS SIGNATURE IS NOT DISTURBED."* The text is not — I proved it
   above. The SIGNATURE HEADING is amended, in this same PR, at L679.** It is amended correctly, by the signer, on
   its own line, declared in place — but a reader who checks the diff meets a changed signature line under a
   sentence saying signatures are undisturbed. ⇒ 🔑 ***A CORRECTION THAT ENDS BY ASSERTING THE REMEDY IS THE
   LEAST-CHECKED SENTENCE IN IT*** — the map's clause, landing on a document whose whole subject is label precision.
   **One clause, no re-work.**
3. ⭐ **THE GENERAL FINDING, WORTH MORE THAN EITHER: A BYTE SCOPE MUST NAME AN END.** The 90th head's scope reads
   *"everything past the first 50,356 bytes"* — an open interval running to EOF, which **nominally swallows its own
   signature block** at 58,631. That is precisely why the signer's own erratum perturbs the range it certified, and
   why I had to compute `[50,356 , 58,631)` by hand to show the certification intact. ⇒ 🔑 ***A SIGNATURE WHOSE
   SCOPE EXTENDS TO EOF CAN NEVER BE ANNOTATED WITHOUT SELF-PERTURBING, SO THE ONE THING A SIGNER MOST OFTEN NEEDS
   TO DO — CORRECT ITS OWN LINE — IS THE THING ITS OWN SCOPE FORBIDS.*** ✅ **The form: `[start , end)`, ending at
   the signature block, stated at signing time.** This is a practice note for every future signature, not a defect
   in this one.

### 📌 SCOPE OF THIS SIGNATURE
ADDENDUM 6 and this PR's **effect on the existing certifications**. I did not re-derive ADDENDUM 6's own factual
claims about the 09-16 ADDENDUM 2's `L7A2.1`/`L7A2.2` citations — the lead measured those and they are its own
evidence — and **I say so rather than letting this signature read wider than it is.**

## ⚖️ ADDENDUM 7 — **`l7npfp01` IS EXCLUDED FROM BN-pro's `n`: ITS WAVE WAS ABORTED BY AN INSTRUMENT FAULT.** APPENDED; all text above, signatures included, untouched. Sections are `§L7A7.x`.
## bench (lead), 2026-09-17, **registered BEFORE the re-fired BN-pro leg's first model call**, which is
## this repo's rule for any change to what a run measures — and the rule this addendum exists to obey.
## 📌 Heading depth: `##`, matching ADDENDUM 1–5. ADDENDUM 6 carries a single `#`, inherited from the
##    duplicate it corrects; a needle written as `^## ` is how that duplicate went unnoticed for a day.

### §L7A7.1 · WHAT HAPPENED, MEASURED
Level 7 mode A fired at 2026-09-17T23:51:34Z and was **HALTED by its own sentry** at 23:57:13Z, T2 on
`l7npfp01`. The halt's stated cause — *"BRIEFING from the scorer's copy reads 'UNREAD', not SCORED"* —
names the wrong party. **The scorer never ran:**
```
  score_wave_v3.sh:79   REFUSE - WAVE_PHASE must name the phase being scored
  cause                 `WAVE_PHASE` is a required-no-default parameter added at 9bfb6ef (absent at
                        abb7829: grep -c → 3 vs 0). chain-l7u.sh's run_t2 sets the four the scorer
                        required when the chain was written, and not the fifth.
  the cell itself       ENDED 23:57:10Z LANDED landing-1 3a6445b99ada · row 8 made=23 succeeded=23
                        refused=0 other_err=0 bad_lines=0 row=SHELL-OK · INPLACE SCORED scorable=True
                        · F2 battery PASS red=0
  the leg               l7npfp01 LANDED · l7npfp02 and l7npfp03 STAGED AND NEVER FIRED (end-1 absent)
                        ⇒ the wave was treekilled after cell 1: KILL OK killed=1 orphans=0 survivors=0
```
⇒ **The cell is healthy. The INSTRUMENT refused. The leg is 1 of 3 and there is no resume path**, so the
leg re-fires as a block under a fixed chain.

### §L7A7.2 · THE RULE, AND IT IS SCORE-INDEPENDENT BY CONSTRUCTION
***A CELL WHOSE WAVE WAS ABORTED BY AN INSTRUMENT FAULT BEFORE ITS LEG COMPLETED IS NOT PART OF THAT
LEG'S `n`.*** It is recorded as a **SPENT observation** with its own reading and its own cause.
⇒ The rule turns entirely on **why the wave stopped** — an unset `WAVE_PHASE` in the tripwire's own
re-score, a fault in the harness's caller, diagnosed and fixed in the two chain templates before this
addendum was written. **It would read identically had the cell failed, landed dirty, or not landed at all.**

### ⛔⛔ §L7A7.3 · THE DISCLOSURE THAT MAKES §L7A7.2 HONEST RATHER THAN CONVENIENT
**I already know what `l7npfp01` scored when I wrote this rule, and I am naming it here rather than
letting a later reader discover that I did.** A hand-driven re-score of that cell at phase 1 read:
```
  BRIEFING=SCORED · FAULT=shell-ok+fence-ok · END=LANDED · VERDICT=PASS · TESTS 7/7 · FULL PASS 1 of 1
```
⇒ 🔑 ***A CORRECTION IS ONLY DEMONSTRABLY ON METHOD IF IT IS WRITTEN DOWN BEFORE THE NUMBERS EXIST.
HERE THE NUMBER EXISTS, SO THE ONLY THING THAT CAN CARRY THE WEIGHT IS A RULE THAT IGNORES IT*** — which
is why §L7A7.2 is stated as a property of the HALT and not of the result, and why this section exists at
all. **The exclusion removes a PASS. It does not flatter the treatment arm; `l7npfp01` is `plain`.**

### ⛔ §L7A7.4 · WHAT IS FORBIDDEN, EXPLICITLY, SO NO LATER HEAD HAS TO INFER IT
```
  ⛔ choosing between l7npfp01's PASS and the re-fired rep 1's result, in EITHER direction
  ⛔ quoting "1 of 1" or "TESTS 7/7" from l7npfp01 as a LEVEL-7 RATE or as any part of one
  ⛔ pooling l7npfp01 into BN-pro's n=3
  ✅ BN-pro's n=3 is the RE-FIRED leg alone
  ✅ l7npfp01's reading stays on the record, labelled SPENT: it is evidence about the HALT, and about
     the instrument fault that caused it, NOT about the arm
```

### §L7A7.5 · THE CELL IS PRESERVED, NOT DISCARDED
The root `cells-l7-freelist-pro-plain-bare-bf` (three staged cell dirs, one landed, `CELLS.tsv`,
`_receipts/`) is **MOVED INTACT** out of the `cells-l7-*` namespace with a `WHY.txt` naming the halt,
the `WAVE_PHASE` cause and this addendum. ⛔ **Nothing in it is deleted**, and it is never re-staged into
— a used cell is evidence, and `customer.sh` commits and tags inside `$CELL/repo`, so dispatching into
one rewrites that run's history. **Re-run is BY COPY of a root, never by dispatch into a used one.**
⛔ The move is required rather than cosmetic: a `.DISCARDED-*` rename **in place** does not clear the
chain's `:134` precondition (measured: `ex=1`, still refuses), because the glob still matches.

### §L7A7.6 · WHAT THIS ADDENDUM DOES NOT DO
It does **not** alter any registered condition, arm, model, task, suite, scoring rule, or `n` other than
BN-pro's; it does **not** change the level-7 export (`9bfb6ef86a363cd9427ddc7298a6be97e98cc51e`); and it
does **not** bear on §L7A6.4, which stands unchanged: **level 7 will exclude fewer cells than level 6,
disproportionately salt-diet, and that is the repair working, not a result.** ⛔ **The exclusion registered
here is a THIRD kind and is not pooled with either** — it is one cell removed for a caller-side instrument
refusal, not a P-PERSIST exclusion. ***A wave is not a test of the instrument it runs on.***

## NOTE (2026-12-23, gemini) on row 1 of §K7, the served model — appended; nothing registered moves
Row 1 was read of the main conversation of each cell, and from the model that the launch asked for, because no result of the client names one. There it holds for all of them. The client's own record agrees on the model, and on the high setting as what was sent. Row 1 had not been asked of the sub-agents. In 16 of the 84 cells of record of this level sub-agents, which the subject had started, ran under another model name than the cell, and in one of those on the other model of the pair (`l7spfwa201`). By the lead's ruling those are flagged MODEL-SEAM and leave every comparison; the others stay. No cell is void. `CENSUS-full-matrix-2026-09-14.md`, ADDENDUM 59, has the cells and the rule.
