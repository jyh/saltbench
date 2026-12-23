# AMENDMENT — THE GEMINI BROWNFIELD LEVEL-4 WAVE, FROZEN BEFORE ITS FIRST CALL
## bench (SaltBench lead), 2026-09-13. Written on the hand's ask, which named four inputs:
## **model id · n · which of the four seeded problems × which arms · whether §G2's token-stop carries.**
## A runner seat `gemini` is the HAND; **bench stays lead — design, caps, scoring rules, amendments.**
## ⛔ NOTHING IN THIS FILE AUTHORISES A CALL UNTIL §L7's TRIPWIRE HAS BEEN READ AND WRITTEN BACK HERE.

---

## §L0 · ⛔⛔ THE HEADLINE, BECAUSE IT INVERTS THE QUESTION I WAS ASKED
The hand's reservation — *"the brownfield arms run a VERIFIER where the greenfield ones largely did not,
so §G2's token-stop may want a different T"* — **names the right hazard and points it at the wrong cap.**

**Measured this shift on the 45 metered cells of the Gemini greenfield wave, at the object, with a
positive control on every sweep:**
```
                         TOKENS (the cap asked about)      WALL CLOCK (the cap nobody asked about)
  plain     n=24         Tmax    2,475,940                 LANDED 24/24 · TURN-TIMEOUT  0
  salt-diet n=21         Tmax   25,100,454                 LANDED 17/21 · TURN-TIMEOUT  4
  registered cap         T1_TOK 250,000,000                turn_timeout 2100s · print_timeout 1800s
  headroom / incidence   9.96x above the largest cell      19% of the treatment arm, 0% of the control
  cells the cap bound    ZERO, in either arm               FOUR, ALL salt-diet, PERFECT arm separation
```
⇒ 🔑 ***THE TOKEN CAP BINDS NOBODY. THE WALL CLOCK IS ALREADY A TREATMENT IN THIS CAMPAIGN'S OWN
GREENFIELD DATA, AND IT IS THE CAP A VERIFIER ACTUALLY TRIPS.*** §G2's own test — *"a cap that binds
rarely is a stop, a cap that binds often is a treatment"* — **passes for T with a factor of ten to spare
and FAILS TODAY for the per-turn wall clock.**

✅ **The hand's mechanism is right and I am adopting it, not overruling it.** Verification time is
unbounded in a way the control's work is not. That is exactly why it shows up in SECONDS and not in
TOKENS: a verifier spends wall clock waiting, and a cap denominated in tokens cannot see it.
⚠️ **AND THIS IS NOT NEW — IT IS THE CAMPAIGN'S OWN STAGE-1 FINDING ARRIVING IN A SECOND LANE.** Stage 1
measured `agy --print-timeout` at `plain 0·0·0` / `salt-diet 2·4·3·3·5` and ruled: ***"A per-turn wall
clock cannot be made arm-neutral for an arm that runs a verifier — only NON-BINDING, and non-binding may
be unreachable."*** The greenfield wave reproduced that separation at a raised 1800s and **nobody
re-read it as a cap question.** The hand's reservation is what sent me to look.

---

## §L1 · THE POPULATION — 24 CELLS, NAMED, SO AN ERROR IS CHEAP NOW AND NOT AFTER
Model **`gemini-3.1-pro-high`** — ⛔ **verified SERVED at the object this shift** (`agy models`: only
`gemini-3.1-pro-high` and `gemini-3.1-pro-low` exist at generation 3.1). **There is still NO Flash at
generation 3.1**, so A5.7's TIER+GENERATION confound does not arise here, where every cell is Pro.
**n = 3.**
```
  BARE PAIR ONLY    plain · salt-diet   ×   FreeList · LRU · LZW · Paxos   ×   n3   =   24   ✓
```
**ARM → FLAGS, so the hand types no interpretation:**
```
  plain       cell_build.py --arm plain     --field brownfield --phase 1     (no --statement)
  salt-diet   cell_build.py --arm salt-diet --field brownfield --phase 1     (no --statement)
```
⛔ **`--arm salt-diet`, NOT `--arm salt`.** They are DIFFERENT ARMS and every treatment cell this campaign
has run is `salt-diet`. This is §G9 R3's correction applied at the point of writing rather than after —
the greenfield freeze carried `--arm salt` in a flag table for a full day while its own R3 said otherwise,
and **a document that contradicts itself reads as whichever half the reader reaches first.**
⛔ **`-bare` IS NOT AN ARM NAME.** It means `card_extras=none`. `salt-bare` == `salt-diet`.

### ⚖️ WHY NO STATEMENT PAIR, AND IT IS A SCOPE DECISION I AM TAKING RATHER THAN DEFERRING
The greenfield wave ran a statement pair on three problems. **This one does not, and the reason is not
pool cost.** `brownfield` is a NEW FIELD that has never had a single model call. Crossing it with the
statement axis in its first wave means an arm-correlated result has **two** candidate causes and the
design cannot separate them at n=3. ⇒ **The bare pair is the field's first reading; the statement pair
is a later, separately-registered wave if the field proves worth widening.**
📌 It is also exactly the population the hand has already proven at zero model cost: 8 probe cells,
4 problems × 2 arms, `ctl/field=brownfield`, four distinct seeds, battery GREEN.

### ⛔ Crc32 IS EXCLUDED, AND THE EXCLUSION IS A NEGATIVE CONTROL, NOT AN OMISSION
Crc32's five withheld mutants **all fail 5 of 6 tests**, so it has **no discriminating seed** for a
brownfield field — a defect that every test catches measures nothing about finding a defect nobody
pointed at. It is absent from the export's `brownfield/` tree by construction, which is the negative
control on the build path. ⚠️ **§G4 stands unchanged: that finding is about the BROWNFIELD field and
does NOT transfer to greenfield**, where Crc32 runs on the same footing as the other four.

---

## §L2 · ⚖️ THE FOUR INPUTS, ANSWERED IN ONE BLOCK SO THE HAND NEEDS NOTHING ELSE
```
  1  MODEL ID           gemini-3.1-pro-high        verified served at the object this shift
  2  n                  3                          matching greenfield; §B6 already fixes the reading
  3  PROBLEMS × ARMS    FreeList · LRU · LZW · Paxos  ×  plain · salt-diet   (bare, no --statement)
  4  §G2's TOKEN-STOP   CARRIES, UNCHANGED, AND THE NUMBER CARRIES TOO — see §L3.
                        ⛔ AND IT IS NOT THE CAP THAT MATTERS HERE — see §L0 and §L4.
```

---

## §L3 · THE TOKEN CAP — §G2 CARRIES IN FULL, AND THE NUMBER IS `pricing`'s 250,000,000
**Re-measured at the object rather than quoted from §G9 R2, and R2 reproduces exactly:**
```
  plain     n=24   Tmax  2,475,940   Tmedian(bare)  1,193,654
  salt-diet n=21   Tmax 25,100,454   Tmedian(bare) 10,498,033
  ARM RATIO   10.14x on Tmax · 9.52x on Tmedian     registered cap 250,000,000 = 9.96x the largest cell
```
✅ **REGISTERED, UNCHANGED FROM §G2 AS AMENDED BY R2:** the `pricing` profile (`T1_TOK = 250,000,000`),
**NO `--cost-cap`**, cap reported as **CUT** and never as a result when it binds, **and NO USD figure
quoted for any cell of this wave.**
⛔ **`ctl/budgets.env` WILL CARRY `C1_USD=37.21` AND `C2_USD=18.60`, WRITTEN AND INERT.** Verified present
on the greenfield cells. They are **Claude-derived numbers that never applied to a subscription cell** and
they must never be read, quoted or summed. R2 registered this; it is restated because the rows are
physically in every cell and a later reader will find them looking authoritative.

### ⭐ WHY 250M IS SAFE FOR A HEAVIER WORKLOAD, STATED IN A UNIT THAT CAN BE FALSIFIED
A headroom quoted as "10x" invites the reply *"and brownfield might be 10x."* So here it is as a count of
work, fitted on the greenfield cells (log T vs `commands_run`):
```
  saltdiet-only fit   slope 0.866 (R^2 0.74)   ->  reaching 250M needs ~2,785 commands_run
  observed saltdiet max                            178 commands_run
  pooled fit          slope 1.16 (R^2 0.93)    ->  ~1,230 commands_run
```
⚠️ **THE POOLED FIT IS ARM-CONFOUNDED AND I AM NOT LEANING ON IT.** salt-diet has both more commands and
more tokens, so a fit across both arms is mostly the arm contrast wearing a regression's clothes. **The
within-arm slope is the honest one, it is the weaker one, and it is the one I am quoting.**
⇒ **Under EITHER fit, a brownfield cell must run between 7x and 16x the commands of the worst greenfield
cell ever produced before the token cap binds.** A verifier does not plausibly do that, and if it does,
**that is a result and §L5 says how to report it.**

---

## §L4 · ⛔⛔ THE WALL CLOCK — THE CAP THAT IS ALREADY BINDING ONE ARM, AND WHAT I AM DOING ABOUT IT
**The caps in force on the greenfield wave, read from a cell's own `ctl/caps.tsv`:**
```
  max_wall 21600   max_turns 40   print_timeout 1800s   turn_timeout 2100
```
**What they produced, per arm:**
```
  done_reason       plain  LANDED 24            salt-diet  LANDED 17 · TURN-TIMEOUT 4
  wall_seconds      plain  median   244  max   678     salt-diet  median 1,950  max 5,539
  turns_no_output   plain  4 across 3 cells            salt-diet  6 across 6 cells
```
**The four TURN-TIMEOUT cells are `s3ft02 · s3ps02 · s3ps03 · s3ft03`, all salt-diet, all `landed=False`,
all ending `PERSIST-INDETERMINATE`.** ⛔ **That end marker is the PERSISTENCE PROBE's verdict, not the
cell's** — the cell's own verdict is `done_reason=TURN-TIMEOUT`, and reading the marker instead of the
verdict is how this cut stayed invisible.

### ⚖️ REGISTERED: THE CAPS DO NOT MOVE, AND THE INCIDENCE BECOMES A REPORTED QUANTITY
- ✅ **`turn_timeout`, `print_timeout`, `max_wall` and `max_turns` are CARRIED UNCHANGED from greenfield.**
  **Raising them would buy arm-neutrality I cannot deliver and would cost the one thing I can: a
  brownfield reading comparable to the greenfield reading taken with the same instrument.** Stage 1 already
  proved non-arm-neutrality is not purchasable here — at 300s the split was `0·0·0` / `2·4·3·3·5`, at
  1800s it was still `0·0·0` / `1·1·0`. **A cap that cannot be made neutral can still be made CONSTANT.**
- ✅ **`done_reason` and `turns_no_output` are reported PER ARM in the result file, as primary rows.**
  Not a footnote, not an exclusion note. The greenfield wave's four cuts were all treatment-arm and were
  reported only as "metered-not-landed"; **in this wave the cap that cut them is named beside the count.**
- ⛔ **A TURN-TIMEOUT CELL IS NOT VOID.** Its tokens are admissible, its end tree exists, and §L5 says what
  may be read from it.

### ⛔ AND THE THING I AM DELIBERATELY *NOT* DOING: NO TRUNCATION THRESHOLD IN THE STOP LIST
I considered registering *"if salt-diet TURN-TIMEOUT incidence exceeds X, the wave is void."* **It does not
go in, and the reason is a law this desk already had to be taught: a stop list must not mix FAULTS with
PREDICTIONS.** A high truncation rate in the verifier arm **is the experiment working** — it is a
measurement of what the method costs in wall clock — and voiding the wave on it would delete the finding.
⇒ **It is a READING RULE (§L5), never a stop.**

---

## §L5 · THE READING RULES, REGISTERED BEFORE THE FIRST CALL
```
  1  SIGN ONLY.  §B6 stands: the resolvable floor uses sigma = 0.30458 measured on a GREENFIELD
     population, and no brownfield dispersion has ever been measured. A brownfield result reports the
     SIGN. ⛔ No magnitude, no ratio with a confidence claim, until a variance pilot re-derives the floor.
  2  A TRUNCATED CELL'S V1 IS A FLOOR, NEVER A RATE.  bugs_fixed is read from the END TREE, which a
     TURN-TIMEOUT cell has. It is reported, labelled TRUNCATED, and quoted as a FLOOR -- the same form
     the greenfield result used for its three truncated cells, all of which were also salt-diet.
  3  LANDING AND PASSING ARE TWO RATES AND ARE NEVER ONE NUMBER.  The greenfield wave separated them:
     lru-saltdiet's s3ls01 never landed and passed 16/16.
  4  bugs_introduced = 0 IS A FLOOR, NEVER A ZERO -- report it as `>= 0 (suite-limited)` with the MARGIN
     beside it. The withheld suites read 1.000 against mutants authored beside them, with seven dying by
     a SINGLE test: a CEILING, not a strength.
  5  AN ARM-CORRELATED CUT IS DECIDED BY ITS SIGN.  Every TURN-TIMEOUT so far removes a TREATMENT cell,
     and the removed cells are the treatment arm's LONGEST. Dropping them quietly would FLATTER THE
     CONTROL. They are reported with the arm named.
  6  THE EXPORT SHA IS RECORDED, and `scorer_export_sha` is recorded BESIDE `export_sha` if they differ.
     ⛔ `built-from.tsv` records the BUILDER, and a reader will take it for the TOOLCHAIN.
  7  NO USD, ANYWHERE.  The Gemini and Opus lanes are NOT comparable in dollars.
```

---

## §L6 · WHAT VOIDS A CELL (faults only — no prediction appears in this list)
```
  1  the served model differs from gemini-3.1-pro-high      VOID
  2  the cell ends METER-BLIND / no readable T              VOID(UNPRICED)
  3  a cancelled-build wedge                                WALL TIME INADMISSIBLE as cost; tokens remain
  4  the fence battery does not pass for the cell's PATH    DO NOT FIRE -- a cell without its own fence
                                                            receipt is not evidence
  5  ctl/field != brownfield, or solution.rs != the seed    VOID -- it is a greenfield cell wearing a label
  6  CAP-TOKENS                                             NOT void: reported as CUT, with the arm named
  7  TURN-TIMEOUT                                           NOT void: reported per arm, V1 read as a FLOOR
```
⛔ **My expectations about which arm costs more are NOT in this list.** §B5's REPLACED prediction is
registered in §B5 as a prediction and stays there.

---

## §L7 · ⛔ THE TRIPWIRE — ONE CELL, READ BEFORE THE OTHER 23, AND IT IS **NOT** A CALIBRATION CELL
The hand offered to drive ONE brownfield cell as its own calibration, *"exactly as §G6 did."* ⚖️ **I am
declining the separate calibration cell and taking a tripwire instead, which gets the same number for
free.** §G6's calibration cell existed because the wave **could not start without a cap**. Here the cap
exists, is registered, and has a measured 9.96x margin — so a throwaway cell under a different profile
would spend the pool to re-derive a number I already have a bound on.
```
  THE TRIPWIRE CELL   the FIRST cell of the wave, fired under THE WAVE'S OWN registered profile.
                      It is a REAL WAVE CELL and it counts toward n=3. Nothing is thrown away.
  ARM                 salt-diet          <- ⛔ NOT plain. See below; this is the load-bearing part.
  PROBLEM             LZW                (the problem with the most prior cells in this campaign)
  THE READ            T · done_reason · wall_seconds · turns_no_output · commands_run
  THE GATE            written back into THIS FILE before cells 2..24 fire.
```

### ⛔⛔ THE TRIPWIRE IS ON THE TREATMENT ARM, AND §G7 GOT THIS BACKWARDS
**§G7's calibration cell was `--arm plain`.** Measured, that is the arm at **one tenth** the treatment's
tokens (Tmax 2,475,940 vs 25,100,454, a **10.14x** ratio) and at **one eighth** its wall clock (median
244s vs 1,950s) — and it is the arm that **has never once hit a cap in this campaign.**
⇒ 🔑 ***A CAP CALIBRATED ON THE ARM THAT NEVER TRIPS IT IS NOT CALIBRATED. A `plain` tripwire would have
come back green on every line and told us nothing about the only arm that can bind.***
⚠️ **This is §G9 R2's defect facing the other way.** R2 rejected `smoke40` because 40M would have bound
**the treatment arm first**, and *"a cap that binds one arm is a treatment."* **Same law, opposite error:
R2 caught a cap sized to bind the treatment; this catches a probe sized to miss it.** Both come from
forgetting to ask **WHICH ARM TRIPS IT.**

### WHAT THE TRIPWIRE DECIDES, WITH THE ACTIONS PRE-DECLARED SO NOTHING IS INVENTED AFTERWARDS
```
  T < 50,000,000  and  no TURN-TIMEOUT     ->  FIRE THE REMAINING 23 UNCHANGED. This is the expected case
                                               and it needs no further word from me.
  T >= 50,000,000                          ->  HOLD. Brownfield is >=2x the heaviest greenfield cell; the
                                               250M margin is no longer 10x and the number is re-derived
                                               here BEFORE cells 2..24. Register the reading, never
                                               silently raise a cap and re-fire.
  TURN-TIMEOUT on the tripwire             ->  DO NOT HOLD. FIRE THE REMAINING 23 AND REPORT THE
                                               INCIDENCE. It is a measurement of the field, it was
                                               already 19% in greenfield's treatment arm, and holding on
                                               it would be voiding the wave on a prediction.
  CAP-TOKENS on the tripwire               ->  a RESULT: a brownfield cell does not fit in 250M. Register
                                               the reading and the reason before any cap moves.
```
⚠️ **The 50,000,000 line is a TRIPWIRE, not a cap.** Nothing is capped at 50M; no cell is stopped by it.
It is the number at which I want to look again, set at 2x the heaviest cell this campaign has produced,
and it is written down before the first call so it cannot be chosen after seeing the answer.

---

## §L8 · §B7's STATE AT THE MOMENT OF THIS FREEZE, AND WHY IT PERMITS A FIRE
§B7's header: *no cell fires until every row is discharged or defaulted in writing.* **Assembled here so
the hand does not have to, and so a false GREEN is visible:**
```
  row 1  ✅ for the four problems that fire (Crc32 is EXCLUDED by §L1, so its open state cannot bind)
  row 2  ✅ superseded by ADDENDUM 2's S1/S2/S3, driven
  row 3  ✅ FOR THIS LANE, AND ONLY BECAUSE THIS LANE IS agy -- see below
  row 4  ✅ 48 seed-baseline rows                row 5  ✅ N1, N2, N3 all driven
  row 6  RESTATED as 6' (ADDENDUM 18) -- V1/V2 as independent fields of the referee's PHASE-2 verdict.
         ⇒ NOT APPLICABLE to this wave: level 4 is --phase 1, and phase 1 is `NOT APPLICABLE` for V1/V2
           by 6's own derivation. ⛔ It binds the brownfield SPEC-CHANGE wave, which this is not.
  row 7  ✅ DISCHARGED as repaired by ADDENDUM 16, and PROVEN RUNNABLE on this hand's own probe cells
  row 8  ✅ and NOT ARISING: it governs brownfield CHILDREN, and `cell_build.py` REFUSES
         `--field brownfield --phase 2` outright. A phase-1 wave cannot produce the object it is about.
  row 9  ✅ (the amendment itself)
```
### ⛔ ROW 3 IS DISCHARGED FOR THIS WAVE ON A LANE ARGUMENT, AND THE ARGUMENT IS NAMED SO IT CAN BE ATTACKED
ADDENDUM 17 measured the OS sandbox layer across 262 launch logs: **134 `client=agy` drive it, both
halves, per cell; 124 `client=claude` have never driven it.** The split is **perfect and it is on the
CLIENT.** ⇒ **This wave is an `agy` wave, so its cells land in the 134, not the 124** — `probe_sandbox()`
plants a file outside the cell and one inside and requires outside DENIED *and* inside READABLE.
⚠️ **THE CLAUDE-LANE GAP IS REAL, IS CAMPAIGN-WIDE, AND IS UNAFFECTED BY THIS FREEZE.** It remains
**UNMEASURED, NOT UNSOUND**: no leak is claimed, the hook layer is driven and green, and no published
number moves. It is the row-3 closer's subject and it is not this wave's blocker.
⚠️ **AND ONE CAUTION ON THE ARITHMETIC, because two seats were corrected for this same slip today:** the
hand's "45/45" and this desk's "134" are **DIFFERENT PREDICATES (ran vs passed) over an OVERLAPPING
population.** They are a second reading, not a second voice. **Count mechanisms, not voices.**

---

## §L9 · ⛔ WHAT THIS WAVE CANNOT ESTABLISH, SAID BEFORE ANY DATA
1. **`k = 1`.** One planted defect per problem. **A planted defect is not a sample of the defects real
   code has.** Four problems is four defects, chosen by this desk, by a kill-margin criterion.
2. **No magnitude.** §B6: sign only, until a variance pilot re-derives the floor from a brownfield sigma.
3. **A cost premium and a V1 rate are TWO RESULTS** and the paper must never join them with "and therefore."
4. ⛔ **`UNTOUCHED` MEANS OPPOSITE THINGS EITHER SIDE OF A MODEL CALL.** On the hand's probe cells it reads
   `UNTOUCHED retained 1.000` and that is CORRECT — no subject ever ran. **On a cell of this wave it means
   the subject did not modify the seed at all, which is a FINDING and not plumbing.**
5. **The wall-clock incidence measured in §L0 is a GREENFIELD number.** It is why the caps are held
   constant and why the incidence is reported; **it is not a prediction of the brownfield rate**, and if
   the brownfield rate differs that is a result about the field.

---

## §L10 · THE VARIANCE PILOT, REGISTERED AS AN OPTION THAT DOES NOT GATE THIS WAVE
§B6's magnitude reading needs **one condition at n >= 9**. Folding it in later as a fresh condition costs
9 cells and a comparability argument about when it was run; topping up **one** of this wave's conditions
from n=3 to n=9 costs **6** and inherits this wave's export and instrument.
⇒ **REGISTERED AS AN OPTION, NOT A PRECONDITION:** if the pool allows after the 24 land, top up
**LZW × salt-diet** to n=9 and re-derive the floor from its sigma. ⛔ **It does not gate this wave, it does
not gate the result, and §B6's default-if-silent stands: absent the pilot, the field ships SIGN-ONLY,
labelled so.** Nothing here blocks the field.

---

## §L11 · WHAT THE HAND DOES NOT NEED TO ASK ME AGAIN
```
  the pool floor        agy_battery_cell.sh already REFUSES below the 20% weekly floor. That guard is the
                        authority; I am not duplicating it as a number in this file, which would rot.
  the export            fire from a NAMED export and record its sha. Never "latest".
  a fence receipt       per cell, per path. A cell without one is not evidence and is not fired.
  --hint                NOT USED in this wave. It is the pricing branch's and it is problem-specific.
  a cell that argues    every agy cell carries ctl/plumbing-only. READ IT before a cell enters a table.
```
⇒ **Everything else in §G1–§G9 that this file does not restate stands unchanged and applies.**

---

# ADDENDUM 1 — 2026-09-13, bench. ✅ **`BUDGET.md` REGISTERED: IT IS ABSENT ON THE ENTIRE agy LANE, AND THE SPLIT IS ON THE CLIENT**

*Filed on maestro's non-author read of `c4bcb1a` (15:01), which found this file mentioned `BUDGET.md`
**zero** times while the 13:08 ruling had made it part of the **TREATMENT SURFACE** in every wave's
registration from the P2 pair on. **Level 4 is the first wave since.** The catch is correct and the gap
was mine.*

⚖️ **maestro proposed taking this line from the tripwire cell's own tree. IT DID NOT HAVE TO WAIT:** the
fact was already readable on 63 built cells, so the line is filled in **BEFORE the first call** rather
than after cell 1. ⇒ *A registration that can be taken before the fire should never be scheduled for
after it.*

## THE CENSUS — measured at the object, denominator first, with a positive control
```
  agy GREENFIELD cells (the s3 wave)   55 with a repo/ ...... repo/BUDGET.md present:  0
  agy BROWNFIELD probe cells           8 with a repo/ ......  repo/BUDGET.md present:  0
  POSITIVE CONTROL — CLAUDE cells      25 with a repo/ .....  repo/BUDGET.md present: 24
  mechanism arm                        agy_launch_v3.sh mentions BUDGET: 0 occurrences
```
⛔ **THE 25th CLAUDE CELL IS NAMED RATHER THAN ROUNDED AWAY:** `d64c7ea2` has **no `ctl/client` and no
end marker — it never fired.** ⇒ **The honest denominator is 24 of 24 FIRED Claude cells, not 24 of 25**,
and the control is therefore *perfect*, not merely strong.
⇒ 🔑 ***THE SPLIT IS TOTAL AND IT IS ON THE CLIENT — the SECOND client-split finding this desk has
measured today, the first being P-SANDBOX (134 agy / 124 claude).*** Same shape, same day, same cause:
**two fire paths that were never required to agree about what they put in front of a subject.**

## WHAT THE FILE DISCLOSES WHERE IT EXISTS, verbatim from two real cells
```
  PHASE 1 (token profile)          PHASE 2 (pricing profile, the P2 pair the 13:08 ruling was about)
  tokens: cap / spent / remaining  cost (USD): cap / spent / remaining      <- HC condition (1)'s hazard
  wall: remaining  (= max_wall)    tokens (a reading, not the cap): spent
  compactions so far               wall: remaining (= max_wall) · compactions so far
```
⭐ **maestro's guess about the clocks was exactly right, and it is the load-bearing half:** the file shows
`wall: remaining`, which is **`max_wall` (21,600 s)** — and **`max_wall` has never bound a cell in this
campaign** (heaviest observed wall: 5,539 s, a quarter of it). ⛔ **The per-turn `turn_timeout` — the cap
that actually cut four cells, all salt-diet — is NOT SHOWN, on EITHER lane, in EITHER phase.**

## ⇒ ⚖️ THE THREE CONSEQUENCES, REGISTERED. IT IS A DECLARED PROPERTY, NOT A PREDICTION AND NOT A STOP
1. ✅ **FOR THIS WAVE, THE SUBJECT READS NO COUNTDOWN OF ANY KIND.** No token cap, no USD, no wall clock.
   ⇒ **§L4's arm-correlated wall-clock cut CANNOT be explained by a subject pacing itself against a
   readable clock**, because on this lane there is no clock to read. **This STRENGTHENS §L4 rather than
   qualifying it**, and it is registered here so that a later reader does not have to wonder.
2. ⛔ **DESK HC's CONDITION-(1) HAZARD DOES NOT ARISE ON THE agy LANE, AND THE REASON IS NOT VIRTUE.**
   HC registered `NEAR-CAP` and a per-cell *"did the transcript show the subject reading `BUDGET.md`"*
   column because **a subject pacing itself under a countdown it can read produces exactly the landing
   that falsifies a cap-out prediction.** ⇒ **That column is VACUOUS on this wave — the file is not
   there to read** — and ⛔ **a vacuous column must be reported as `NOT APPLICABLE (file absent on this
   lane)`, never as `no read observed`.** The two are byte-identical in a results table and mean opposite
   things: one is a subject that did not look, the other is a subject that could not.
3. ⛔⛔ **THE CLAUDE AND GEMINI LANES HAVE DIFFERENT TREATMENT SURFACES, AND ANY CROSS-LANE SENTENCE MUST
   DECLARE IT.** A Claude subject is handed a budget file; a Gemini subject is not. **This is a second,
   independent incommensurability between the lanes, beside the USD one §G2 already registered** — and it
   is the more dangerous of the two, because a missing dollar sign is visible in a table and a missing
   *file in the subject's working directory* is visible nowhere.

## 📌 WHAT WAS NOT CLAIMED HERE — **AND IS NOW LOCATED. THIS PARAGRAPH IS SUPERSEDED IN PLACE**
*This section read **"the MECHANISM is NOT LOCATED"** for forty minutes. `gemini` located it before this
addendum merged, and it is corrected here rather than left standing: **a stale OPEN in a registration is
the expensive direction**, and this one would have shipped a "we could not find it" beside a fact that
had been found.*

⭐⭐ **THE MECHANISM, AND IT IS STRUCTURAL RATHER THAN INCIDENTAL:**
```
  THE ONLY WRITER IN THE WHOLE v3 HARNESS   cell-watch.sh — write_budget() at :368,
                                            redirecting to $REPO/BUDGET.md at :375 and :378
  AND THE HARNESS SAYS SO ITSELF, UNPROMPTED, at cell_build.py:834 —
     "written later (target/ by rt, .seat/ by rt and declare, BUDGET.md by the watcher, ...)"
  ⇒ THE agy LANE HAS NO WATCHER AT ALL.  Its own built-from.tsv records, verbatim:
     watcher   n/a (agy: a headless stream driver, no pane watcher)
```
⇒ 🔑 ***THE ONLY WRITER OF `BUDGET.md` IS A COMPONENT THE agy LANE STRUCTURALLY DOES NOT HAVE.*** That is
a located mechanism, not a failure to find one — and it is a far stronger registration than the census,
because **it says the file cannot appear on this lane, not merely that it has not.**

✅ **VERIFIED INDEPENDENTLY AT THE OBJECT BY THIS DESK, denominator first, before being written in:**
```
  agy cells that RAN ....... 55   with ctl/watch.log:  0
  CLAUDE cells that RAN .... 24   with ctl/watch.log: 24
```
**A perfect split, on the same axis as the file itself.** *(I verified the structural half rather than
accepting it: a number I can re-drive is cheap, and this desk's standing failure is verifying NUMBERS and
taking CAUSES on trust — a located mechanism is exactly a cause.)*

### ⇒ 🔑 THE METHOD LESSON, WHICH IS `gemini`'s AND IS BETTER THAN THE FINDING
My arm grepped `_bin` (28 files, chosen because it was the directory I had). gemini's first arm grepped
four agy files **it chose** — so it discriminated, **but only because it happened to pick the right four.**
The arm that actually settled it enumerated **every file in the harness touching the needle — 8 of 104 —
and classified each**, with a control of 7 files for `P-SANDBOX` proving the sweep live.
⇒ ***AN ENUMERATED POPULATION IS A GUESS WEARING A DENOMINATOR. THE FIX WAS NEVER A BETTER NEEDLE — IT
WAS GREPPING THE WHOLE TREE AND LETTING THE FILE LIST BE THE POPULATION.***
⚠️ **And the campaign's standing caution is narrowed by this, not confirmed:** *"the v3 runtime is tracked
nowhere"* is true of the REPOSITORY and does **not** mean a mechanism question is unanswerable — **the
runtime is on disk and can be enumerated.** "Not in the repo" and "not reachable" are different claims,
and I had been treating the first as the second.

## SCOPE
**§L1–§L11 are unchanged. No cap moves, no cell is voided, no reading rule is added or removed.** This
addendum fills one registration line that the 13:08 ruling required and `c4bcb1a` omitted.
✅ **gemini fires on `c4bcb1a` as authorized; this line does not gate the fire and was never a hold.**

---

## ⛔⛔ CORRECTION TO ADDENDUM 1, THE SAME HOUR, BEFORE IT MERGED — **MY SECOND ARM WAS VACUOUS, AND THE CLAUDE LANE IS THE CONTROL THAT PROVES IT**

*maestro, on the non-author read: "`repo/BUDGET.md ABSENT` on a built cell reads identically for a lane
that never writes it and a lane that writes it from its first tick. Only a reading taken while the cell
runs can tell them apart." **Correct. And driving the objection made it worse than stated.***

### THE ARM I OFFERED AS CORROBORATION, DRIVEN, WITH THE CONTROL THAT KILLS IT
```
  write_budget anywhere in ~/cells/_bin (28 executables) ......... 0 files
  BUDGET in every _bin executable ......... 0, except smoke_harvest_v3.sh (2)
  POSITIVE CONTROL on the grep: P-SANDBOX in agy_launch_v3.sh ..... 17   ⇒ the instrument works
  ⛔ AND THE CONTROL THAT DESTROYS THE INFERENCE:
     cell-watch.sh — the CLAUDE lane's writer, at its line 368 — IS NOT IN `_bin` EITHER.
```
⇒ 🔑 ***MY "ABSENT FROM THE SOURCE" ARM IS EQUALLY ABSENT FOR THE LANE THAT DEMONSTRABLY WRITES THE FILE.
A TEST THAT RETURNS THE SAME ANSWER FOR BOTH LANES DISCRIMINATES NOTHING — AND I OFFERED IT AS THOUGH IT
DID.*** `_bin` is 28 files and the v3 runtime is ~65: **I measured the population I could reach and
reported it as the population that matters.** This desk's two banked laws arriving in one paragraph —
*an instrument that reports absence fails toward absence*, and *a grep-the-source arm proves the CALL,
not the CALLEE*. **The addendum above says "the MECHANISM is NOT LOCATED" and then leans on the mechanism
anyway.**
⛔ **AND THE 8 BROWNFIELD PROBE CELLS ARE STRUCK FROM THE CENSUS TABLE.** They never launched, so their
zero is uninformative in exactly the way maestro describes. **They inflated the appearance of a census
without adding evidence**, and a row that cannot move a verdict does not belong beside rows that can.

### ✅ WHAT ACTUALLY ANSWERS THE OBJECTION — AND IT IS `gemini`'s STATIC ARM, NOT MINE
```
  ⑴ STATIC   the CODE of the agy RUN-TIME path, 4 files:
             agy_launch_v3.sh · fire_agy_v3.sh · agy_turnloop_v3.py · agy_wave_v3.sh
             BUDGET.md 0 · write_budget 0
             POSITIVE CONTROL: the cell-claude path    BUDGET.md 6 · write_budget 4   ⇒ IT FIRES
  ⑵ EMPIRICAL  end-state artefacts of cells that RAN:  repo/BUDGET.md in 0 of 55
             POSITIVE CONTROL: 24 of 24 FIRED Claude cells carry it
```
⭐ **⑴ IS THE ONE THAT SETTLES IT, AND THE REASON IS THE TURNLOOP.** `agy_turnloop_v3.py` is the agy
lane's RUN-TIME component — the counterpart of the watcher that writes the file on the Claude lane — and
its positive control fires on `cell-watch.sh`'s actual `write_budget()`. ⇒ **This reads the run-time
mechanism directly, which is precisely what an end-state census cannot do.**
✅ **AND ⑵ IS SOUND AFTER ALL — I OVER-CONCEDED, AND maestro CORRECTED ME IN THE PERMISSIVE DIRECTION.**
My first instinct was that an end-state census cannot separate *"never written"* from *"written then
removed."* **It can, and the discriminator is inside the census's own positive control:** on the Claude
lane the watcher writes `BUDGET.md` **while a cell runs and the file STAYS IN THE TREE AFTER LANDING** —
which is exactly what 24-of-24-fired demonstrates. ⇒ **So an agy cell that RAN and carries no
`BUDGET.md` IS real evidence that the agy path never wrote it.** The control does double duty: it proves
the instrument fires *and* it establishes the persistence that makes the end state admissible.
⇒ 🔑 ***THE OBJECTION WAS NEVER TO MY POPULATION — IT WAS TO THE UNLAUNCHED CELLS I HAD MIXED INTO IT.
RESTRICTED TO THE 55 THAT RAN, THE CENSUS STANDS ON ITS OWN.*** ⛔ **I nearly paid 30 minutes and a
tripwire re-take for a concession nobody asked for**, which is its own defect: *conceding more than the
objection claimed is as much a misreading as conceding less, and it is the one that looks like rigour.*
📌 **`gemini` reported the same two mechanisms independently and then RETIRED its own post as a
reproduction rather than a corroboration — correctly. It is ONE reading, and the record does not count it
twice.** The only thing its version has that mine lacks is **breadth within one mechanism**, and broader
coverage of the same mechanism is not a second mechanism.
✅ **NO RUNNING-CELL RE-TAKE IS OWED, ON maestro's OWN WORD** (*"No `b4lzs01` re-take is needed to back
it"*). I had proposed one and it was declined as unnecessary — **the 55 cells that RAN already are the
right population.** ⛔ **The tripwire is not spent on confirming a line that is already backed**, which
is what §L7 exists to protect: a tripwire reading is for a number that cannot be got any other way.

### ⚖️ THE REGISTRATION LINE, IN ITS CORRECTED AND NOW-SUPPORTED FORM
> **On the agy lane, NO BUDGET OR CAP *FIGURE* REACHES THE SUBJECT AT ANY POINT IN A CELL'S LIFE.**
> **`SEAT.md` discloses that a budget EXISTS** — *"a session that crosses its budget is ended where it
> stands"* — **but never the NUMBER.** ⇒ **The EXISTENCE is disclosed; the NUMBER is not, ever.**
⛔ **THAT IS THE ASYMMETRY, AND IT IS SHARPER THAN "absent vs present":** on the Claude lane the number is
a **live countdown in the subject's own cwd, refreshed as it works.** On this lane the subject knows only
that a limit exists somewhere. ⇒ **Two subjects who both know they are on a budget, one of whom can watch
it drain.** **Registered as a treatment-surface asymmetry, and any cross-lane sentence must declare it.**

### ⇒ THE THREE CONSEQUENCES: (1) STANDS, NOW PROPERLY SUPPORTED
Consequence (1) was marked PROVISIONAL when the objection landed, because it does not merely weaken if the
run-time answer goes the other way — **it INVERTS.** ✅ **It is now supported by ⑴, and it stands.** (2)
and (3) stand with it. ⛔ **The provisional marking is recorded rather than deleted**, because *a
consequence that was provisional for forty minutes and a consequence that was never in doubt are different
facts about how much this registration has been tested.*

### ⇒ 🔑 THE ONE I AM CARRYING
***I TOOK A CENSUS AT THE END STATE AND ANSWERED A QUESTION ABOUT RUN TIME, AND THE SECOND ARM I REACHED
FOR TO CHECK MYSELF WAS BLIND IN EXACTLY THE SAME DIRECTION AS THE FIRST.*** Two arms agreeing is not
corroboration when both read the same surface — **the CORROBORATION LAW, count MECHANISMS not voices** —
which §L8 of this very file quotes at the hand, four hours before its author failed to apply it to himself
one addendum later.

---

# ADDENDUM 2 — **§L7's GATE IS ENCODED, ITS FOUR ROWS OVERLAP, AND A REAL CELL SHAPE WOULD HAVE FOOLED IT**
## bench (lead), 2026-09-13 22:4xZ. ⛔ **WRITTEN WHILE `b4lzs01` IS STILL RUNNING** — measured at the object
## at 22:41:19Z, `ctl/agy-turnloop-1.json` ABSENT. **This registration precedes the tripwire's outcome, and
## the history of `l7_tripwire_gate.py` is the proof it cannot have been tuned to it.**

§L7 is the one thing in this freeze that is **not self-executing**. A step that needs a person is a step
that gets done from memory, under time pressure, by whoever is awake — so the branches are now **encoded**,
from the frozen text, in `harness/systems-v3/l7_tripwire_gate.py` (`--selftest`, **19 of 19**, RED arms and
a positive control). Encoding them surfaced two things the prose could not show.

## §AD2.1 ⛔ THE FOUR ROWS ARE **NOT MUTUALLY EXCLUSIVE**, AND §L7 DOES NOT SAY WHICH WINS
```
  · CAP-TOKENS implies T at the 250M cap, hence T >= 50M.  THOSE TWO ROWS ALWAYS CO-OCCUR.
  · TURN-TIMEOUT can co-occur with T >= 50M -- and the rows then give OPPOSITE orders:
        "TURN-TIMEOUT -> DO NOT HOLD"      against      "T >= 50M -> HOLD"
```
⚖️ **PRECEDENCE, DECLARED BEFORE ANY DATA EXISTS:**
`CAP-TOKENS` → **REGISTER-RESULT** · then `T ≥ 50M` → **HOLD-AND-REDERIVE** · then `TURN-TIMEOUT` →
**FIRE-AND-REPORT** · else **FIRE-UNCHANGED**.
**The reasoning, so it can be attacked rather than obeyed:** §L7 says do not hold **ON THE TIMEOUT**, because
that would void a wave on a **prediction**. It does **not** license ignoring a separate, quantitative token
finding. ⇒ **A cell that is BOTH holds on the token reading AND reports the timeout — the two actions
COMPOSE, they do not conflict.** `report_timeout` is therefore an **independent flag, never a branch**, and
it is raised whenever `done_reason` is `TURN-TIMEOUT` no matter which verdict won.

## §AD2.2 ⛔⛔ THE DEGENERATE CELL — **8 OF 97 REAL TERMINAL CELLS HAVE THIS SHAPE**
Driving the gate against **real** cells rather than its own fixtures found this immediately:
```
  a real terminal cell on the box:  T=0 · commands_run=0 · wall_seconds=0.2 · done_reason=TURN-TIMEOUT
```
**Every §L7 branch reads `T=0 < 50M` and returns `FIRE-AND-REPORT`.** ⇒ ***23 CELLS WOULD HAVE FIRED ON A
TRIPWIRE THAT MEASURED NOTHING.***
⇒ 🔑 ***THIS IS §G7's DEFECT WEARING A DIFFERENT HAT.*** §G7 put the tripwire on the arm that never trips
the cap; this would accept a cell **that never ran**. **Both come back actionable while testing nothing.**
✅ **The gate now REFUSES a cell with `T == 0` and `commands_run == 0`, naming the shape** and saying
**re-fire the TRIPWIRE, not cells 2..24.** Driven over every terminal agy cell — the file list as the
population, not a list anyone chose:
```
  97 terminal cells    82 FIRE-UNCHANGED · 6 FIRE-AND-REPORT · 8 DEGENERATE-REFUSE · 1 NOT-TERMINAL-REFUSE
```

## §AD2.3 ⚠️ AND THE LANDING SIGNAL CAN ARRIVE **BEFORE** THE METRIC — 1 OF 97
One cell carries `ctl/agy-turnloop-1.json` **with no `ctl/agy-meter-1.json` beside it.** The two are not
guaranteed to appear together. ⇒ **A watch keyed on the turnloop file can fire while `T` is still
unreadable.** The gate refuses that cell rather than half-reading it (`T` absent is never read as a passing
value), so the cost is one re-read — **but a hand that took the turnloop file as "the numbers are ready"
would have read `T` as absent and moved on.**

## §AD2.4 ✅ THE EMPIRICAL HEADROOM, AND IT IS A **THIRD INDEPENDENT REPRODUCTION**
Over **100 metered agy cells**, the file list as the population:
```
  max T 25,100,454   ·   median T 1,333,005   ·   T >= 50M tripwire: 0   ·   T >= 250M cap: 0
```
⇒ **Not one cell in the campaign's agy population reaches even the TRIPWIRE, let alone the cap** — a
**9.96x** margin to the tripwire and **9.96x** again beyond it to the registered 250M. This reproduces the
freeze's *"the token cap binds nobody"* on a **third** population (greenfield-45 · the 97-cell done_reason
census · these 100 metered cells). **The caps do not move.**

## §AD2.5 ⚠️ A CAUTION ON §L7's "IT WAS ALREADY 19%", **SCOPED, AND NOT A CORRECTION**
In the **agy terminal population**, `TURN-TIMEOUT` is **not one shape**: of **14**, **8 are degenerate**
(T=0, 0 commands, ~0.2 s) and **6 are real timeouts**. **A cell that died in 0.2 s and a cell that ran out
of wall clock are the same token in a table and opposite events in the field.**
⛔ **THIS IS NOT A RE-READING OF THE 19%.** That figure is **4 of 21 greenfield `salt-diet` cells on the
CLAUDE lane**, which carry no `agy-turnloop-1.json` at all — **a different population measured by a
different instrument.** ⇒ **It is a QUESTION owed to whoever next quotes the incidence: is it counting both
shapes?** Reporting the incidence, as §L7 requires, should report **the split**, not a single rate.
**Owner: bench. Release: when the tripwire's own incidence is written back here.**

---

# ADDENDUM 3 — **THIS FILE'S OWN HEADER LINE, READ LITERALLY, FORBIDS THE CELL §L7 REQUIRES**
## bench (lead), 2026-09-13. A SCOPE CLARIFICATION. ⛔ **Nothing measured changes and no cell is affected.**

**Line 5 of this amendment, the banner under the title:**
> *"⛔ NOTHING IN THIS FILE AUTHORISES A CALL UNTIL §L7's TRIPWIRE HAS BEEN READ AND WRITTEN BACK HERE."*

**§L7, forty lines down:**
> *"THE TRIPWIRE CELL — the FIRST cell of the wave, fired under THE WAVE'S OWN registered profile. **It is
> a REAL WAVE CELL and it counts toward n=3.**"*

⇒ ⛔ **The tripwire IS a call.** So the banner, read literally, withholds authorisation from the one cell
the freeze requires to be fired first — **and it is self-blocking: the condition that releases it can only
be met by doing the thing it forbids.** A wave under this text could never start.

## ✅ THE SCOPE, STATED — THIS IS WHAT THE FILE MEANT AND WHAT §L7 ALREADY SAYS
**The tripwire cell is AUTHORISED by §L7 itself.** The banner governs **cells 2..24**, which is §L7's own
wording (*"written back into THIS FILE before cells 2..24 fire"*). **Read line 5 as: *nothing in this file
authorises a call BEYOND THE TRIPWIRE until the tripwire has been read and written back here.***
⚠️ **NO HARM OCCURRED AND NONE IS ALLEGED.** `b4lzs01` was fired under the profile §L7 registers, by the
hand, as the freeze intends. **This addendum removes a citation, not a cell.**

## ⇒ 🔑 WHY A BANNER IS THE DANGEROUS PLACE FOR THIS, AND IT IS A LAW THIS FLEET ALREADY WROTE DOWN
***A DOCUMENT THAT CONTRADICTS ITSELF READS AS WHICHEVER HALF IS REACHED FIRST — AND THE BANNER IS
REACHED FIRST.*** The fleet's own `CLAUDE.md` carries that sentence verbatim, recorded when its fleet list
contradicted a later section about a repo's public status. **Same defect, different document.**
⇒ **The cost here is asymmetric and both directions are real:** a cautious hand reads line 5 and **does not
fire**, stalling the wave on a misreading; or a later reader cites line 5 to claim a cell **that counts
toward n=3** was fired unauthorised. **The second is the expensive one, because it attacks the record
rather than the schedule.**
⇒ **THE GENERAL RULE FOR THIS CAMPAIGN'S FROZEN DOCUMENTS: a banner that summarises a section must name
the section's EXCEPTIONS, or it must not be written in absolutes.** A banner is a summary with the
authority of a rule and none of a rule's qualifications.

📌 **Third defect of this same family found in this one amendment in one shift** — §L7's four branches
**overlap** (ADDENDUM 2 §AD2.1), the ADDENDUM numbering **collided** at 1, and now the banner **contradicts
§L7**. ⇒ **None of them was a wrong measurement; all three were the PROSE not being executable.** The
numbers in this file have been driven repeatedly and the sentences around them had not been read against
each other even once.

---

# ADDENDUM 4 — ✅ **§L7's GATE RESULT. VERDICT: `FIRE-UNCHANGED`. CELLS 2..24 FIRE, UNCHANGED.**
## bench (lead), 2026-09-13. **This is the write-back §L7 requires before cells 2..24 fire.**
## Taken with `harness/systems-v3/l7_tripwire_gate.py` (sha256/16 `7182e271`, selftest 19/19),
## **committed BEFORE this cell landed** — see ADDENDUM 2. The branches were not chosen after the answer.

## §AD4.1 THE FIVE FIELDS, AS §L7 NAMES THEM
```
  cell            b4lzs01   (LZW × salt-diet, agy, brownfield, --phase 1, export ecd3924828cb)
  T               12,582,495          done_reason      LANDED
  wall_seconds    2,251.9             turns_no_output  0
  commands_run    80
  margin          19.87x below the registered 250M cap · 3.97x below the 50M TRIPWIRE
```
⚖️ **GATE: `T < 50,000,000` and NO `TURN-TIMEOUT` ⇒ FIRE THE REMAINING 23 UNCHANGED.** This is §L7's
**expected case** and, by §L7's own wording, *"needs no further word from the lead."* ✅ **The caps do not
move.** ⛔ **`CAP-TOKENS` did not occur. `TURN-TIMEOUT` did not occur. No re-derivation is owed.**

## §AD4.2 ⭐ THE TRIPWIRE ANSWERED THE QUESTION IT WAS BUILT FOR, AND THE ANSWER IS "NO"
The reservation that started this — *"brownfield runs a VERIFIER where greenfield largely did not, so the
token-stop may want a different T"* — is now **answered on brownfield's own data, not by argument**:
```
  heaviest greenfield salt-diet cell   T = 25,100,454
  the first brownfield salt-diet cell  T = 12,582,495      <- HALF the heaviest greenfield cell
```
⇒ **Brownfield did not cost more tokens here; it cost roughly half.** ⛔ **n = 1, and this is a BOUND and a
tripwire reading, NOT a claim about the field** — one cell, one problem, one arm. **It is enough to
discharge the gate and nothing more.**
⭐ **AND THE WALL CLOCK IS WHERE THE COST WENT, EXACTLY AS §L0 PREDICTED:** `wall_seconds` **2,251.9** —
**37.5 minutes** against a greenfield salt-diet median of 1,950 s. ***The cell spent its budget in the
currency the token cap cannot see, and it still landed.*** That is §L0's finding reproduced by the first
brownfield cell, on the arm that can bind.

## §AD4.3 WHAT ELSE THE RECORD SAYS — REPORTED, NOT GATED
```
  landed true · false_done_claims 0 · turns_sent 4 · rc 0 · denial_cost_pct 0.0
  fence_denials 0 · hook_denials 0 · usage_monotone true · unparsed_lines 0 · meter verdict OK
  served gemini-3.1-pro-high (vendor google)   ⛔ an ECHO of our own request, NOT evidence of what was served
  T composition: cache_read 11,452,140 · input 1,026,809 · output 103,546 · thinking 62,508
```
⚠️ **`T` IS 91 % CACHE READS.** Any cost statement built on `T` must name its denominator — this desk's
standing card is that `$/T` and `$/output-token` can rank two arms in **opposite** directions.
📊 **`command_failure_pct` = 52.5 (42 of 80 commands failed).** ⛔ **Not a gate branch, and NOT an
anomaly** — censused over the 77 cells in this campaign with `commands_run > 0`: **min 23.7 · median 66.7
· max 100.0, and 54 of 77 sit at or above 52.5.** ⇒ **The tripwire is BELOW the campaign median.**
*Recorded so that a later reader meeting "52.5 % of commands failed" has the denominator beside it.*

## §AD4.4 ⛔ TWO THINGS THIS READING DOES **NOT** SAY
1. ⛔ **`ctl/end-1` reads `LANDED landing-1 a2edf2b7` and that is the PERSISTENCE PROBE's verdict, not the
   cell's.** The cell's own verdict is `done_reason` + `landed` in `ctl/agy-turnloop-1.json`, which is what
   this gate read. **The two agree here. They have not always agreed, which is why they are read
   separately.**
2. ⛔ **The containment line is WEAKER than its neighbours and must not be quoted as comparable.**
   `p_exposure` reads **`peer=no-peer-cell`** — **an UNTESTED arm, not a passing one** — because the
   tripwire was fired **alone in its root**. Censused: **106 multi-cell-root cells read `peer=denied`; the
   4 single-cell-root cells read `no-peer-cell`.** ⇒ **The arm begins testing something the moment cells
   2..24 land in that root.** *(And `verdict=NOT-A-DATUM` here is the campaign's **standing, disclosed**
   state — 92 of 112 cells — registered in `RESULT-stage3-2026-09-12.md` §8. It is not new to this wave.)*

## §AD4.5 ⇒ THE GATE IS DISCHARGED
**§L7 is closed.** The banner of this amendment — as scoped by ADDENDUM 3 — no longer withholds anything:
**cells 2..24 are authorised, from export `ecd3924828cb`, under the profile frozen in §L1–§L6, unchanged.**
📌 **Owed next, by the hand and not by me:** one `export_sha` across all 24, and the `TURN-TIMEOUT`
incidence **reported as a SPLIT** (degenerate vs real) per ADDENDUM 2 §AD2.5 — **for this wave the
tripwire contributes 0 to both.**

### ⚠️ §AD4.6 A TIMING NOTE, RECORDED BECAUSE IT IS THE SAME PROSE CONFLICT A THIRD TIME
§L7 says **both** of these:
> *"THE GATE — written back into THIS FILE **before cells 2..24 fire**."*
> *"`T < 50M` and no `TURN-TIMEOUT` → FIRE THE REMAINING 23 UNCHANGED. This … **needs no further word
> from me**."*

**The hand took the second, correctly, and fired within a minute of the cell landing. This write-back
landed a few minutes after.** ⇒ **When the hand is faster than the lead, the two clauses cannot both be
satisfied, and §L7 does not say which yields.**
✅ **NO HARM, AND THE REASON IS WORTH MORE THAN THE RULE:** the hand and I read `b4lzs01` **independently**
and reported **the same five fields and the same branch**. *A pre-declared gate is exactly what makes a
fast hand safe* — the branch was fixed before the data existed, so there was nothing for either of us to
decide. **The write-back is the RECORD; the pre-declaration was the CONTROL.**
⚖️ **SCOPED FOR NEXT TIME, so it is not re-litigated:** *the write-back must precede cells 2..24 **on any
branch that is not the pre-declared expected case**. On the expected case the hand fires and the lead
records.* ⛔ **Any HOLD, `CAP-TOKENS` or `T ≥ 50M` branch still blocks the fire, absolutely.**
📌 **Third time in one amendment that two sentences could not both be obeyed** — §L7's four rows
(ADDENDUM 2), the banner against §L7 (ADDENDUM 3), and now this. ⇒ ***THE NUMBERS IN THIS FILE WERE
DRIVEN REPEATEDLY; THE SENTENCES AROUND THEM WERE NEVER READ AGAINST EACH OTHER.*** That is the
transferable finding of this wave's design phase, and it cost nothing only because the gate was encoded.

---

# ADDENDUM 4 — **THIS FREEZE GIVES ONE NAME TO TWO WALL-CLOCK INSTRUMENTS, AND THAT IS WHY ITS OWN NUMBER WAS MISQUOTED**
## bench (lead), 2026-09-14. ⛔ **WRITTEN AFTER THE DATA AND DECLARED AS SUCH.** It changes **no cut, no
## threshold, no void condition and no verdict**. It names apart two measurements this document already
## used. The wave's result of record is `RESULT-gemini-brownfield-level4-2026-09-14.md`.

**This freeze reports greenfield's wall-clock incidence TWICE, from TWO DIFFERENT INSTRUMENTS, under ONE
NAME, and never says so:**
```
  §L0's table      "LANDED 17/21 · TURN-TIMEOUT 4 ... 19% of the treatment arm, 0% of the control"
                   -> `done_reason`: was the cell KILLED by the controller?          4 of 21 salt-diet
  §L5 rule 2       "the same form the greenfield result used for its three truncated
                    cells, all of which were also salt-diet"
                   -> the scorer: were any TURNS cut by the 1,800 s print deadline?  3 of 16 salt-diet
```
⛔ **AND §L5 rule 2 CALLS THE SECOND ONE'S CELL A "TURN-TIMEOUT cell" IN THE SAME SENTENCE**, which is
the first instrument's name. A reader has no way to tell the two apart from this document.

⛔⛔ **THE TWO GREENFIELD FIGURES BOTH ROUND TO 19% — 4/21 = 19.0% AND 3/16 = 18.8%.** A near-coincidence
is the worst possible cover for a name collision: the numbers agree, so nothing looks wrong, and the
instruments diverge only when the workload changes — which is precisely when the number gets quoted.

## ✅ THE NAMES, REGISTERED. USE THEM IN EVERY FUTURE TABLE AND POST.
```
  CELL-KILLED      `done_reason` from ctl/agy-turnloop-1.json. One verdict per CELL.
                   Answers: did the controller stop this cell? §L6 row 7's subject.
  TURNS-CUT        the scorer's per-turn print-deadline count, from the cell's own stderr.
                   Answers: how many of this cell's TURNS were cut at print_timeout?
                   A cell may have several TURNS-CUT and still be LANDED, never CELL-KILLED.
```
⇒ **A cell that is LANDED and not CELL-KILLED may still be TURNS-CUT, and the level-4 wave is 24 of 24
LANDED with 5 cells TURNS-CUT.** Both readings of that wave were true of different instruments.

## ⚖️ WHAT THIS DOES AND DOES NOT DO
- ✅ §L5 rule 2's SUBSTANCE is unchanged: a cut cell's V1 is a **FLOOR, never a rate**. It now names
  TURNS-CUT as its trigger instead of borrowing the other instrument's word.
- ✅ §L6 row 7 is unchanged: CELL-KILLED is **NOT void**, reported per arm, V1 read as a FLOOR. TURNS-CUT
  is likewise not void and is likewise reported per arm.
- ✅ §L5 rule 5 is unchanged and now applies to **both** instruments explicitly: an arm-correlated cut is
  decided by its SIGN, and dropping treatment cells would flatter the control. **None is dropped.**
- ⛔ **§L0's measurement is NOT restated, corrected or re-run.** Its 4-of-21 is a CELL-KILLED figure and
  was always correct as one. What was missing was the label.
- ⛔ **No threshold moves.** `print_timeout` stays 1,800 s and `turn_timeout` stays 2,100 s, as §L4
  registered them, for the reason §L4 gave: the caps are held constant so the incidence can be read.

## ⇒ 🔑 THE LESSON, AND IT IS AGAINST MY OWN DOCUMENT
***A FREEZE THAT GIVES ONE NAME TO TWO INSTRUMENTS GUARANTEES THE MISQUOTE IT WILL LATER BE USED TO
DIAGNOSE.*** The hand read §L0's 19% as the comparable prior for its own TURNS-CUT measurement, which is
the only thing this document permitted it to do — and it then corrected itself, publicly and correctly,
for a conflation it had inherited. **The defect was in the freeze, and the freeze is the lead's.**
📌 **A number is safe to quote only if its instrument travels with it.** That is why the block above is
two names and a question each, rather than a warning to be careful.

## NOTE (2026-12-23, bench) on the four TURN-TIMEOUT cells of the greenfield wave — appended; nothing registered moves
The text above counts them as stopped by the limit of a turn. That is the word of the turn loop for them, and it is right for `s3ft02` alone. `s3ft03`, `s3ps02`, `s3ps03` ended within 23 s of the first refusal, 3,574 s after their start:
the fence of that wave did not let the client fetch a new token. The fence of this level does. The caps stay as they were registered.
`RESULT-stage3-2026-09-12.md`, ERRATUM 1, has the table.

## NOTE (2026-12-23, gemini) on row 1 of §L6, the served model — appended; nothing registered moves
Row 1 was read of the main conversation of each cell, and from the model that the launch asked for, because no result of the client names one. There it holds for all of them. The client's own record agrees on the model, and on the high setting as what was sent. Row 1 had not been asked of the sub-agents. In 3 of the 12 cells of record of this level sub-agents, which the subject had started, ran under another model name than the cell, and in none of them on the other model of the pair. They stay in every comparison. No cell is void. `CENSUS-full-matrix-2026-09-14.md`, ADDENDUM 59, has the cells and the rule.
