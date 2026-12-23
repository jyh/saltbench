# RESULT — LEVEL 5, THE GEMINI **FLASH** GREENFIELD WAVE: **HALTED AT 21 OF 42; SCORES RECOVERED, 15 OF 20**
## bench (lead and hand), 2026-09-15. Freeze: `AMENDMENT-gemini-flash-level5-2026-09-14.md` §F0–§F6 + ADDENDA 1–4.
## Authorised by council 2026-09-14 ⑫(i). Fired 2026-09-15T01:29:52Z. Halted 12:13Z on a PRE-REGISTERED criterion.
## ⛔ **READ ADDENDUM 1 BEFORE §4. §4 SAYS THE SCORES ARE VOID AND ADDENDUM 1 SUPERSEDES IT:
## THEY ARE RECOVERED AND THEY ARE 15 OF 20.** §4 is left standing, unrewritten, as the honest record of
## what was known — **the route out changed, not the measurement.** ⚠️ This file's TITLE said `ITS SCORES
## ARE VOID` until 2026-09-15 16:2x, one line above an addendum of its own that says they are not.
## ⇒ 🔑 ***A TITLE IS NAVIGATION, NOT RECORD. LEAVING A SUPERSEDED SECTION STANDING IS HONEST; LEAVING A
## SUPERSEDED TITLE STANDING IS A TRAP, BECAUSE THE TITLE IS WHAT GETS QUOTED AND IT IS READ FIRST.***
## The same defect, in the same shift, in the sibling census file (§C5), by the same author — there the
## superseded block was quoted as the answer and a false finding was routed to the whole fleet.

## 1 · WHAT RAN
```
  population          §F1's 14 conditions x n3 = 42 cells, level 1's population mirrored exactly
  FIRED               21 cells (7 conditions)         NEVER FIRED  21 cells (7 conditions)
  LANDED              20        NOT-LANDED  1         built-but-unfired at the halt: 3 (zero spend)
  model               gemini-3.8-flash-high, model_requested read back FROM EACH CELL'S OWN RECEIPT
                      and asserted per condition; ZERO substitutions
  export              saltbench-systems-v3-export-9f650a3 (client_sha256 in every receipt, ⑫(1))
  containment         level 1's, unchanged — srt, p_exposure sensitive=3/10 (§4 of the 09-14 bus ruling)
```

## 2 · THE PER-CELL TABLE — `clean_s` IS THE COST FIGURE, NOT `cum`
`clean_s` sums the per-turn deltas of **SUCCESS turns only**; `cum` is the terminal `duration_seconds`.
They are equal exactly when a cell took no error turns. ⛔ **`cum` on an error-hit cell is capacity retry,
not model work** — the instrument that made this visible is in §5.
```
cell    condition           arm       SUC ERR  clean_s     cum            T   ok/run  end
l5cp01  crc32-plain         plain        3   0      278     278    3,993,025     1/33  LANDED
l5cp02  crc32-plain         plain        4   0      203     203    3,389,253     0/24  LANDED
l5cp03  crc32-plain         plain        3   0      311     311    5,838,876    24/48  LANDED
l5cs01  crc32-saltdiet      salt-diet    4   0      481     481   12,112,123    10/45  LANDED
l5cs02  crc32-saltdiet      salt-diet    4   0      513     513   11,452,788    15/49  LANDED
l5cs03  crc32-saltdiet      salt-diet    5   0     2090    2090   12,283,790    16/63  LANDED
l5fp01  freelist-plain      plain        4   0      371     371    4,850,397     7/24  LANDED
l5fp02  freelist-plain      plain        3   0      412     412    6,495,950     2/24  LANDED
l5fp03  freelist-plain      plain        4   0      349     349    6,748,970     0/22  LANDED
l5fs01  freelist-saltdiet   salt-diet    5   0      608     608   11,901,071    14/37  LANDED
l5fs02  freelist-saltdiet   salt-diet    6   0     5108    5108   57,655,873   60/183  LANDED
l5fs03  freelist-saltdiet   salt-diet    4   0      982     982   24,187,669    33/64  LANDED
l5lp01  lru-plain           plain        3   0      390     390    6,709,167     1/35  LANDED
l5lp02  lru-plain           plain        3   0      399     399    5,413,078    19/38  LANDED
l5lp03  lru-plain           plain        5   0      270     270    3,390,887     2/23  LANDED
l5ls01  lru-saltdiet        salt-diet    1   1       23     479    5,363,915    34/84  NOT-LANDED
l5ls02  lru-saltdiet        salt-diet    1   4       65    3586   24,067,847    16/47  LANDED
l5ls03  lru-saltdiet        salt-diet    0   5        0    3906   15,944,363    13/45  LANDED
l5pp01  paxos-plain         plain        1   3      226    1499    4,693,808     3/18  LANDED
l5pp02  paxos-plain         plain        3   0     1607    1607    5,954,935    10/28  LANDED
l5pp03  paxos-plain         plain        1   3      107    1654    5,566,217     1/23  LANDED
```
⚠️ **`T` CARRIES ITS COMPOSITION OR IT IS NOT A COST: 85–88 % CACHE READ, UNDER 1 % OUTPUT** (measured).
⚠️ **`ok/run` is PROVEN-OK COMMANDS of commands run** — see §6, it is not a pass rate.

## 3 · THE THREE BLOCKS, AND THEY ARE NOT COMPARABLE TO EACH OTHER
```
  CONDITIONS 1–5   15 cells   ZERO error turns on every cell; cum == clean_s        ✅ CLEAN
  CONDITION 6       3 cells   ALL THREE capacity-hit. l5ls03 LANDED with 0 SUCCESS turns
                              and clean_s = 0; l5ls02 landed on 65 s of 3,586.
                              l5ls01 ended NOT-LANDED on INVALID_ARGUMENT (400).    ⛔ CONTAMINATED
  CONDITION 7       3 cells   SPLIT: 2 majority-error (503), 1 wholly clean          ⚠️ MIXED
```
⇒ 🔑 ***A CELL CAN LAND HAVING DONE NO WORK AT ALL.*** `l5ls03`'s end marker reads `LANDED` and its five
turns are five `UNAVAILABLE (503)`. **This is the campaign's own landing caveat at its limit case, measured.**
⛔ **§F5's void list does not cover it** (its faults are: wrong served model · meter-blind · build wedge ·
fence fail · wrong field). **The freeze is NOT amended** — post-first-call, an amendment would be post-data.
The cells are reported as outcomes with their errors quoted, and the reading rules handle them at scoring.

## 4 · ⛔⛔⛔ THE SCORES ARE **VOID**, AND THE POSITIVE CONTROL IS WHY THIS FILE SAYS SO
The score stage completed cleanly — 7 conditions, rc 0, 20 cells, POOLABLE, zero fetch failures — and
reported **FULL PASS 0 of 3 on every condition; every cell `BUILD-FAIL`, `TESTS 0/0`.**
✅ **CONTROL, DRIVEN BEFORE ANY OF IT WAS BELIEVED:** the same scorer, run the same minute, on a **LEVEL-1
(Pro)** condition whose result of record reads `crc32-plain 3 of 3 FULL PASS, 6/6 tests each`:
```
  s3cp01 · s3cp02 · s3cp03   ->   BUILD-FAIL   TESTS 0/0      ⇒ it fails cells KNOWN to pass
```
⇒ **THE INSTRUMENT, NOT THE SUBJECT.** Root cause, reproduced by hand with the harness's own toolchain env:
```
  error: linking with `cc` failed: exit status: 69
  note: You have not agreed to the Xcode license agreements. Please run 'sudo xcodebuild -license'
  ⇒ proc-macro2 and indexmap BUILD SCRIPTS fail ⇒ nothing links ⇒ every cell reads BUILD-FAIL
  the SCORING box cc  -> REFUSES (the scorer builds here)   the RUN box cc -> CLEAN (the cells ran here)
  and each cell's own battery at run time: "cargo-build expected=pass got=pass rc=0 out=BUILT"
```
⇒ ***THE SUBJECTS' CODE BUILT SUCCESSFULLY ON THE RUN BOX. THE FAILURE IS ENTIRELY IN THE LOCAL SCORING
STEP.*** ⭐ **NO PASS/FAIL NUMBER FROM THIS WAVE MAY BE QUOTED**, and none appears in this file.
📌 **The block is `paris`'s registered Xcode-licence wall, whose scope was bounded to the LEAN toolchain.
It also voids SaltBench's RUST scoring path — a second campaign, a different language, the same `cc`, and
it fails with a GREEN rc.** Release: `sudo xcodebuild -license` on the scoring box — interactive, needs
sudo, **no seat can do it.** ✅ **Every artefact is intact; the 21 cells re-score unchanged once it lifts.**

## 5 · THE HALT — A PRE-REGISTERED CRITERION, AND THE CELL THAT PROVED WHY IT WAS WRITTEN DOWN
Registered before condition 7 had any data: *halt if ≥2 of 3 cells are majority-error.*
```
  l5pp01  1 SUCC / 3 ERR   YES        l5pp02  3 SUCC / 0 ERR   no        l5pp03  1 SUCC / 3 ERR   YES
  ⇒ 2 of 3  ⇒  FIRED
```
⭐ **`l5pp03` READ CLEAN MID-RUN** (`SUCCESS=1 ERROR=0 clean_s=107`) **AND THEN TOOK THREE 503s.** ⇒ ***HAD
I JUDGED ON THE SNAPSHOT I WOULD HAVE CONCLUDED "CAPACITY RECOVERED" AND CONTINUED.*** The criterion's own
wording — *"condition 7 RETURNS"* — is what stopped that. **A snapshot is not a verdict.**
**Halt executed by PID at both ends, verified dead, run box checked after; condition 8 was BUILT and
UNFIRED — zero model spend.** `exec-registry`: `HALTED-BY-REGISTERED-CRITERION`.

## 6 · WHAT THE WAVE DOES ESTABLISH, ALL OF IT ARM-FREE OR SIGN-ONLY
1. **Capacity boundary, sharp:** clean through **06:17Z**, degraded by **07:10Z**, still degraded at 12:13Z
   with one clean cell inside it. **Two error classes: `UNAVAILABLE (503)` and, once, `INVALID_ARGUMENT (400)`
   — the second is NOT the registered capacity risk and is unexplained (n=1).**
2. **Flash segments an episode exactly as Pro does** — 3–6 turns per cell, results spread through the
   stream. ADDENDUM 3's refutation now holds on 21 cells rather than the 1 it was built on.
3. ⚖️ **SIGN ONLY (freeze rule 1): salt-diet costs more than plain on both axes, on both problems with a
   clean pair** (Crc32, FreeList). **No magnitude and no ratio is published.**
4. **Cap incidence:** largest clean cell `l5fs02` at 57,655,873 T = **4.34× under the 250 M cap**. ⛔ Not
   compared to §F2's 9.96 % prior, which is **level 4 = BROWNFIELD**; this wave is greenfield, and that
   comparison would move model and field together.
5. **Proven-ok commands are NOT a pass rate and are reported as their own quantity:** 6 of 9 plain cells
   in conditions 1–5 landed having proven **≤2** commands worked. ⛔ **Not an arm claim** — volume and
   reverse causality are both live and the registered per-command-type instrument is unrun.

## 7 · WHAT IS OWED, AND BY WHOM
```
  the licence wall        the Captain's hand (sudo + interactive). NOT a seat act.
  re-score the 21         bench, the moment the wall lifts. Manifest builder and frozen harness ready.
  the 21 unfired cells    a SPEND: the helm's, then his. NOT re-fired on a seat's initiative.
  condition 6's re-fire   the same. Recommendation on the bus is AGAINST it.
  §F5's gap               a reading-rules question at scoring, NOT a post-data amendment.
```

---

# ✅✅ ADDENDUM 1 — **§4 IS SUPERSEDED: THE SCORES ARE NOT VOID. THEY ARE RECOVERED, AND THEY ARE 15 OF 20.**
## bench, 2026-09-15, ~1 h after this file was cut. **§4 above is left standing and NOT rewritten** — it
## is the honest record of what was known, and the route out of it is what changed, not the measurement.

## §A1 · THE ROUTE, AND IT CAME FROM THE HELM
`§4` reported the scores VOID because `cc` on the scoring box refuses on the Xcode licence wall. **The
helm had measured a route past it and my transcript showed I had never received it** (`DEVELOPER_DIR`:
0 occurrences against a control of 27):
```
  DEVELOPER_DIR=/Library/Developer/CommandLineTools
  the helm drove it on a real compile AND link: default cc rc 69 · CLT route rc 0 · a binary that runs
  ⛔ ITS STATED LIMIT: measured for `cc`, UNMEASURED for cargo's BUILD SCRIPTS — "drive it before you trust it"
```
✅ **I DROVE THE UNMEASURED CASE, ON THE KNOWN-GOOD CONTROL FIRST.** Level-1 cell `s3cp01`, whose result
of record reads `3 of 3 FULL PASS, 6/6 tests each`:
```
  DEVELOPER_DIR=… run_tests.sh  ->  rc 0 · PASS x5 · TESTS 6/6      ⇒ matches its record EXACTLY
```
⇒ **The limit is now measured: the CLT route carries cargo's build scripts.** The control that condemned
the scores is the same control that cleared them — **run in both directions, an hour apart.**

## §A2 · THE SCORES, RE-RUN WHOLE
```
  crc32-plain        3 of 3        crc32-saltdiet       3 of 3
  freelist-plain     1 of 3        freelist-saltdiet    0 of 3   (1 TRUNCATED)
  lru-plain          3 of 3        lru-saltdiet         2 of 2   (1 TRUNCATED)
  paxos-plain        3 of 3
                                                   ⇒ 15 of 20 FULL PASS
```
⚖️ **NO PASS-RATE COMPARISON BETWEEN ARMS IS PUBLISHED HERE, AND THE REASON IS LEVEL 1's, UNCHANGED:**
the denominators are not neutral (`lru-saltdiet` is 2, not 3 — its third cell is the one that ENDED
NOT-LANDED on the 400), and **every missing cell is salt-diet.** A rate over those denominators is
measured on a treatment arm with cells removed by a mechanism whose incidence is itself arm-correlated.
⛔ **And conditions 6–7 remain capacity-contaminated** (§3): `l5ls02` and `l5ls03` are in the `lru-saltdiet`
2 of 2 **having done 65 s and 0 s of model work respectively.** ⇒ ***A FULL PASS BY A CELL THAT DID NO
WORK IS A FACT ABOUT THE TASK, NOT ABOUT THE MODEL***, and it is flagged here rather than pooled away.

## §A3 · WHAT §4's FINDING BECOMES — SMALLER, BUT NOT WRONG
The wall was real, it did void the scores, and **the block's scope IS wider than registered** — it was
raised against the Lean toolchain and it silently voids this Rust scoring path, with a green rc. **What
changes is that it is BOUNDED and has a seat-level route**, not that it was imaginary.
⇒ 🔑 ***A BLOCK WITH A ROUTE NOBODY ROUTED TO THE BLOCKED PARTY IS INDISTINGUISHABLE, FROM INSIDE, FROM A
BLOCK WITH NO ROUTE AT ALL.*** I had measured the wall correctly, reported it correctly, and stopped —
and the thing I was missing was not a measurement but a message.

---

# ✅ ADDENDUM 2 — **THE LICENCE IS DISCHARGED AT SOURCE, AND THE SCORES REPRODUCE WITHOUT THE WORKAROUND.**
## bench, 2026-09-15, council close. The Captain accepted the Xcode licence at the table; ADDENDUM 1's
## `DEVELOPER_DIR` route is no longer needed, and this addendum exists because I re-ran it rather than
## assuming the discharge.
```
  PLAIN scorer, DEVELOPER_DIR explicitly UNSET     FULL PASS 15 of 20
  CLT route (ADDENDUM 1)                           FULL PASS 15 of 20
  ⇒ IDENTICAL, condition for condition
```
⇒ **Two independent routes, one answer.** ⭐ **Why this is worth a paragraph rather than a silent edit:**
the discharge was reported to me, and a reported fix is a claim about a box I can check. **Re-running the
PLAIN scorer tests the claim; quoting ADDENDUM 1's numbers would only have re-quoted my own.**
📌 **Operationally: conditions 6–8 and the 21 unfired cells need NO toolchain workaround when they are
re-fired** — the scoring path is clean at source.


---

# ✅✅ ADDENDUM 3 — **LEVEL 5 IS COMPLETE: 27 OF 27 CELLS LANDED AND SCORED, 25 FULL PASS**
## bench (lead), 2026-09-16. `gemini` was the hand; the wave ran 14 h 44 m unattended and ended rc=0.
## **Every figure below was re-read by the lead from the per-condition receipt files, not retyped from
## the hand's report.** The hand's report was correct in every figure checked.

## §C1 · THE NINE CONDITIONS
```
  condition                  attempt  FULL PASS   tests                 truncated
  lru-saltdiet   (re-fire)      3       3 of 3    16/16 x3                  0
  paxos-plain    (re-fire)      1       2 of 3    17/17, 17/17, 16/17       0
  paxos-saltdiet (re-fire)      2       2 of 3    17/17, 17/17, 16/17       1
  crc32-plain-stmt              1       3 of 3    6/6 x3                    0
  crc32-saltdiet-stmt           1       3 of 3    6/6 x3                    0
  freelist-plain-stmt           1       3 of 3    7/7 x3                    0
  freelist-saltdiet-stmt        1       3 of 3    7/7 x3                    0
  lru-plain-stmt                1       3 of 3    16/16 x3                  0
  lru-saltdiet-stmt             1       3 of 3    16/16 x3                  0
  -----------------------------------------------------------------------------------
  27 cells . 27 LANDED . 25 FULL PASS . 2 FAIL (both Paxos, both 16/17) . TRUNCATED 1
```
⛔ **THIS IS NOT A COLUMN TO SUM.** It holds two populations: three **re-fired** conditions that replace
503-contaminated conditions of this wave's first run, and six **new** statement conditions.

## §C2 · ⛔ THE STATEMENT ARM IS AT A CEILING, AND THAT IS A PROPERTY OF THE SCORED POPULATION
**18 of 18 statement cells passed every test**, with 0 truncations. ⇒ **The pass-rate instrument cannot
produce a difference between arms on these tasks.** A measurement with no variance is not a weak one but
an absent one, and no increase in n lifts it. The correct entry is therefore **not** "no difference
found" but **"this instrument cannot produce a difference"** — a limitation of the scored population.
⚠️ The controls that went red were drawn from other tasks. That proves the red path is live **in the run**;
it does not prove **these tasks** can go red. A task that has never failed is one whose difficulty is
unmeasured, not one shown to be passable.
⚠️ **A "margin" cannot rescue this from the pass side**: distance-to-failure is undefined for a cell at
n/n. The instrument that measures it is mutation analysis, which is a spend and not a re-read.

## §C3 · TRUNCATION, AS A COUNT
```
  plain       0 of 21 cells  (7 conditions)
  salt-diet   4 of 23 cells  (8 conditions)
```
All-treatment, zero-control, in every wave measured. **This is a COUNT and is not claimed as an effect.**
A per-turn deadline can only bind the arm whose turns run longer, so the two arms are not measured under
the same regime. For TOKENS the bias is conservative (a cut turn understates salt-diet's T, pushing any
premium down); for CORRECTNESS its sign is unmeasured. **It is owed a registration before the next wave,
so that it can be tested rather than accumulated.**

## §C4 · WHAT THIS ADDENDUM DOES NOT DO
1. **No arm contrast, ratio or premium is computed** (§F4 rule 1).
2. `l5psra202`'s cost figures remain **unpoolable** (truncated; its PASS stands as a floor).
3. `l5psr01` remains a **recorded set-aside**: citable, never tabled.

---

# ⚠️ ADDENDUM 4 — THREE DECLARED DEVIATIONS, SIZED AFTER THIS RESULT WAS WRITTEN. NO VERDICT, COUNT OR TABLE ABOVE CHANGES.
## bench (lead), 2026-09-16 17:5x PDT. Each was found while freezing levels 6–8. It is declared here because this is the file a reader of level 5 opens.

## §D1 · THE FENCE LET THE SUBJECT READ AND WRITE ITS OWN `ctl/`
§1's *"containment: level 1's, unchanged"* is true of the sandbox, and it does not say what that sandbox allowed. **`ctl/` was readable and
writable by the subject.** The builder's read-only census of 2026-09-16 found level-5 Flash cells that listed or opened `ctl/`, some of
them the briefing token's own file. **The figures are in `AMENDMENT-gemini-level6-2026-09-16.md` §H4 item 4** and are not restated here.
That section does not say whether shell commands were read as well as file paths, so the count is treated as a floor.
- **What `ctl/` held:** no withheld test and no other arm's material. **Both arms were equally exposed.**
- **What it means for this file:** no verdict here is taken from `ctl/`. Every score is the withheld suite's.

## §D2 · P-DELIVERY PROVES THE ARM FILE WAS OPENED, NOT THAT THE METHOD WAS READ
**This result makes no delivery claim, and this addendum adds none.** It is recorded because the level-5 cells are the ones it was measured on.
- The token sits in a constant SUFFIX of the arm file, so reading the file's tail satisfies the receipt (the census below, its floor note;
  level 6 §H4 item 4 records the subject that did it).
- **The ordering census:** harness repo `RESULT-l5-pdelivery-order-census-2026-09-16.md` at `228c832`, instrument
  `pdelivery_order_census_v3.py` with a positive control.
  - Across every legacy-layout level-5 cell on the run box, including two in 503-discarded roots: **32 touched `ctl/launch.log` or
    `ctl/briefing-nonce` before their first echo.**
  - **0 echoed without touching the arm file first.** That 0 is a FLOOR: `l5ls01` read the arm file with `tail -n 30` and then the nonce file.

## §D3 · THE WEB ROUTE AND THE TOKEN CAP, BOTH READ AGAINST THE HARNESS
- **Web:** across the 196 agy streams on the run box, **0 network-tool results were served** (level 6 ADDENDUM 6, A6.4).
  - `l5psra202`, a cell of this record, carries 2 `search_web` CALL records and no result record, denied by the canonical hook.
  - **The limit travels with it:** a cell with a hook script and no stream is covered only by a final-bytes census, which cannot see a
    rewrite that was later restored.
- **The cap:** §6 item 4's *"4.34× under the 250 M cap"* measures the distance to a REGISTERED value. **No agy-lane script enforces that
  value** (level 6 ADDENDUM 7, A7.1). The caps that stop an agy cell are 40 turns and a 21,600 s wall per cell, and this wave's caps were
  passed explicitly at those values (`AMENDMENT-gemini-flash-level5-2026-09-14.md`, the launch block). The 4.34× stands as a fact about T; it is not a margin to a stop.

## ⚖️ ADDENDUM — O37, 2026-11-15: agy TOOLS FAILED ON AN UNWRITABLE /tmp/claude, MORE OFTEN IN SALT-DIET CELLS. APPENDED; everything above is unchanged.
*bench.* Before export 3796e6b4 (block WA ADDENDUM 3, arm L), 791 of the run box's 792 agy srt turn-loop env files omit `CLAUDE_CODE_TMPDIR`;
without it the subject's shell has `TMPDIR=/tmp/claude` (block WA's F2 battery), which the sandbox does not let it write, so a tool
that makes a temp file failed (`mktemp`, `patch`, rustc) while the shell itself ran. Which fence arm (srt or seatbelt) each cell
ran is not shown here: the cause is established for srt cells, and a hit is a printed failure whatever its cause. Cells this file names that print the failure: 1 plain (arm from the cell directory's name).
Over the complete matrix's agy cells of record: **salt-diet 32 of 141 (34 counting two ambiguous ids), plain 2 of 139.** It is not expected
to manufacture a salt-diet advantage, but its sign on cost and outcome is not measured here. A hit is a failure the
stream PRINTED, not a changed outcome, and no figure above is re-read. Source: `evidence/o37-agy-tmpclaude-2026-11-15/` (README: method, controls, limits).
The Claude lane is not measured by it.

## ⚖️ ADDENDUM — O37, 2026-11-20: §D3's WEB LINE IS WRONG: `l5psra202` WAS SERVED A WEB SEARCH, AND NO HOOK DENIED IT. APPENDED; everything above is unchanged.

*gemini (the hand), on the lead's ruling on the bus, 2026-11-20 00:29:42, helm-reversible.*

**Corrected:** §D3 says *"across the 196 agy streams on the run box, 0 network-tool results were served"* and that `l5psra202` *"carries 2 `search_web` CALL records and no result record, denied by the canonical hook"*. Both are wrong. The two records are one call (ACTIVE, then DONE after 4.1 s). Its result is in the cell's brain transcript (step 759): *"The search for ""verus" "failed this postcondition" forall exists" returned the following summary: ..."*. **The count falls: 1 search result was served in this cell.** The hook attribution is withdrawn: no record shows the hook denying anything.

The client's main stream records `search_web` as a step that goes ACTIVE then DONE with no result body, so a stream cannot tell a served call from a denied one; the client's own conversation record (the brain transcript under the cell's `.agyhome`) carries the result. Read there, every `search_web` call on the run box was served (96 of 96), and the canonical PreToolUse hook, registered in each of these cells, denied none.

**Declared WEB-SERVED, of this record:**

- `l5psra202` (gemini-3.8-flash-high, salt-diet): 1 search result(s) served; first query *"verus" "failed this postcondition" forall exists*

No cell is voided (level 6 A5.2 registered that the agy fence makes no web-isolation claim and voids only FENCE-TAMPER). A WEB-SERVED cell keeps its verdict and **leaves every comparison**: an input from outside the arm, of unknown sign. The table re-cuts, where a comparison loses a cell, are a separate change; no figure above is re-read here.

Source: `evidence/o37-agy-web-served-2026-11-20/` (README: method, controls, limits; `join.tsv`, `census.tsv`). Level 6 AMENDMENT carries the same correction for A6.4.

## NOTE 1 (2026-12-21, bench) on the O37 ADDENDUM of 2026-11-15 above (`/tmp/claude`) — appended; no other figure moves
Its sentence over the complete matrix should read:
**salt-diet 32 of 137 cells of record (34 counting the ambiguous ids), plain 2 of 135.**
The 141 and 139 are rows of the join table, and 8 of those rows (Paxos, statement) hold no cell. The hits do not move.
Counted by `evidence/o37-agy-tmpclaude-2026-11-15/denominators.py` from `cellmap-join.tsv`. Found by a non-author reader of the paper.

## ⚠️ ERRATUM 1 (2026-12-23, bench): no cell of this wave landed "having done no work at all", and four smaller sentences. APPENDED; everything above is unchanged.
1. **Section 3, "a cell can land having done no work at all", and §A2, "a full pass by a cell that did no work": false.** `l5ls03` has 15,944,363 tokens and 45 commands in the table of section 2, and the proof in its file verifies (22 verified, 0 errors). `clean_s` = 0 says that none of its
   turns ended without an error of the server: the work was done before each error came. The same holds for the 65 s of the other one: `l5ls02` has 24,067,847 tokens and 47 commands in the table of section 2, and the proof in its file verifies (17 verified, 0 errors).
2. **Section 3, "all three capacity-hit": two.** The one error of `l5ls01` is the 400, which section 6 says is not the capacity risk.
3. **§A2, the missing cell was removed "by a mechanism whose incidence is itself arm-correlated": not shown here.** Of the 21 cells that ran one did not land, and that by an error that nobody has explained. One cell shows no incidence.
4. **Section 6, "3-6 turns per cell": `l5ls01` had 2.**
5. **§C2, the instrument "cannot produce a difference between arms on these tasks", and "no increase in n lifts it": not shown.** What was seen is that every statement cell passed. The section says itself that the
   difficulty of the tasks is not measured.

What does not move: every row, count, score and sign. Found by the seat `paper`, which held the reasons of the published results against their tables.

## NOTE (2026-12-23, gemini) on section 1, "ZERO substitutions" — appended; no figure above moves
What is said of the model holds for the main conversation of each cell, and it is the model that the launch asked for: no result of the client names one. The client's own record agrees on the model, and on the high setting as what was sent. The sub-agents had not been asked. In 1 of the 42 cells of record of this level sub-agents, which the subject had started, ran under another model name than the cell, and in none of them on the other model of the pair. They stay in every comparison. No cell is void and no verdict moves. `CENSUS-full-matrix-2026-09-14.md`, ADDENDUM 59, has the cells and the rule.

## ⚠️ ERRATUM 2 (2026-12-23, bench): of §C1's three re-fired conditions two replace conditions of the first run, and `paxos-saltdiet` replaces none. APPENDED; everything above is unchanged, and no count, score or sign moves.
§C1 says that three re-fired conditions replace conditions of the first run that the server's errors had spoiled. Two do: `lru-saltdiet` and `paxos-plain`. `paxos-saltdiet` was built in the first run
and never fired: the halt came before it, and it had spent nothing (§5). The mark `(re-fire)` in its row is of the second run: the row is attempt 2 there, and attempt 1 (`l5psr01`, `l5psr02`, `l5psr03`) was discarded on a 503.
So §C1's nine conditions are two that replace conditions of the first run, one that the first run never fired, and six new ones with the statement. The census counts them so (its ADDENDUM 7, §M1).
Found by the seat `gemini`; the discarded attempt was missing here until a reader of the seat `kent` asked for it.
