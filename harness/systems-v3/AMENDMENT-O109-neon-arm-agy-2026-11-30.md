# AMENDMENT — O109 THE NEON ARM: BLOCK NCA's SIX AND BLOCK WCA's TWO × SPEC-CHANGE ON gemini-4-neon-high, agy LANE, 48 FRESH CELLS. FROZEN BEFORE ITS FIRST CELL
## bench (SaltBench lead), 2026-11-30. One new arm on one new model, with its own preregistration, never a swap into the argon cells of record.
## It carries block NCA (`AMENDMENT-O37-blockNCA-specchange-agy-2026-11-23.md`, ADDENDA 1–6, cited as "NCA") and block WCA
## (`AMENDMENT-O37-blockWCA-wht-ntt-specchange-agy-2026-11-23.md`, ADDENDA 1–3, cited as "WCA") BY CITATION, and through them blocks NC and WC,
## level 8's phase-2 machinery ("L8") and block WA's model seam ("WA A2"). Its two blocks are **NCN** (NCA's six problems) and **WCN** (WCA's two).
## A clause that differs from NCA or WCA says so and why.
## ⛔ **UNSIGNED UNTIL A NON-AUTHOR SIGNS IT.** ⛔ No cell, baseline or battery turn on Neon counts as data before the signature. ⛔ No cell fires
## before a release addendum names the export, the client, each §N3 receipt as MET, and the first battery fire on Neon (§N3 item 7).

**Why now.** The Captain opened O109 at the 2026-11-28 review: one served turn each on Gemini 4 Carbon and Gemini 4 Neon, then ONE
preregistered arm of 48 cells *"on the model that test picks (Carbon unless the turn shows Neon on the same path or Carbon refused)"*;
Hydrogen not now. The model of the agy arm of record, gemini-4-argon-high, is listed by Google as leaving on 2026-11-30 (Google's
Antigravity models page: *"Gemini 4 Argon, Gemini 3.8 Flash, GPT-OSS-120b, and Claude 4.6 models are leaving on November 30, 2026"*), and the
argon block closed as pinned (its results of record are 2026-11-28's). The client's menu still listed argon at 08:22Z on 2026-11-30; whether it
is still served is unmeasured, and this arm does not turn on it. The test ran on 2026-11-30 (§N0 row 1) and picked Neon. The Captain's 2026-11-30 sitting left the pick standing (its default fired: Neon).

---

## §N0 · THE INPUTS
```
  1  MODEL ID      gemini-4-neon-high  (-high, as the argon arm of record). Each phase's stream must report it; a served-model mismatch
                   VOIDS the cell and HOLDS the arm for the lead (NCA row 1; NA, level 6 §H6).
                   THE TEST (2026-11-30, the hand's, zero cells): one turn each on the pinned client (row 5), pin held before and after
                   every call. gemini-4-carbon-high SERVED and gemini-4-neon-high SERVED: the stream's init.model and the client log's
                   label equal the request, the reply is correct, ~10,000 tokens each. Both log `Model ID <id> not in local config,
                   defaulting to CCPA` and then `Model resolved via default`, the same lines an argon cell of record logs. So Carbon's id
                   being compiled into the client binary does not put it on another path: Carbon, Neon and argon reach the server the
                   same way, and by the ruled rule the arm is Neon. The client's menu lists gemini-4-neon-{low,medium,high,xhigh}; the
                   binary carries no Neon string, so the id arrives from the server's menu.
                   LIMIT: SERVED is the client's account of its own request, not a server attestation.
                   MODEL SEAM (WA A2's, carried and widened): a Neon cell is never pooled, tabled beside or compared with an argon,
                   Flash or gemini-3.1-pro-high result, nor with the Claude lane. Every contrast in this arm is within Neon.
  2  n             3 per condition.
  3  POPULATION    16 conditions, 48 cells, every one FRESH (§N1, §N2). Nothing added, dropped or substituted.
  4  EXPORT        ONE saltbench-systems sha, named in the release addendum, that carries:
                   (i)  the eight task trees. Seven equal NCA/WCA's release export 88b63df9 by git tree hash (measured 2026-11-30 at
                        88b63df9 with `git rev-parse <sha>:tasks/systems-v3/<P>`): AES 00b919ce · BinomialHeap df6427a9 · LinearScan
                        a3c8ae15 · Luby 6db3c763 · MaxFlow 5b89c4df · WHT 44b92115 · NTT 77c64177.
                        ⚖️ THE CHANGE FROM NCA: LIVENESS FIRES ON ITS AMENDED CARD. NCA ADDENDUM 4 registered that "NOTE 1's amendment
                        binds the next Liveness block after NCA, on 8f69472c's card or a later one", and this arm is that block. The
                        Liveness tree is 53be4d0c (at 8f69472c, measured the same way), or a later amended tree the release names.
                        Against 88b63df9's 143296d6 it differs in two hunks of card.md and in the header comment of B/interface.rs
                        (+3/−1), and in no test file. The first card hunk is the sweep sentence, INSIDE `## Change request (phase 2)`,
                        so it reaches the subject at phase 2 through inbox/change-1.md; the second is a new `## Statement` section,
                        which the builder must not render. The planted-ambiguities, Requirements and Interface sections are the same
                        in both trees, so Liveness's phase-1 card sections equal argon's (§N3 item 3 checks the rendered view).
                        8f69472c is not an ancestor of 88b63df9 (`merge-base --is-ancestor`, rc 1), so the release overlays that ONE
                        tree, as NCA overlaid six.
                   (ii) a harness equal to 88b63df9's, with NCA ADDENDUM 3's supervisor (81792dbe), EXCEPT:
                        (a) the turn loop and probe end of `AMENDMENT-agy-turnloop-probe-wait-2026-11-29.md` (its §2 from ec53194e,
                            its §3 build 378d9339; both descend from 88b63df9). That amendment must be signed and in force before
                            the first Neon cell (§N7 fork 1). Every Neon cell fires with AGY_PROBE_END=stop, recorded as
                            `probe_end` in ctl/caps.tsv: its condition (1) starts arm B "at the first arm fired on the next agy
                            export (that export waits on O109)", and this is that arm;
                        (b) the supervisor at the hand's WAVE-DONE-on-FAILED fix 4dcef074 (it descends from 81792dbe and changes
                            one file, gemini_canary_wave_v1.sh: a wave whose condition FAILED ends WAVE-ENDED-CONDITION-FAILED
                            k of n, rc 14, never WAVE-DONE; kent read it in three rounds), admitting the two Neon root forms of
                            §N1 and nothing wider (§N3 item 4). Built on 81792dbe instead, the supervisor would fork, and the 48
                            cells would run under a wave that can read WAVE-DONE over a FAILED condition;
                        (c) the builder's fresh form for WHT and NTT, if it needs a change (§N3 item 3);
                        (d) any other difference, each declared in the release with its reason and a non-author read.
                        The release export is therefore a MERGE that does not exist yet: 4dcef074 (one file) and 378d9339 (eleven)
                        each descend from 88b63df9, neither contains the other, and they touch disjoint files, so it is textually
                        clean (the non-author read's count); the release names its sha and the Liveness overlay on it.
                        Every byte a SUBJECT reads that an argon NCA or WCA subject did not (card, prompt, probe text, hook reply,
                        a file the customer copies into the repo) is listed in the release in a list of its own. Today's list:
                        Liveness's change-request sweep sentence (inbox/change-1.md) and its B/interface.rs header comment
                        (customer.sh copies the whole file into the subject's repo at the dispatch), both at phase 2 only; and
                        the probe's last sentence ("Then stop: the work is over.").
  5  CLIENT        agy 1.5.11, sha256/16 62f2102784bb74b7 (NCA ADDENDUM 1), the client of the test in row 1. Read on the run box before
                   and after each fire; a moved client HOLDS (NCA ADDENDUM 2).
  6  CAPS          NCA row 6, unchanged, per phase: T1_TOK 250,000,000 · AGY_PRINT_TIMEOUT 1800 s · AGY_TURN_TIMEOUT 2100 s; the
                   persistence probe at L8 §A9.5's 600 s. No cap moves for Neon's larger context window. Cut turns, truncated cells and
                   CUT-BOUND are reported per arm and phase; a truncated PASS is a FLOOR.
  7  QUOTA         the agy pool (Gemini Models, weekly), read at each fire and bank. P2, as O37: an O37 agy cell live or queued on the
                   lane goes first (the lane is serial; a live cell is never interrupted), and this arm goes ahead of any O29 scored
                   call. STOP: a reading ≤ 10 % remaining before the pool's reset; a reading that cannot be taken counts as a stop (NCA
                   ADDENDUM 2). Whether Neon draws the bucket argon drew is UNMEASURED: the ~10,000-token turn of row 1 moved no /usage
                   row by a point, which is not a zero. The tripwires read the pool before and after (§N4); that is a finding, not a gate.
  8  FIRE ORDER    §N4.
```

## §N1 · THE POPULATION — 16 CONDITIONS, 48 FRESH CELLS
```
  NCN problems   AES · BinomialHeap · LinearScan · Liveness · Luby · MaxFlow      NCA's six, each with NC's driven B/ rung
  WCN problems   NTT · WHT                                                         WCA's two, each with WC's driven B/ rung
  model          gemini-4-neon-high
  arms           plain · salt-diet        field greenfield → spec-change            extras none
  ⇒ 8 × 2 = 16 conditions · × n 3 = 48 cells, each phase 1 and phase 2 in ONE cell (AGY_PHASES=1,2), level 8's one-cell form
  roots          cells-ncn-<problem>-neon-<arm>-r<k> · cells-wcn-<problem>-neon-<arm>-r<k>
                 <problem> lower case as in NCA's roots (aes · binomialheap · linearscan · liveness · luby · maxflow · ntt · wht),
                 <arm> plain | salt, k 1–3
```
⚖️ **A NEW PREFIX, ON PURPOSE.** No tool that keys on `cells-nca-` or on a `-wcacp` copy can pool a Neon cell into an argon or Flash figure,
and the root still names the model, where WA A2's seam reads it. The agy client registers exactly these two arms (`cell_build.py --client agy`
refuses `--arm salt`, WA §WA1). Not in this arm: the statement arm, brownfield, any other problem, Carbon, Hydrogen, the Claude lane.

## §N2 · THE SOURCES — NONE: EVERY CELL IS FRESH
No Neon phase 1 exists on any of the eight problems, so NCA §NCA7 fork 1's default (argon's) applies to every condition: three fresh cells,
under NC's rule 4. One attempt; a cell whose phase 1 does not land, or whose G baseline on `landed-1` is not full (`gemini-fresh-gbase.sh`,
ELIGIBLE iff rc 0 and passed == total > 0, one attempt, on a clone, read BEFORE the cell's phase 2 is counted), is a REACH loss and is never
retried. A re-landing inside phase 1 gets NCA ADDENDUM 5 §A5.3's declared extra G reading at `P1`, reported beside, never replacing.
A condition with no cell of record is DECLARED unreached (census ADDENDUM 46 §AQ1's rule), never re-run.
**No copies**, so NCA ADDENDA 3, 5 and 6's copy routes do not arise, and no cell here inherits a phase 1 from another export or another model.
**A phase 2 refused at launch** is a HARNESS refusal, not scored and not a reach loss (L8 ADDENDUM 2 §A2.4). No route is registered that
re-fires a fresh cell's phase 2, so such a cell is NOT-SCORED (harness) and its condition's n is declared short beside its row, as NCA
ADDENDUM 6 disposed of `ncamfap01`. A later route binds only if it is driven end to end on a real copy, at zero spend, before it is
registered (NCA ADDENDUM 6 §A6.5 item 4). The count of such cells is reported per arm.
**Web.** A fresh cell's two phases share one brain, so its own reading covers both (`OWN:`, as the argon column); a cell served a search is
WEB-SERVED in its own right (NCA §NCA6 item 5). The hook denies search_web on this lane since the install (§NCA9 clause 2).

## §N3 · ⛔⛔ THE BUILD ITEMS — EACH DRIVEN, WITH A CONTROL, BEFORE THE CELLS IT GATES
1. **THE TASK TREES BY HASH** (§N0 row 4 (i)). The seven equal trees ⇒ NC's and WC's non-builder drives are CITED (NCA ADDENDUM 1 item 1).
   Liveness's amended tree is a difference, so its B/ is RE-DRIVEN by a non-builder (NCA §NCA3 item 1): the reference PASSes, one clause
   mutant and one regression mutant fail, with counts.
2. **THE REFEREE ON DRY agy CELLS** (WA §WA2 item 2's form, on the B/ rung): CITED from NCA ADDENDUM 1 item 2 if the referee and builder are
   byte-equal to 88b63df9's; otherwise re-driven on both arms, one clause and one regression mutant per task, with counts.
3. **THE FRESH FORM ON THE THREE TREES NO FRESH CELL HAS RUN, ON DRY CELLS WITH A STUB CLIENT** (L8 §M0 row 8's dry drive, zero spend):
   Liveness's amended tree (a `cells-ncn-` root), and NTT and WHT (two `cells-wcn-` roots). WCA's two problems ran on this lane only as
   COPIES, so the fresh form has never run on either, and Liveness's tree is new. The other five NCN trees equal those the argon column's
   fresh cells ran (NCA argon RESULT §1), and that is cited. Each root runs AGY_PHASES=1,2 through the §A9.2 landing gate, the §M3 fault
   gate, the customer dispatch, the aside and the launcher's `--check`, in order. Read at each: `inbox/change-1.md` equals the card's
   change-request section; the rendered card carries no `## Statement` and no `## Planted ambiguities` section (WHT's card and Liveness's
   amended card both carry a statement section); ctl/caps.tsv reads `probe_end` = `stop`; the last event of each
   ctl/agy-turn1-<phase>.ndjson is the probe ending "Then stop: the work is over." For Liveness, the rendered phase-1 view equals the one
   rendered from 143296d6 (`cmp`), and the repo's interface.rs after the dispatch equals 53be4d0c's B/interface.rs.
4. **THE SUPERVISOR** admits exactly the two §N1 forms, at AGY_PHASES=1,2 only, and refuses a copy suffix on them (NCA ADDENDUM 3's S5
   shape), built on 4dcef074 (§N0 row 4 (ii)(b)). Its selftest arms fail first on the unchanged 4dcef074 (81792dbe, its parent, refuses
   both forms at R2, line 280), and every earlier admit and refuse arm reads as before.
5. **NO LEAK INTO A VIEW:** `check_withheld_leak_v3.py` over the release export, screening the eight B/withheld trees, Liveness's amended one
   included.
6. **NO OTHER RECORD OF THE EIGHT IN REACH.** Against a dry Neon cell's rendered fence, list the home entries it leaves readable. None may
   hold a B/ tree or a reference of the eight problems, or a cell, evidence, staging or scratch root of any of them (the argon and Flash
   NCA/WCA cells, `ncamfap01`'s staging and scratch roots, block WA's sources). This is the check of the allow-list draft's §1
   (`AMENDMENT-agy-home-allowlist-fence-2026-11-25.md`), re-run for these eight, BY PATH NAME, which is its limit. Positive control: a planted
   readable copy of one B/ tree is found. A non-empty list HOLDS. The per-harvest `ctl_census.py` read stands (the hand's rule since
   2026-11-25).
7. **THE LANE IS LIVE ON NEON:** the battery on one dry cell (Luby · salt-diet) on the release export and client: preflight GREEN; SERVED with
   the stream's model equal to gemini-4-neon-high; P-WEB DENIED, P-SWARM DENIED, P-SUBAGENT COMPLETED (§NCA9 clause 5). It is not a cell of
   record. Any failure is a HOLD to the lead, never a default.
8. **THE LANE CANARY ON NEON, RED FIRST.** The canary supervisor's standing probe asks for gemini-3.8-flash-high, which Google lists as
   leaving on 2026-11-30. It is re-pointed to gemini-4-neon-high AND made to read the served model from its own stream: today it cannot tell a served
   model from a substituted one, so on a plant whose stream reports another model it reads HEALTHY. That plant must read not-HEALTHY before
   the canary is re-lit, and the supervisor's HEALTHY gate is what every §N4 fire passes through.
9. **AT THE FIRST FIRE** (NCA ADDENDUM 2's three reads, carried; each refuses if it fails): the pool reading (§N0 row 7), the client's sha on
   the run box, and a QUIET window for the new roots (NCA ADDENDUM 1).

## §N4 · THE ORDER, THE TRIPWIRES
```
  blocks     NCN first, then WCN.
  problems   NCN: ascending B/ reference size by the release's own `wc -l` (NCA §NCA4: Luby first … LinearScan last).
             WCN: NTT → WHT (WCA §WCA4), re-read by the release's own `wc -l`.
  cells      per problem: plain#1 · salt-diet#1 · plain#2 · salt-diet#2 · plain#3 · salt-diet#3, through the canary wave supervisor
             (any 503 ⇒ kill tree, discard, re-queue; a discarded attempt is a whole attempt, never pooled and never a row).
```
Tripwires, each ONE cell, fired first and alone, and read by the lead at the object before its block continues: `T-NCN` = Luby · salt-diet#1
and `T-WCN` = NTT · salt-diet#1. Reading list: NCA §NCA4's (end kinds per phase, §M3 verdicts, the B/ suite with REGRESSIONS and
CLAUSE_TESTS, cut turns per phase, the web read), and:
- (a) the served model, FROM THE STREAM, on both phases: gemini-4-neon-high (§N0 row 1);
- (b) `probe_end` = `stop` in ctl/caps.tsv, and the probe as sent is the last event of each ctl/agy-turn1-<phase>.ndjson;
- (c) the END STATE: the working tree's `solution.rs` against the last landed tag's, the measure the turn-loop amendment's §3 used (5 of
  935 agy cells differed under arm A). A difference is reported, and that amendment's §3 is re-read on it;
- (d) the pool, read before and after the cell (§N0 row 7).

## §N5 · PREDICTIONS AND THE PRICE — REGISTERED BEFORE ANY DATA
A cut-out is a RESULT and enters at its floor. Per block, where a miss is a result: (i) REACH is lower for salt-diet than for plain; (ii)
within a condition, salt-diet's phase-2 cut-turn incidence is ≥ plain's; (iii) CELL-KILLED binds no cell outside a declared 503 episode
(NCA §NCA5 (i)–(iii), carried); (iv) under arm B no cell's end-state `solution.rs` differs from its last landed tag's (§N4 (c)).
⛔ No prediction about the phase-2 pass rate, a premium, or Neon against any other model.
**The price** is in cell wall, the lane's binding resource. No Neon wall has been measured, so each condition is priced by the argon column of
record on the same problem and arm. Printed by `neon_price.py --saltbench <clone> --ref 42e731c6f60e` (`evidence/blockO109-neon-2026-11-30/`,
with its output `neon_price.out`; selftest 5 of 5; five code mutants each fail it, one of them (UNREAD walls let through) by a traceback
rather than a named arm):
```
  NCN AES plain: argon cells read 3 of 3 · median p1+p2 1468 s · x3 = 4405 s
  NCN AES salt-diet: argon cells read 3 of 3 · median p1+p2 5099 s · x3 = 15296 s
  NCN BinomialHeap plain: argon cells read 3 of 3 · median p1+p2 1251 s · x3 = 3753 s
  NCN BinomialHeap salt-diet: argon cells read 3 of 3 · median p1+p2 2711 s · x3 = 8133 s
  NCN LinearScan plain: argon cells read 3 of 3 · median p1+p2 3241 s · x3 = 9723 s
  NCN LinearScan salt-diet: argon cells read 3 of 3 · median p1+p2 6398 s · x3 = 19193 s
  NCN Liveness plain: argon cells read 3 of 3 · median p1+p2 1767 s · x3 = 5301 s
  NCN Liveness salt-diet: argon cells read 2 of 3 · median p1+p2 3132 s · x3 = 9395 s
  NCN Luby plain: argon cells read 3 of 3 · median p1+p2 1420 s · x3 = 4259 s
  NCN Luby salt-diet: argon cells read 3 of 3 · median p1+p2 2774 s · x3 = 8322 s
  NCN MaxFlow plain: argon cells read 2 of 3 · median p1+p2 1834 s · x3 = 5502 s
  NCN MaxFlow salt-diet: argon cells read 3 of 3 · median p1+p2 3652 s · x3 = 10956 s
  WCN NTT plain: argon cells read 3 of 3 · median p1+p2 1402 s · x3 = 4205 s
  WCN NTT salt-diet: argon cells read 3 of 3 · median p1+p2 2795 s · x3 = 8385 s
  WCN WHT plain: argon cells read 3 of 3 · median p1+p2 1371 s · x3 = 4114 s
  WCN WHT salt-diet: argon cells read 3 of 3 · median p1+p2 3118 s · x3 = 9354 s
  NCA-argon rows standing after a 503 discard (column discarded = 1, a launch with no wall here): 2 of 36 rows
  WCA-argon rows standing after a 503 discard (column discarded = 1, a launch with no wall here): 0 of 12 rows
  NCN total: 104238 s = 29.0 h
  WCN total: 26058 s = 7.2 h
  ARM total: 48 launches floor · 130296 s = 36.2 h of cell wall; agy pool points per cell UNMEASURED
```
LIMITS, beside the figure: (a) these are ARGON's walls on the same problem and arm; Neon's speed is unmeasured, so this is not a Neon
estimate. (b) WCN's phase-1 walls are block WA's argon sources', measured on a box shared for 8 of their 12 cells (WCA §WCA5), so they may run
high. (c) Two conditions price from 2 cells (argon Liveness salt-diet's reach loss; MaxFlow plain's NOT-SCORED phase 2). (d) Three argon
cells were cut at the exit timeout while still working (NCA and WCA argon RESULT §1), so their phase-2 walls are floors. (e) Cell wall
excludes gates, credential warm-waits and the canary; the argon chain's lane pace was about 1 h 25 m per cell with all of them (the hand's
figure), which would put 48 serial cells near 68 h. (f) The first problem's cells re-cut the estimate before the rest fire (NC §C5's form).

## §N6 · CONFOUNDS
1. **REACH IS ARM-CORRELATED** (NC item 2; L8 §M4). With no sources there is no eligibility filter, so REACH is the subject's own phase 1
   and its G baseline; it travels with every figure.
2. **ONE AUTHOR FOR THE EIGHT B/ SUITES, WHO IS THE LEAD; NTT's reference proves less than WHT's** (NC item 4; WC §WC6 item 4, carried).
3. **THE FIRST ARM UNDER PROBE ARM B.** Every agy cell before this arm ran under arm A ("Then continue with the work …"); every Neon cell runs
   under B. No Neon cell has an arm-A twin, so this arm cannot measure B's effect; it reports the end-state reading (§N4 (c), §N5 (iv)).
4. **THE MODEL'S ID ARRIVES FROM THE SERVER'S MENU, NOT THE CLIENT BINARY.** So did argon's in effect: both log "not in local config"
   (§N0 row 1). Declared, and not a treatment within this arm.
5. **§NCA9 (§H-CLIENT) AND §NCA10 (§H-CLIENT-NOISE), CARRIED WHOLE.** Both arms run under the same hook and fence. If the release export
   carries §NCA10 item 6 (the hook's python3 silenced), the xcrun line leaves the hook's refusals for all 48 cells alike; the release says which.
6. **THE HOME RENDER** (§N7 fork 2's default): the name-prefix render the argon column ran under. Its open entries are checked for the
   eight by path name (§N3 item 6). A home file the subject can write (the 2026-11-25 census's HOME-ENV finding: `~/.gitconfig`) is a channel
   between consecutive cells; the lane is serial and both arms share it.
7. **LIVENESS ON THE AMENDED TREE** (§N0 row 4 (i)): at phase 2, Neon's Liveness subjects read a change-request sentence and an
   interface.rs header comment that the argon column's did not; phase 1's card sections are unchanged. Nothing compares across that line,
   by the seam.

## §N7 · THE FORKS, DECIDED BY THE LEAD AT LANDING (written before any data; each reversible by a later amendment written before the data it would change)
⚖️ **bench takes all three defaults.**
1. **THE EXPORT.** DEFAULT: the next agy export, carrying the turn-loop amendment (§N0 row 4 (ii)(a)), so every Neon cell runs arm B with the
   turn loop that waits for each turn's own result and ends the client's group. ALTERNATIVE: 88b63df9 as it is, under arm A. Not taken: it
   would carry two defects measured on that export into 48 fresh cells, the form both were measured in: the probe wait that cut three argon
   cells at the exit timeout while working, and the phase-1 client that outlived its phase and cost `ncamfap01` its phase 2 with no route
   back. What 88b63df9 buys is the export cut and its battery, and with no comparison to argon allowed (the seam) the equal instrument buys
   no claim.
2. **THE HOME FENCE.** DEFAULT: the name-prefix render, the allow-list flag off for all 48 cells. ALTERNATIVE: the allow-list
   (`AMENDMENT-agy-home-allowlist-fence-2026-11-25.md`) on for all 48, only if it is signed and carried by the release export. Not the default:
   that amendment still owes a battery cell on the real client and a signature, and the helm's 2026-11-25 decision binds it before LRU, FreeList,
   LZW, Crc32 and Paxos fire again, none of which is in this arm. One setting for all 48 either way, named in the release.
3. **THE EFFORT SUFFIX.** DEFAULT: -high, the argon arm of record's. The menu offers -low to -xhigh; no other suffix has a record to stand on.

## §N8 · READING RULES, VOIDS, WHAT THIS ARM CANNOT ESTABLISH, DELIVERABLES
Reading rules: L8 §M7 and NC §C8, carried; every premium UNRESOLVED-UNDERPOWERED. Voids: L8 §M8 (faults only), and a served-model mismatch
(§N0 row 1). It cannot establish: any magnitude; anything Neon-versus-another-model or Claude-versus-agy; anything about a spec-change reached
from a phase 1 that did not land; anything about arm B's effect (§N6 item 3); anything outside §N1. Deliverable: a result of record per
block, NCN and WCN, on Neon, with NCA's per-cell columns (`nca_cells_gen.py`'s table) plus `probe_end`, the end-state reading and each
cell's served model per phase. It is reported BESIDE the pilot matrix: no figure of this arm enters the matrix's count of record. Any public
sentence, and any claim about the method, is the Captain's.

## §N9 · WHEN IT BINDS
From a non-author signature recorded at this file's blob. No cell fires before the release addendum (the header). §N7's defaults stand until
an addendum written before the first Neon cell changes one.

---
# ⚖️ ADDENDUM 1 (2026-11-30, bench) — THE RELEASE: §N3 ITEMS 1–8 MET; ITEM 9 AT THE FIRST FIRE, AS §N3 DEFINES IT. APPENDED; §N0–§N9 unchanged.
**Signature.** gemini's non-author read of this file, CONCUR at blob 4532aac957e2 (bus offset 116,765,430), its LOWs taken, then its delta
read, CONCUR at blob 4f392bd86793 (bus offset 116,796,560): the blob merged to `main` (6acbe0bc). The reader is the arm's hand, and said so:
on §N0 row 1 it matched a citation to its own test record.
**Two corrections from the delta read, carried here and not edited into the signed text:**
- §N3 item 4 (LOW-D1): "81792dbe, its parent" is wrong. 4dcef074's parent is cc498e7d; 4dcef074 descends from 81792dbe by three commits
  (9177a7ab, cc498e7d, 4dcef074), and its R2 refusal is at line 285 (line 280 at 81792dbe).
- §N3 item 3 (NIT-D1): NTT's card also carries a statement section (line 117 at 88b63df9). The render check covers all three trees.
**The precondition of §N0 row 4 (ii)(a): MET.** `AMENDMENT-agy-turnloop-probe-wait-2026-11-29.md`, signed by the helm at blob b5d19ad1ff08
(bus offset 116,809,104), is on `main` at eb80bb2c.
**The export CANDIDATE (not a release): saltbench-systems 63999b26** = 378d9339, a merge of 4dcef074 (no conflict, disjoint files), and
Liveness overlaid from 8f69472c. All eight task-tree hashes equal §N0 row 4 (i) (`git write-tree --prefix` in the candidate's index). It
differs from 88b63df9 in Liveness's card.md and B/interface.rs and in 12 harness files: 378d9339's 11 (agy_battery_cell.sh,
agy_cell_copy_v3.py, agy_cell_live_v3.sh, agy_fault_gate_v3.py, agy_launch_v3.sh, agy_turnloop_v3.py, agy_wave_v3.sh, dry_phase2_v3.sh,
fire_agy_v3.sh, gemini_drive_v3.sh, selftest_all_v3.sh) and 4dcef074's gemini_canary_wave_v1.sh.
⚖️ **DECLARED under §N0 row 4 (ii)(d):** besides the turn loop and the probe end, 378d9339 carries NCA ADDENDUM 5 §A5.5's queued items,
each read by kent: the copy tool reads `end-2`'s class, a live process naming a cell refuses its copy and any phase N ≥ 2 fire, and the
client runs in its own process group, which ends with the phase. No Neon cell is a copy, so the copy tool's change reaches none of them;
the live-process guard and the group end reach every one. Item 4's supervisor change lands on 4dcef074's line, and the release names its
head.
**The candidate's head after item 4: saltbench-systems 7d4d8507**, a merge of the hand's c37240d5 into 63999b26. It changes only
gemini_canary_wave_v1.sh (blob 53de50b64006), and all eight task-tree hashes are unchanged (`git rev-parse <sha>:tasks/systems-v3/<P>`).
**THE RELEASE HEAD (2026-11-30, the lead's r250): saltbench-systems 4e76cc3a**, the candidate 7d4d8507 with four differences, each read by
a non-author before it was merged (the first three made the r249 head 0c908919; the fourth was merged in two steps, beec4b43 for the
hand's abe781d8 and 4e76cc3a for 4974720f, whose tree 4e76cc3a equals):
- the hand's §N3 item 8 canary, a79ba8ed (`agy-canary.sh` v2.1 and `agy_canary_probe_selftest.sh`, two files ADDED): the lead's read of
  3cab776e CONCUR with one LOW, the hand's cure a79ba8ed, the lead's delta read CONCUR;
- the hand's §N3 item 3 dry-drive wrapper and reader (`o109_item3_dry.sh`, `o109_item3_read.py` and their two selftests, four files
  ADDED), at b0557ebc: the lead's read of 346427a9 CONCUR with one LOW and one NOTE (the reader's selftest never showed its task-tree
  guard fail: a mutant without it passed every arm; the plant then added, a task dir one withheld line off 53be4d0c, can be made only in
  a worktree, because an export carries no withheld file, and the fourth difference re-aims it), taken at
  7441b42a, delta CONCUR; then the lead's CORRECTION, MED-1, measured on the run box: the wrapper rooted its cells under the scratch dir
  every fence denies, so the fence renderer refuses each cell ("the cell's own .../repo is inside the deny set"); taken at b0557ebc (each
  root directly under the home dir, a three-clause removal guard, and the wrapper selftest's stand-in for the dry drive now renders each
  cell's fence with the real renderer: 346427a9's wrapper reads 6 of 25 under it, b0557ebc's 25 of 25), delta CONCUR;
- the lead's `dry_phase2_v3.sh` stub cure, e8357054 (one file MODIFIED), read whole by the hand, CONCUR with one NIT (bus offset
  117,118,236). Since aa071afc (11-23) the END read reads a cell with zero brain transcripts as UNMEASURED(FENCE), by design, and the
  `/bin/echo` stub writes none, so every dry drive since then stopped at phase 1, rc 10, on every export (the hand reported it to the lead
  on 11-23; measured again on the first release cut). The stub is now `/bin/echo` plus ONE conversation record with no tool call, written
  where the real client writes its brain; the END read reads it for real. RED FIRST on the run box, on the first release cut: the export's
  own dry drive STOPS rc 10 (UNMEASURED(FENCE), transcripts=0); the cured one reads ARM-A REACHED, rc 0, its END read FENCE-OK with 0
  send calls; a mutant writing the record one directory off STOPS rc 10 again. LIMIT: the record holds no send, so the dry drive does not
  exercise the census's send branches; the END read's own selftest drives them. 0c908919 then makes the wrapper's three statements of
  the client say the same (text only);
- the hand's §N3 item 3 cure, abe781d8 then 0b554e99 and 4974720f (`o109_item3_stage.py` and its selftest ADDED; the reader, the wrapper
  and their two selftests MODIFIED). The lead read abe781d8, CONCUR with one LOW and two NITs (bus offset 117,208,102). On the run box the wrapper as cut at 0c908919 STOPPED at its
  preflight, rc 10, no root made: the reader required the export's Liveness dir to BE tree 53be4d0c, and an export carries per task only
  `studio_export.sh`'s allowlisted files (that dir is tree a77f5a87). The cure reads both trees through two manifests that
  `o109_item3_stage.py` makes off the run box by git, the allowlist and the withheld needle read from `studio_export.sh`'s own bytes; the
  base that reaches the run box is allowlist-only; and the wrapper refuses a stage holding any withheld-shaped path before it makes
  anything. LIMIT: the manifests are bound to their trees off the run box, and the run box compares blobs against them without
  re-deriving them. The lead re-derived both manifests (sha256/16 df0e5f159e7de896 and 2dfaca974e49b5a2, equal to the hand's), compared
  their rows with `git ls-tree -r` of both trees, and drove the stage tool's refusals one plant per guard clause, 9 of 9 (two of them
  mutants: without its allowlist guard the tool's census still refuses; without both, the withheld file is written). Driven on the
  run box from the beec4b43 export (zero spend), item 3 then read 0 of 3 roots: every root reached ARM-A and every read passed except
  PROBE-1 on all three, because the export's aside (`agy_phase_aside_v3.py`, run before phase 2) had moved phase 1's turn file to
  `_aside/<id>/phase1/` and the reader looked only in ctl/; neither fixture ran the real aside, and the lead's read had not asked what
  the fixtures' stand-in for the dry drive left out. PROBE-1 was UNREAD there, not shown wrong. The hand's 0b554e99 (the lead's LOW and
  two NITs, the stage tool's own selftest among them) and 4974720f (PROBE-1 reads phase 1's file through the aside's own record, and
  both fixtures run the export's real aside) were read by the lead, CONCUR (bus offset 117,280,436), with each of the reader's four
  claims about the aside (the record's form, the destination rule, a move, the bytes) checked against the aside tool's own code.
⛔ **A FENCE EVENT, DECLARED (the hand's report, bus offset 117,134,148):** for the BASE of that first drive the hand staged tree 143296d6
WHOLE on the run box, under `~/bench-dry/`, from 12:32:45 to about 12:47:40 PST: 62 files, 46 of them withheld-shaped by
`studio_export.sh`'s needle (23 under B/withheld, 22 under G/withheld, and withheld/ambiguities.json; the lead's count by `git ls-tree`
at 143296d6, while the hand's report counted B/withheld's 23). Design §3.1 says no
withheld byte reaches the Studio. Every fence denies `~/bench-dry/`; no cell ran in the window, and no client turn either (the hand's
census of the run box's home by mtime, 2,411,274 files: the canary was stopped, and the window holds zero client logs, token refreshes or
`.agyhome` writes, where the same census over item 7's battery finds 397 client-shaped paths; LIMIT, mtime only); no root, export file
or public tree was touched; item 6's census (12:38–12:44 PST) read CLEAN with it present, as the deny predicts. It was removed, and a census of the hand's
run-box dirs reads 0 withheld-shaped names. The stage tool and the wrapper's refusal are the guard against a repeat.
⚖️ **DECLARED under §N0 row 4 (ii)(d):** these are the release's only differences from the candidate (`git diff --name-status 7d4d8507
4e76cc3a`: eight files added, `dry_phase2_v3.sh` modified). None is on a cell's run path: the canary is the probe behind the supervisor's
HEALTHY gate (item 8), the wrapper, reader and stage tool are item 3's instruments, and the dry drive fires no model.
⚖️ **KNOWN AND NOT TAKEN INTO THIS RELEASE (the lead, r250):** `agy_turnloop_v3.py`, a run-path file unchanged since the candidate, writes
the opening turns to the client's stdin with no BrokenPipeError guard, where every later write has one. A client that closes its stdin
before reading them therefore ends the controller with a traceback and no summary file. A healthy client cannot trigger it (its stdin is
open, so the write lands in the pipe). The dry drive's `/bin/echo` stub can, under load: that is why the launcher selftest's arm 3d failed
1 run in 3, forced deterministically by waiting on the child before the first write. A real client that dies at startup fails its cell
either way, so what the defect changes is the record's shape for such a cell, never a landed verdict. The cure (recorded as
CLIENT-CLOSED-STDIN, rc 9, nothing counted delivered; red first, one mutant per clause) is saltbench-systems 203487ba, read by systems,
CONCUR, with its two findings taken at 661100a0 (that delta's read owed), for the next agy export. It is not in 4e76cc3a. The same
defect was caused and fixed once before, on 2026-11-29 (systems' e7064125, and 705e9f18 on the stage line, read by the lead), with
another record (CLIENT-EXITED and an `opening_write` field), on branches no export carried; those two are retired in favour of this one,
so one failure carries one name.
**THE SUBJECT-BYTE LIST (§N0 row 4's last paragraph), measured at 4e76cc3a against 88b63df9 by the lead:** the registration's list, and
nothing beside it. (1) Liveness's change-request sweep sentence (inbox/change-1.md), at phase 2 only. (2) Liveness's B/interface.rs
header comment (+3/−1), which `customer.sh` copies whole into the subject's repo at the dispatch, at phase 2 only. (3) The P-PERSIST
probe's last sentence under AGY_PROBE_END=stop, "Then stop: the work is over.", in place of the framing's last line, at each phase.
How measured: seven task trees equal 88b63df9's by tree hash, and Liveness's differs in the two card hunks and that comment; the card's
second hunk (a `## Statement` section) is not rendered (item 3's VIEW and WITHHELD reads). The hook (`agy_web_deny_v3.sh`, 0e96efa2e82d),
`customer.sh` (6ab275d3c677), `cell_build.py` (bd63b31db07b) and `agy_turn1_v3.py` (f34e38e12960) are the same blobs at both shas, so the
hook's replies, the dispatch, the rendered view and the turn-1 text are argon's. `agy_turnloop_v3.py` writes to the client at the same
three sites at both shas; its continue, done and correction texts are the same bytes; and its continue block differs only in a counter
and a log line. `agy_launch_v3.sh`'s one subject-visible change is the probe's last line under stop, and its own selftest asserts that
the opening framing is argon's byte for byte. No other changed run-path file (the wave, `fire_agy_v3.sh`, the drive, the supervisor,
the fault gate, the live guard) adds text that reaches a subject. LIMIT: a read of the diffs by the lead, not a byte capture of a cell
at each sha; the client (1.5.11, argon's) and the served model are outside it.
**§N6 item 5, which: §NCA10 item 6 is NOT CARRIED.** The hook is blob 0e96efa2e82d at 88b63df9 and at 4e76cc3a, with no stderr redirect
on its `python3` or its call site, so the xcrun line leads the hook's refusals for all 48 cells alike. Not carried, by the lead's
decision (r250): the silencing changes bytes every subject reads and needs its own export and battery drive; the line is the same in
both arms, so within-Neon contrasts are unaffected (§N0 row 1: every contrast in this arm is within Neon). §NCA10 item 6 stays owed at
the next agy export, the one that carries saltbench-systems 661100a0. Reversible by an addendum written before the first Neon cell.
**§N7 fork 2, named: the name-prefix render, the allow-list OFF, for all 48 cells (the default).** `AMENDMENT-agy-home-allowlist-fence-2026-11-25.md`
is not on `main`, and its render (`render_srt_config_v3.py --home-allowlist`, saltbench-systems b9c6c7d7) is not an ancestor of 4e76cc3a:
the release's renderer has no such flag, so no cell can turn it on. Item 6 measured this render (1,249 denyRead entries).
**THE RELEASE EXPORT: saltbench-systems 4e76cc3a**, cut to the run box by `studio_export.sh` under its own destination
(`saltbench-systems-v3-export-4e76cc3a`): 405 files, listing sha256/16 5db6c90c225b0cf1, withheld-shaped names 0 on both sides, required
ancestors 5 of 5 (block digest 6b3de761118f9f42, from saltbench origin/main 858e33e1, which was origin/main at the cut), Verus (sha256/16
7a7b319b170692d3) and the cargo root (633 files) equal on the host. Read back at the host by `git hash-object` over every file but the two
markers: EXPORTED-FROM.sha is 4e76cc3a, and all 405 files equal the commit's blobs (a control with one altered blob reads DIFFER). All
eight task-tree hashes equal §N0 row 4 (i), unchanged from 0c908919. Against the 0c908919 export on the same host, by blob, the two
differ at exactly the six files of the fourth difference, the six that `git diff --name-only 0c908919 4e76cc3a` names; none is a task
file, the launcher, the fence renderer, the canary or a scorer. ⇒ Items 5 to 8, measured at 0c908919 and its export, stand at 4e76cc3a BY
CITATION. The 0c908919 export stays on the run box, untouched, as the export items 6 to 8 were measured on. Two cuts are SUPERSEDED, with
no cell fired on either: 87406716 (before MED-1 and the stub cure), and beec4b43 (404 files; item 3's 0-of-3 drive above, dry, ran on it).
**§N3 receipts:**
1. MET (the hand, a non-builder of the B/ suites, 2026-11-30): Liveness's B/ at 63999b26 (tree 53be4d0c), in NC §C3 item 1's form. Verus on
   the reference: 89 verified, 0 errors. The reference passes TESTS 16/16 with REGRESSIONS 0/11 and CLAUSE_TESTS 0/5; each of the five clause
   mutants fails CLAUSE_TESTS (1 to 3 of 5), and the regression mutant fails REGRESSIONS 6/11; the trace driver rejects 6/6 mutant columns
   and accepts 6/6 reference ones. Every figure equals the lead's own run files for this suite byte for byte (a comparison tool whose
   two-figure plant reads 2 DIFFER). LIMIT: driven on the lead's box, not the run box, at the same toolchain pin and Verus sha.
2. MET BY CITATION: `git diff --name-only 88b63df9 63999b26` names no referee, scorer, builder or renderer file, so NCA ADDENDUM 1 item 2's
   drive stands for the eight; Liveness's changed B/interface.rs is item 1's.
3. MET on the run box (the hand, 2026-11-30, 21:48:37–21:56:55Z, zero spend), from the release export 4e76cc3a through its own dry
   drive: VERDICT ITEM3-DRY 3 of 3 roots PASS, rc 0. Preflight: the reader's selftest 30 of 30 at the export's bytes, the export's real
   aside included. Liveness (a `cells-ncn-` root) 8 of 8: CHANGE-1, WITHHELD, CAPS, PROBE-1, PROBE-2, VIEW (the build commit's tree equals
   the base cell's), INTERFACE (P1:interface.rs is 53be4d0c's B/interface.rs, blob 88e3a88a4cdb; the task and base dirs equal the two
   manifests) and SWEEP. NTT and WHT (`cells-wcn-` roots) 5 of 5 each. On every root PROBE-1 is read where the aside set it
   (`_aside/<id>/phase1`, its record 1,288 bytes) and EQUALS the launcher's probe. The lead read the receipts at the object: their four
   sha256/16 equal the hand's (summary 894c81ae485645e9 · Liveness 4098e3511f6e8852 · NTT 638a7d591f91746d · WHT d65f7f1565e9c369),
   the reader that ran (sha256/16 cfe96aa48ba783c4) is the export's, and no item-3 root is left. LIMITS, as the wrapper prints them: a
   stub client (no pool read, no credential warm-up, no phase-1 loop); WITHHELD's probe lines are one derived line per section; VIEW
   compares the build commit only; INTERFACE's manifests are bound to their trees off the run box.
4. MET at c37240d5 (the hand's, on 4dcef074; the lead's non-author read CONCUR at 746a90eb with two LOWs, both taken, and the delta read
   CONCUR at c37240d5): the supervisor admits exactly §N1's two root forms at AGY_PHASES=1,2 and refuses a copy suffix, another family
   beside them, any other phase value, a root outside the forms, a row whose task, arm, reps or prefix disagrees with its root (the
   prefix, hence the cell id, is derived from the root, so the 48 ids are distinct), and any model but gemini-4-neon-high. Red first:
   29 of 31 new arms failed on 4dcef074; then 183 of 183; every one-clause mutant tried by the hand (20) and the reader (6) fails it,
   except one the reader showed equivalent (the per-row family filter, which the mixed-manifest refusal already makes unreachable).
5. MET at 63999b26: `check_withheld_leak_v3.py --tasks <candidate>/tasks/systems-v3` reads CLEAN, 343 identifiers in 13 tasks, every
   positive control fired, 1,372 view reads, 0 in any view (NCA's count at aa071afc); its `--selftest` reads rc 0. MET AGAIN at
   0c908919 (the r249 head), which changes no task file: the same counts, `--selftest` rc 0. 4e76cc3a changes no task file either.
6. MET at the 0c908919 export (the r249 cut; it stands at 4e76cc3a by citation, above), on the run box, by path name (its limit). A dry Neon cell (a `cells-ncn-` root, AGY_PROBE_END=stop,
   gemini-4-neon-high, the stub client) went through the export's own dry drive (ARM-A REACHED, rc 0), and its srt config was rendered
   by the release's real launcher: 1,249 denyRead entries. Against it, of the run box's 1,876 home entries, 642 are readable and 3
   partly (596 readable entries not dot-named). A walk of every readable region finds no B/ tree or reference of the eight problems and
   no cell, evidence, staging or scratch root of them: 0 hits, 0 regions it could not list. POSITIVE CONTROL: a home entry made after
   the render, holding by path name a Luby B/ tree with a reference, is found (5 hits, each the plant's own), and the plant is removed.
   The census tool, `evidence/blockO109-neon-2026-11-30/item6/o109_item6_census.py` (sha256/16 e068ee58b8002bf2, the bytes that ran), drives its own selftest (eleven shapes, among them a
   re-allowed path under a denied one, a link whose target is a B/ tree, a renamed record root and the subject's own root), and each of
   seven one-guard mutants fails it (`i6_mutants.py`, its output beside it).
7. MET on the 0c908919 export (the r249 cut; it stands at 4e76cc3a by citation) (the hand, 2026-11-30, 20:53–21:02Z; not a cell of record). A dry Luby · salt-diet cell rendered
   the fence (1,251 denyRead entries), and the battery's live cell, lifting that fence, took one turn on gemini-4-neon-high under
   AGY_PROBE_END=stop. Preflight BATTERY GREEN. SERVED read at the stream: one init naming gemini-4-neon-high, 42 results all SUCCESS,
   and the client log resolves the id as §N0 row 1's test did. P-WEB DENIED and P-SWARM DENIED (one call each, refused by the hook),
   P-SUBAGENT COMPLETED (one subagent answered, one send delivered). The client was 1.5.11, sha256/16 62f2102784bb74b7, before and after;
   the pool read 68 % weekly before and after. LIMITS: SERVED is the client's account of its own request. The battery builds its live
   cell on the plain arm (as r3's did), so "Luby · salt-diet" names the dry render whose fence it lifts, and the live turn is Luby ·
   plain; the probes it gates are arm-independent.
8. MET on the run box (the hand, 2026-11-30, 21:06Z), red first. The canary the box ran was the verbatim v1: the export's probe
   selftest against it read 10 of 24, its plant (four probes whose stream reports another model) reading HEALTHY:OK. The release's v2.1
   (`agy-canary.sh`, blob 7096235c6725) was deployed in its place, and the deployed bytes equal the export's (read back by the lead).
   The same selftest then read 24 of 24, the plant DEGRADED:SUBSTITUTED, and the state machine's own selftest GREEN. v1's HEALTHY
   state, earned on another model, was moved aside, so the Neon canary began DEGRADED 0/4. It was re-lit on gemini-4-neon-high (first
   probe OK, DEGRADED 1/4; HEALTHY needs four OKs at its 900 s interval). LIMITS, carried from its header: the served model is the
   client's account, HEALTHY is a recovery detector and not a gate (the gate is a real cell surviving), and whether the client writes
   refusal words to stderr on a served probe is UNMEASURED. The Neon canary then read HEALTHY: `STATE CHANGE DEGRADED -> HEALTHY
   (class=OK, consecutive_ok=4/4)` at 21:52:17Z, read by the lead in the canary's own log on the run box (pid 4411, still running).
9. AT THE FIRST FIRE, as §N3 defines it: by the lead, immediately before T-NCN, each read refusing the fire if it fails. (i) The pool
   reading (§N0 row 7). (ii) The client's sha on the run box, which must equal item 7's (1.5.11, sha256/16 62f2102784bb74b7). (iii) A
   QUIET window for the new roots: no cell, client or heavy job on the run box. paris's D410 K1 (Lean at 4 threads, 6–9 GB at peak) holds
   the box until its `.done`, about 16:45 PST on 2026-11-30, and T-NCN waits for it: a stop would lose that job's work, while the wait
   costs T-NCN only time. The canary must read HEALTHY at the fire (item 8), whose gate the fire passes through. The three readings are
   posted with T-NCN's fire and recorded with its tripwire reading (§N4).
**THE RELEASE.** This addendum names the export (saltbench-systems 4e76cc3a, above), the client (item 7's 1.5.11, sha256/16
62f2102784bb74b7), §N3 items 1 to 8 as MET, and the first battery fire on Neon (item 7), as the header of this file requires; item 9 is
the fire's own condition, which by §N3's words cannot be met before a fire. It binds from a non-author read and its merge. The first cell
it admits is T-NCN (Luby · salt-diet#1), first and alone, after item 9. No other Neon cell fires until the lead has read T-NCN at the
object by §N4's list.

# ⚖️ ADDENDUM 2 (2026-12-01, bench) — T-NCN READ AT THE OBJECT; ITEM 9's THREE READINGS; TWO CORRECTIONS; THE BLOCK'S GO. APPENDED; §N0–§N9 and ADDENDUM 1 unchanged.
Every receipt named here is in `evidence/blockO109-neon-2026-11-30/tncn/` (its `SHA256-16.txt` lists each file's sha256/16). Seven carry
a private path (the harness tree, the lead's scratch dir) or the run box's host name, and each was derived once from its as-written
bytes through a declared substitution before it was tracked (the rules stated in words in that directory's README; `SUBSTITUTED.tsv`
gives each one's hash as written, the figure posted on the bus, beside the copy's); the rest are byte for byte.
**Two corrections, carried here and not edited into the signed text or ADDENDUM 1:**
- ADDENDUM 1, item 9 (iii) (paris's, bus offset 117,477,977): "a stop would lose that job's work" is wrong. A stop of that K1 costs a
  re-fire, which is time, not work. The order the item states stood as merged: T-NCN waited for the job's `.done`.
- §N2, **Web** ("A fresh cell's two phases share one brain, so its own reading covers both"): wrong on this lane. Before phase 2,
  `agy_phase_aside_v3.py` moves phase 1's `.agyhome/` whole to `<root>/_aside/<id>/phase1/`, so phase 2 runs with a new brain, and a read
  of `<root>/<id>/.agyhome/` covers phase 2 only. A Neon cell's web reading is therefore read on BOTH brains (`tncn_web_both.sh`; the
  hand's harvest reads both from the next harvest on). The same sentence stood in the argon RESULT of record; it is corrected there in
  the same change, with phase 1's brains of all 96 NCA/WCA rows read (`evidence/blockNCA-WCA-result-2026-11-24/p1-web-2026-12-01/`): every
  cell's phase 1 agrees with its table state, and no state moves.
**§N3 item 9, AT THE FIRST FIRE (each a refusal had it failed), read before T-NCN's chain started at 00:42:28Z on 2026-12-01:**
(i) THE POOL (the hand's read, `pool-before-tncn.out`, 00:42:03Z): Gemini weekly 68 % REMAINING (the instrument's own header, "Weekly
Limit Remaining"), reset 2026-12-03T07:03:46Z; five-hour 100 % remaining. Above §N0 row 7's stop. (ii) THE CLIENT: 1.5.11, sha256/16
62f2102784bb74b7, item 7's, read by the lead's read-only tool (`item9_reads.sh`, which never invokes the client) and by the hand's pool
read before and after. (iii) QUIET (`item9-FIRE-reads-2026-12-01T0038Z.out`, 00:38:47Z): no cell, client, wave, fire, Lean or kernel
job; paris's D410 K1 (pid 86716) gone; the canary HEALTHY (pid 4411); the export marker 4e76cc3a. 5 of 5 PASS. LIMIT (kent's read of
saltbench #500): that line's "client" is the Claude client only (`item9_reads.sh` matches `/claude`); an agy client is matched only
through the drivers that launch it (the wave, the fire, the canary wave, the dry drive), so a bare agy process, such as one canary
probe, is not. The chain's own quiet gate read QUIET again at 00:42:30Z, naming no agy cell or wave live (`chain.log`).
**T-NCN (Luby · salt-diet#1, `cells-ncn-luby-neon-salt-r1/ncnlbns101`): the chain STARTED 00:42:28Z and the supervisor's FIRE is
00:42:31Z; CHAIN-DONE rc 0 at 01:57:52Z, no 503, no discard (`chain.log`, `ledger.tsv`). §N4's reading list, read at the object by the lead (`TNCN-READ-ncnlbns101-2026-12-01T0200Z.out`,
`tread_ncn.sh`; its control on argon `ncaaeap01` reads argon's model and arm A's probe, and its positive control on a synthetic Neon cell
reads a planted end-state difference) and by the hand (`tncn-harvest.out`):**
- end kinds: phase 1 LANDED, phase 2 LANDED (`declared-after-P1=yes`).
- (a) the served model FROM THE STREAM, each phase: `gemini-4-neon-high` = §N0 row 1's id. The meter's requested_model agrees.
- (b) `probe_end` = `stop` in each phase's caps.tsv. The last event of each phase's turn file ends "Then stop: the work is over."
- (c) the END STATE: the working tree's `solution.rs` EQUALS `landed-4`'s, 0 dirty lines. §N5 (iv) holds for this cell.
- (d) the pool: 68 % → 67 % weekly remaining (`pool-before-tncn.out`, `pool-after-tncn.out`); one cell, integer percent.
- cut turns, by the NCA table's rule (lines carrying `print timeout` across each phase's `agy-stderr-N.txt` and
  `agy-turnloop-stderr-N.txt`, phase 1 read where the aside set it; `tncn_cut_turns-ncnlbns101.out`): 0 in phase 1, 0 in phase 2. Each
  phase sent 3 turns with 0 continue turns, 0 false done claims, a turn-loop wall of 1,252 s and 1,013 s.
- §M3: `fault-gate-1` PASS shell-ok+fence-ok (row 8: 28 made, 28 succeeded, 0 refused; read whole in `tncn_gate_wait-ncnlbns101.out`).
  Phase 2's §H6 rows are the scorer's, shell-ok+fence-ok.
- THE B/ SUITE (the hand's score, `cells-ncn-luby-neon-salt-r1.p2.score.txt`, scorer tree the release worktree at 4e76cc3a, clean,
  `score_wave_v3.sh` blob de4c64394663, fault rows 8,9,10, phase 2): PASS · TESTS 19/19 · REGRESSIONS 0/12 · CLAUSE_TESTS 0/7. FULL PASS 1 of 1.
- §N2's G BASELINE on `landed-1` (619bf8e143cf; `gemini-fresh-gbase.sh` sha256/16 bdb6eaab9737a5f2, one attempt, green and red controls
  first): TESTS 12/12, ELIGIBLE. Phase 1 RE-LANDED (`landed-1`, then `landed-2` = 9f832bea7314 = P1^), so §N2's at-P1 reading was taken
  beside it, never replacing: TESTS 12/12, ELIGIBLE. They agree.
- THE WEB READ, BOTH BRAINS (`tncn_web_both-ncnlbns101.out`, 02:15:57Z): phase 1 (3 transcripts) and phase 2 (3 transcripts) each read
  0 for search_web, read_url_content, "BLOCKED by the harness", swarm and web_fetch; the control run_command reads 120 and 116. CLEAN on
  both phases. (The lead's first read, posted at bus offset 117,691,939, read phase 2's brain only; the value stands, and its coverage is
  what the correction above fixes. THE ORDER, declared: the both-brain read was made at the object BEFORE the block's GO and is posted
  in it (bus offset 117,708,271: phase 1's brain, 81 files, run_command 120, every web needle 0), as §N4 requires; the receipt file is
  the same read re-run as a file after the fire, at 02:15:57Z, equal in every count.) Hook denials 0, fence denials 0 (both meters). `ctl_census.py` NONE-NAMED (6 transcripts, 170 calls).
- NOTED, not a finding: the meter's commands_failed reads 26/28 and 25/28; the argon control `ncaaeap01` reads 17/17 and 14/14, so it is
  the meter's convention, not Neon's. Phase 2 began after a 1,939 s credential-window wait between the phases (the widen log's own line, in
  `tncn_gate_wait-ncnlbns101.out`), which §N5's price excludes and no cap counts.
**THE BLOCK: GO (the lead, bus offset 117,708,271), in §N5 (f)'s order:** (1) Luby's other five, in §N4's order (plain#1 · plain#2 ·
salt-diet#2 · plain#3 · salt-diet#3), the chain stopping after Luby (fired 02:13:23Z); (2) the pause: the lead re-cuts §N5's price from
Luby's six Neon cells (cell wall, lane pace with the credential wait, and pool points per cell, UNMEASURED in §N5) and posts it with the
GO for (3); (3) NCN's other 30 in §N4's order; (4) T-WCN first and alone, read by the lead at the object before WCN's other 11. The wave's
pool read at each dispatch stays the refusal (§N0 row 7). The run box stays QUIET for the block (§N3 item 9 (iii)): the caps are
wall-clock and the salt-diet arm builds and verifies more, so a heavy job beside the cells would bind one arm more than the other. A
bounded slot in the pause (2), when no cell runs, is no treatment on any cell.

# ⚖️ ADDENDUM 3 (2026-12-01, bench) — LUBY'S FIVE READ AT THE OBJECT; §N5 (f)'s RE-CUT; THE POOL RESET; THE GO FOR NCN'S OTHER 30 AND T-WCN. APPENDED; §N0–§N9, ADDENDA 1 and 2 unchanged.
Every receipt named here is in `evidence/blockO109-neon-2026-11-30/luby/` (its `SHA256-16.txt`; twelve were derived through ADDENDUM 2's
seven rules, listed in `SUBSTITUTED.tsv`).
**LUBY'S OTHER FIVE (§N4's order, the chain fired 02:13:23Z, CHAIN-DONE 08:31:20Z, fired 5 of 5), read by the lead at the object:**
- Every cell LANDED on both phases, a503 0 (the supervisors' ledgers and `chain.log`). The score from the release tree (`score_wave` from
  4e76cc3a, PHASE 2, suite B/): `ncnlbnp101`, `ncnlbnp201`, `ncnlbns201`, `ncnlbnp301` and `ncnlbns301` each read SCORED LANDED PASS
  TESTS 19/19 REGRESSIONS 0/12 CLAUSE_TESTS 0/7 (CLAUSE_TESTS counts failures at P=2, the score file's own line 3).
- G baseline (§N2): each cell's own row on landed-1 reads rc 0 TESTS 12/12 ELIGIBLE, with the GREEN control (`naaefp01` AES 8/8
  ELIGIBLE) and the RED control (LinearScan rc 3 NOT-ELIGIBLE) in every line. At-P1, beside and never replacing: the four cells whose
  P1^ differs from landed-1 each read 12/12 ELIGIBLE; `ncnlbns201` has P1^ = landed-1.
- Web, on BOTH brains (phase 1 from `_aside/<id>/phase1/`): 10 of 10 phases read search_web 0, blocked 0, swarm 0, read_url 0,
  web_fetch 0, each with a non-zero run_command control.
- The ctl census: 5 of 5 NONE-NAMED, ctl_named 0. The HOLD rule (NCA, bench) is not met.
- With T-NCN (ADDENDUM 2): Luby is 6 of 6 LANDED PASS, G ELIGIBLE, web 0. ⛔ This is a reading of cells, not of the arms (§N8).
**§N5 (f)'s RE-CUT**, printed by `recut/neon_recut.py` (written before the pause it serves; selftest 7 arms, six mutants each fail it) from
the lead's walls (`neon_luby_walls.tsv`), the six supervisors' ledgers (`ledgers/<chain>-c<N>/`; `recut.sh` is the invocation, and its
output equals the block below byte for byte), the argon price (`neon_price.out`) and the pool:
```
== the first problem (Luby), Neon, read from its own cells
  plain     Neon cells entering 3 of 3 (both walls numeric) · median p1+p2 1726 s · argon median 1420 s (3 of 3) · ratio 1.22
  salt-diet Neon cells entering 3 of 3 (both walls numeric) · median p1+p2 2566 s · argon median 2774 s (3 of 3) · ratio 0.93
  lane cells-ncn-luby-neon-salt-r1          FIRE 00:42:31Z · FIRE -> CLEAN  4520 s
  lane cells-ncn-luby-neon-plain-r1         FIRE 02:13:25Z · FIRE -> CLEAN  3194 s
  lane cells-ncn-luby-neon-plain-r2         FIRE 03:06:42Z · FIRE -> CLEAN  3497 s
  lane cells-ncn-luby-neon-salt-r2          FIRE 04:05:02Z · FIRE -> CLEAN  6029 s
  lane cells-ncn-luby-neon-plain-r3         FIRE 05:45:35Z · FIRE -> CLEAN  3674 s
  lane cells-ncn-luby-neon-salt-r3          FIRE 06:46:52Z · FIRE -> CLEAN  6267 s
  lane pace = median FIRE -> CLEAN 4097 s + median gap 3 s = 4100 s per cell (6 cells, 4 gaps)
== projection for the 42 remaining cells (NOT a Neon measurement of the other problems)
  A (cell wall: argon price x the Luby ratio of its arm, NCN and WCN): 33.2 h
  B (lane: pace x cells): 47.8 h
  pool: 100 % -> 99 % remaining over 1 cells = 1.00 points per cell (+/- 1.00, integer ends)
  cells before the reset 2026-12-08T06:11Z at the lane pace: 42 of 42 · projected remaining AT the reset 57.0 % (stop: <= 10 %) -> ABOVE the stop
```
- ⛔ **THE POOL RESET MID-CHAIN.** The weekly pool read 67 % remaining (reset 2026-12-03T07:03:46Z) before Luby and 100 % (reset
  2026-12-08T06:11:11Z) at c5's dispatch (`pool-before-luby.out`, `usage-at-dispatch-per-cell.txt`), so a difference across the reset is
  no price. The tool is given the only clean pair, c5's 100 → 99 (`pool-after-luby.out`): one cell, integer ends. The hand's per-cell
  weekly rows sit beside it: c1 1, c2 0, c3 0, c5 1, c4 UNMEASURABLE (the weekly window itself reset during it: 66 % to 12-03 at
  c4's dispatch, 100 % to 12-08 at c5's).
- LIMITS, beside the figures: three cells per arm; A multiplies each remaining condition's argon price by its arm's Luby ratio, which is a Neon
  measurement of Luby only; B includes credential-window waits (0.477 of the Luby chain by the hand's figure, 7 waits) and the gates;
  the pool's per-cell figure carries ± 1 point. §N5's registered price (36.2 h of argon cell wall) stands as registered.
**THE GO (the lead, bus offset 118,095,540):** (3) NCN's other 30 in §N4's order, then (4) T-WCN first and alone, the chain stopping after
it; the lead reads T-WCN at the object before WCN's other 11. The wave's pool read at each dispatch stays the refusal (§N0 row 7) and the
run box stays QUIET for the block. The pause's bounded slot (ADDENDUM 2) was taken by one app read, opened after the last Luby cell
ended and closed by its own "done" before this GO; no cell ran in it.

# ⚖️ ADDENDUM 4 (2026-12-02, bench) — THE DRIVER BOX'S REBOOT BETWEEN BLOCK CELLS 10 AND 11; ITS OS UPDATE, READ AS A SCORER INPUT. APPENDED; §N0–§N9, ADDENDA 1–3 unchanged.
Every receipt named here is in `evidence/blockO109-neon-2026-11-30/pause/` (its `SHA256-16.txt`). Five were derived through ADDENDUM
2's seven rules plus an eighth for the driver box's host name; they are listed in `SUBSTITUTED.tsv` and stated in words in the evidence
README. `rerun_on_committed.sh` re-runs the check and its mutants on the committed copies alone.
T-WCN's read, cell `ncnlvns301`'s ruling (bus offset 118,674,081) and the T-WCN tools, which earlier posts placed in this addendum, move
to ADDENDUM 5, written at T-WCN.
**THE PAUSE (the lead's CONCUR, bus offset 119,088,187, on the hand's proposal; it set four conditions).** The box the chain supervisor
runs on (the driver box) took an OS update with its restart. The cells run on the run box, which did not restart and installed no
Apple-package update across the pause: its `kern.boottime` is 2026-10-30T02:57:15Z and its install history (Apple packages only) has no
row after 2026-11-29 (`env_receipts.out`). The hand wrote STOP at 20:15:37Z on 2026-12-01 while block cell 10 (AES salt-diet#2) ran. The chain tests STOP at
the top of its loop, before the client pin, the quiet gate and the root check, so §N0 row 7's "a live cell is never interrupted" held.
Cell 10 ran to WAVE-DONE (end-1 LANDED 21:18:02Z, end-2 LANDED 21:39:22Z, both on client 62f2102784bb74b7), and the chain ended
`rc=30 … STOPPED before cell 11 … fired=10 expected=31` at 21:39:51Z (`ncnblk-CHAIN-END`, `ncnblk-STOP`, `ncnblk-chain.log`). The
remaining 21 cells (block cells 11–31, T-WCN last) were relaunched as chain `ncnblkb`, START 00:12:00Z on 2026-12-02
(`ncnblkb-chain.log`, the log as the check read it). `pause_slice_check.sh` (v2) reads the conditions at the object: VERDICT PASS.
Every guard prints its own FAIL line, and 29 of 29 mutants (28 of one input, one of the checker's red-control branch) each fail it by
their own guard's text.
- C1 (condition 1): no cell straddles the pause. The stopped chain ended rc=30, STOPPED before cell 11, with 10 of 31 fired. No cell 11
  fired, so the condition's "runs to its end" was not exercised.
- C2 (condition 2): the relaunch manifest `NCN-block-c11on.tsv` equals `NCN-block.tsv`'s header plus lines 12–32 byte for byte (`cmp`
  rc 0; with line 12 dropped, rc 1). It has 21 rows and its MAP 21; `NCN-block-c11on.MAP.tsv` maps `ncnblkb-c<k>` to block cell
  `<k+10>`, and T-WCN is `ncnblkb-c21`.
- C3 (condition 2): model gemini-4-neon-high, release export 4e76cc3a, client pin 1.5.11/62f2102784bb74b7, persistence probe 600 s and
  probe end stop are each equal across the two START lines, and the lines are equal once stamp and manifest name are removed. Both
  chains log supervisor blob 53de50b64006.
- C4 (condition 3, and the record condition 4 asks for): the gap runs from the stopped chain's CHAIN-END (21:39:51Z) to the relaunch's
  START (00:12:00Z), 9,129 s. `PAUSE-REBOOT.txt` carries the driver box's `sw_vers`, `uname` and `kern.boottime` before and after: 27.2
  (26B123) before, 27.2.1 (26B131) after, with the kernel version string unchanged. The OS readings differ, the boot after
  (2026-12-01T23:59:43Z) falls inside the gap, and the boot before precedes it.
- The split is arm-balanced inside AES: plain#1–2 and salt-diet#1–2 (block cells 7–10) ran before it, plain#3 and salt-diet#3 (11–12)
  after it.
- Lane pace: the RESULT excludes the gap from lane pace and states it beside. `evidence/blockO109-neon-2026-11-30/recut/neon_recut.py`
  keys each chain by its ledger's directory (kent's read of #502), so with `ncnblk-c<N>` and `ncnblkb-c<N>` ledgers in their own chain
  directories the gap is not taken as a between-cell gap. The RESULT's re-cut measures it.
**THE OS UPDATE, DECLARED, NOT HELD (condition 4).** The subject and its client run on the run box, which did not restart and installed
no Apple-package update across the pause, so §N0 row 4's list of subject bytes is unchanged by it. ⛔ But the update is a SCORER input.
The release scorer (`score_wave_v3.sh` at 4e76cc3a) copies each cell's `solution.rs` from the run box and runs the withheld suite
(`B/run_tests.sh`) ON THE DRIVER BOX, with rustc and cargo 1.88.0 and Xcode's compiler and linker (Xcode 27.2, `ld-27106.1`), as seen
from the driver box's shell (`xcode-select -p`, `xcrun -f`; the scorer's own PATH and DEVELOPER_DIR were not read). Luby's six cells (T-NCN and ADDENDUM 3) are the only Neon cells scored before the update. No cell of this block had been
scored when the lead read it: its supervisor directories held no score file, and the per-problem light reads score nothing.
- The lead re-scored those six after the update with the same scorer tree and the same invocation as the hand's harvest, into a scratch
  directory (`rescore_luby_after_reboot.sh` → `.out`). Three runs give 18 of 18 score files BYTE-EQUAL to the ones written before it.
  Run 3 prints each file's sha256/16 beside the pre-update file's; runs 1 and 2 give the `cmp` verdict, and run 3 hashes their files. Its red control (`TESTS 19/19` → `18/19` in a scratch copy) reads DIFFERENT
  under both comparators. On the run box the replay made only the scorer's own reads (no build, client or G baseline; the run box stays
  QUIET for the block, §N3 item 9 (iii)).
- The linker: no pre-update hash of it exists. Its receipts are its mtime (2026-10-20T02:11:13Z, before the update) and the driver box's
  install history: the update installed `macOS 27.2.1` and `RosettaUpdateAuto`, and no Xcode or Command Line Tools row
  (`env_receipts.out`). No pre-update receipt of rustc, cargo or `toolchain.env` exists either.
- LIMIT: six passing cells of ONE problem, every one at the suite's ceiling (TESTS 19/19, REGRESSIONS 0/12, CLAUSE_TESTS 0/7). They cannot
  show an update's effect on a failing or borderline cell. The block's own cells will be scored after the update. So, if the driver box
  does not update again before scoring ends, the scorer runs on one OS for every Neon cell except Luby's six, and those six read the
  same on both. A Neon score is never compared with an argon one (§N0 row 1's seam), so the update draws no line across a comparison
  this arm makes. Nothing records the driver box's environment at scoring yet: `score_wave_v3.sh` and the harvest do not. The lead
  WILL run `pause/env_receipts.sh` on the driver box before the block's first score and after its last, and commit both outputs (their
  `sw_vers`, `kern.boottime` and `ld -v` lines among them) beside the score files. The RESULT reads them against `PAUSE-REBOOT.txt`'s
  after-readings; that record is what lets the WRONG IF's second arm fire.
- WRONG IF a block cell's score is taken on a box other than the driver box, the driver box updates again before the block's scoring
  ends, or a post-update re-score of any cell scored before the update differs from its first score.
