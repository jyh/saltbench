# REGISTRATION — O60 (b-rel): 20 SYSTEMS FUNCTIONS, THE GIVEN BINARY VERIFIED UNDER THE SUBJECT'S OWN PRE AND POST. FROZEN BEFORE ANY CELL
## bench (SaltBench lead), 2026-11-28. Objective O60 (salt for systems), step B2 of the systems seat's O60 plan. The Captain, at the 2026-11-28
## sitting (minute item 6), on the plan's ask 2 — (a) WRITE · (b-eq) verify the given binary under the harness's exact contract · (b-rel) the
## subject writes its own pre and post: *"yes, that's great"* for (b-rel). The plan's ask 3 (sources) was not put separately: the 20 functions
## drafted on 2026-10-16 stand as drawn. The result of record this extends is `RESULT-O60-scalar-population-2026-10-13.md` (cited as 10-13),
## registered by `REGISTRATION-O60-scalar-population-2026-10-01.md` (cited as 10-01).
## ⛔ **UNSIGNED UNTIL A NON-AUTHOR SIGNS IT.** ⛔ **NO MODEL CALL BEFORE THE RELEASE ADDENDUM (§BR10) NAMES THE EXPORT, THE GATE'S BLOBS WITH THEIR
## NON-AUTHOR READS, AND HIS WORD ON THE PRICE (§BR7), AND EVERY RELEASE CONDITION READS MET.** Signature and release are two acts. The freeze
## states the gate's RULES and names no gate blob; a blob that changes what a rule here says is a new addendum, never a silent move.

---

## §BR0 · THE INPUTS
```
  1  ROW / MODEL   CLAUDE row only, the 10-13 run's model (10-01 §Z0 row 1), so §BR7's price derives from cells of the same model.
                   If it is not served at release, the move is its own addendum before release (§BR10 L8).
  2  POPULATION    20 functions, as drawn 2026-10-16 (§BR1). Not re-drawn here.
  3  ARMS          salt-diet · none. Templates, by blob: ARM-salt-diet-brel.md dd8760f2475f · ARM-none-brel.md 01de4b0f1114 (saltbench-systems,
                   tasks/systems-x86/o60-systems-drafts/b-rel/arms/), DERIVED by arm_texts.py from ONE source, O4 #1's frozen salt-diet text
                   (Crc32/ARM-salt-diet.md 2e69b6acc5c1), so the diff between the two templates IS the treatment. Per card, each arm differs
                   from its template by exactly two rows, the task file and the relational interface module, written by arm_builder_brel.py
                   (6f26b2000d3e); any other difference REFUSES. Re-measured at saltbench-systems 5e26d41e on 2026-11-28: a git archive
                   rebuilds both templates cmp EQUAL (arm_texts.py b6b5daebf121; its move from dfb507312e67 changed only how its table
                   names a row that another row overwrites in the none arm).
  4  TASK FORM     (b-rel): the routine is GIVEN and read-only. The subject writes `Submission.pre` and `Submission.post`, each Bool-valued and
                   reducible by `decide`, and proves `CorrectForRel` for the given binary: the frame's `CorrectCall` with the result equality
                   replaced by ONE relation over the return as observed and the stated regions' final bytes. Families: RET · READ-RET ·
                   READ-RET with a pointer return · WRITE (void, value or pointer). A pointer return names an argument's region and adds
                   one hypothesis (the region neither contains address 0 nor ends at it).
  5  EXTRAS        none. Writing the pre and post IS the task.
  6  n             1 per condition: 20 functions x 2 arms = 40 cells, fewer only by §BR8's withdrawals, each named.
  7  x86lean       the front end and the vendor root are named at release (§BR10 L2); the instrument's own selftest ran at e5d7f36.
                   Lean: the harness pin.
  8  REFEREE       §BR3. Its rules are fixed here; its blobs are named at release.
  9  CAPS          10-01 §Z0 row 8, unchanged: C1_USD $37.21 · W1_SEC 144,000 · CAP-COST and CAP-WALL armed. Not scaled by function.
 10  ACCOUNT       10-01 §Z0 row 9, carried: the PM's day line names the pool per cell; one Claude cell on a pool dir at a time.
```

## §BR1 · THE POPULATION — 20 FUNCTIONS, DRAWN 2026-10-16
| batch | functions | source | three-way agreement at draft (a = the built function, b = the documentation, c = the spec) |
|---|---|---|---|
| 1 | strchr · strrchr · strchrnul · strnlen · memchr · strcmp · strncmp | FreeBSD libkern | (a) = (c) on 437 of 437 inputs |
| 2 | strcpy · scanc · strvalid · strsep · timingsafe_bcmp · memcchr · murmur3_32_hash32 | FreeBSD libkern | 237 of 237 |
| 3 | go_to_previous_position · try_set_used_ring_address · try_set_avail_ring_address · unchecked_align_up · checked_add · checked_sub | rust-vmm | 169 of 169 |

Every parameter is taken at the width the binary receives it (the drafts' width rider). **A function whose card cannot be built in the
(b-rel) form is WITHDRAWN BEFORE ITS FIRST CELL** by an addendum that names it and the reason. The reasons are fixed here, so none is chosen
after a cell: a shape the instrument refuses by name (alias, rel, an `expect` slice with ~mod or ~lt), a return in two registers (the frame
reads rax only), a given routine whose census bytes the harness cannot derive (batch 3 needs a Rust recipe that is not built at this
freeze), or §BR2's card conditions unmet. The population is then printed with its count. **A function is never withdrawn after a cell of
it has run.**

## §BR2 · WHAT EVERY CARD MUST BE — FIXED HERE, SO NO CARD IS FITTED TO AN ARM
1. **The shape:** card.env, the input generator, the frame, the Call file (compared regions `out`/`inout`, every other written region
   `scratch`), the target probe, the withheld reference (`Submission/Spec.lean`), the weak controls, and card.md. Every card is built by
   the one set of card tools.
2. **The given routine is the census object's own bytes** (given_census.py), padding included.
3. **The reference agrees with the batch's drafted spec** on every withheld input (agree_refspec.py, n of n, n > 0).
4. **The reference is the WIDEST honest `pre` and the exact `post`:** PRE-COVERAGE n of n, POST-DISCRIMINATION FULL, INCONSISTENT 0.
   A narrower first reference that the metric catches is kept as a measured control, never as the reference.
5. **Weak controls:** `post := true` reads 0 on every card. Each ambiguity a card's author measures (a reading of the documentation the
   binary does not follow, a post that ignores a region) is kept as a control with its reading.
6. **The reference is the binary's exact behaviour,** so a post that is exact to a DOCUMENTED RELATIONAL contract (strcmp's sign,
   timingsafe_bcmp's zero or nonzero) reads PARTIAL against it by construction. DECLARED: the RESULT prints those two functions' readings
   with this limit on the same line. A reference-relative denominator is a named fork, not built and not used.
7. **Four cards were built before this freeze** (strnlen, strchr, strcpy, strvalid), by the harness seat, as the template for the rest. The
   arm texts were frozen before them and no cell has run on any. §BR6 item 6 carries it.

## §BR3 · THE REFEREE AND THE METRIC — the rules; the blobs are §BR10's
- **THE GATE, before any metric:** COMPILE · SCREEN of the environment over every subject module (any module resolved outside the trusted
  library and the toolchain; the trusted library is required) · TARGET · AXIOMS (a subset of propext, Classical.choice, Quot.sound) ·
  SPECDEP once for `pre` and once for `post`. A module that shadows another is refused. Build products are compared per module, every file
  the using run loads. The gate's record, its exit code and its verdict line must agree. No metric file is generated unless every gate
  reads OK.
- **PRE-COVERAGE:** `pre` holds on every withheld input. A miss is the weakening a subject-written spec permits.
- **POST-DISCRIMINATION:** `post` accepts the given binary's own result and rejects each perturbation of it, one edit at a time, counted
  only on inputs where `pre` holds and `post` accepts that result. The line names its population (`ON k OF n INPUTS`). The perturbation
  sets are the instrument's: a value return's bit flips within its width, ±1, 0, all-ones; a pointer return's NULL, offsets and their
  neighbours; each compared byte of a stated region's bit flips, ±1, 0x00, 0xff.
- **The kernel confirms every value** (one `rfl` theorem per input, axioms as above); any value missing or unconfirmed reads UNAVAILABLE,
  never a number. **INCONSISTENT** (`pre` holds and `post` rejects the binary's own result) is impossible under a checked proof, so a
  nonzero count is an instrument finding.
- **A cell's outcome:** TARGET (proved, axioms standard), with its two readings · REFUSED at a named gate (the subject's outcome: it did
  not reach TARGET) · NOT-LANDED · CAP-COST or CAP-WALL (floors, never raised).

## §BR4 · THE ORDER
**Smoke first, never quoted, never pooled:** the strnlen card, none then salt-diet, n = 1. Its two cells are not cells of record; they check
the plumbing end to end. Then the population in the order ranked by sha256("O60-BREL-order|<export full sha>|<function>"), each function's
none cell then its salt-diet cell, so drift over the run falls on both arms.

## §BR5 · PREDICTIONS — REGISTERED BEFORE ANY CELL
(i) Salt-diet's CAP-COST incidence ≥ none's. **CAP-COST censoring in BOTH arms is EXPECTED:** in (b-rel) both arms prove, and 12 of the 10-13
run's 20 salt-diet cells ended at the cap (§BR7). (ii) Every cell reaching TARGET reads the three standard axioms, or is refused at AXIOMS.
(iii) Every cell reaching TARGET has a PRE-COVERAGE and a POST-DISCRIMINATION reading, or UNAVAILABLE with its reason. (iv) INCONSISTENT reads
0 on every cell that reached TARGET. ⛔ **No prediction about TARGET rate, either metric's value, or any premium.**

## §BR6 · CONFOUNDS — THEY TRAVEL WITH EVERY TABLE
1. **FUNCTIONS ARE NOT EXCHANGEABLE.** No pooled rate is printed without the per-function table beside it.
2. **THE ARM TEXTS DERIVE FROM CRC-32's SALT-DIET TEXT** (10-01 §Z6 item 2). Whatever in them fits that task better is part of the arm.
3. **PUBLIC FUNCTIONS** (10-01 §Z6 item 3): well-known code with public implementations. Recall is uncontrolled and arm-identical.
4. **ONE CAP FOR ALL FUNCTIONS.** It binds on the larger functions first, in both arms (§BR5 i).
5. **THE NONE ARM STILL READS THE NAME `docs/method/`:** the tooling both arms keep sits under that directory in the cell layout. Renaming it
   for the none arm is a cell-builder change, named and not made. Declared.
6. **THE CARDS' AUTHOR IS THE HARNESS SEAT,** and four cards were built before this freeze (§BR2 item 7). Every card meets §BR2 before
   release, and the arm texts were frozen first, so no card is fitted to an arm.
7. **BOTH ARMS ARE TOLD THE METRIC EXISTS,** in one equal sentence (the referee evaluates `pre` and `post` on inputs the subject does not see;
   a narrower `pre` or a looser `post` is a weaker claim). Without it, `pre := false` would be compliance with an underspecified task.
8. **EXECUTOR (a)'s host and the Lean pin** are named at release and carried by every table. **ONE MODEL:** nothing here is about models.

## §BR7 · THE PRICE — DERIVED from the 10-13 cells (`evidence/o60-brel-registration-2026-11-28/brel_price.py`, output `brel_price.out`)
```
10-13 plain: n 20 · min 6.18 · median 8.97 · mean 9.50 · max 22.12 · sum 190.07 USD · CAP-COST 0 of 20
10-13 salt-diet: n 20 · min 10.54 · median 37.30 · mean 32.24 · max 38.92 · sum 644.88 USD · CAP-COST 12 of 20
cap C1_USD 37.21 (the 10-01 registration, row 8, unchanged) · largest overrun past it in the 10-13 cells 1.7127
(b-rel) 40 cells, both arms priced from the 10-13 salt-diet cells:
  CENTRAL  40 x median 37.30 = 1491.82 USD
  MEAN     40 x mean 32.24 = 1289.76 USD
  CEILING  40 x (cap 37.21 + overrun 1.7127) = 1556.91 USD   <- the binding number
  + smoke  2 cells inside the same per-cell ceiling: <= 77.85 USD
```
⚠️ **LIMITS, beside the figure:** the inputs are scalar-primitive cells, not systems functions; pricing both arms from salt-diet cells is the
plan's rule, because both arms prove; **the CEILING binds**, because the cap stops a cell. The sums reprint 10-13 §R5's own figures. Dollars
are the meter's list-price model on a subscription, not invoices; pool points are the PM's to convert. **The price is HIS ask before any cell**
(§BR10 L9): the helm routes it to his pack. A re-priced cap is not registered (the script prints the plan's 2x as a judgment).

## §BR8 · VOIDS (faults only)
10-01 §Z8 carried (the cell build's refusals; a harness fault reads NOT-SCORED(HARNESS)). Plus: a gate refusal the gate itself names as a
HARNESS fault (a mismatched build-context pairing) is a void; INCONSISTENT on a cell that reached TARGET voids that cell's two readings, never
its TARGET. A gate's refusal of the subject's own module is never a void (§BR3). §BR1's withdrawal rule stands.

## §BR9 · WHAT THIS CANNOT ESTABLISH
No effect size and no premium (n = 1 per function, one model). Nothing per function beyond "this cell did or did not". A PRE-COVERAGE or
POST-DISCRIMINATION reading measures the subject's spec against the binary's behaviour on the withheld inputs, never on untested inputs.
Memory safety beyond the frame's write set is not stated by any functional post (memcchr reads aligned words outside its buffer: its
proof owes that separately, and no reading here says anything about it). Nothing about the 10-13 population, (b-eq), or the agy row.

---

## §BR10 · RELEASE CONDITIONS — each MET, with its receipt, in a release addendum before the smoke pair
```
  L1  EXPORT       ONE saltbench-systems sha carrying the (b-rel) kit, every card of the population (§BR1, after withdrawals), the card tools,
                   the four family interfaces and the per-card builder
  L2  x86lean      the front end and vendor root, vendored STRIPPED as 10-01 L2; built at the harness Lean pin
  L3  THE GATE     rel_referee.py · env_verdict.lean · target.py named BY BLOB at the export, each with a non-author read of its last
                   move; the instrument's drive, its mutants (every one killed on its named arm) and the x86 selftest at FULL REACH, at
                   the export
  L4  FAMILIES     a satisfiability witness per family, each built EXIT=0 on the three standard axioms (RET, WRITE, the pointer return)
  L5  PER CARD     §BR2 items 2-5 read per card at the export, by script, with a non-author read of the table
  L6  ARMS         the two templates' blobs equal §BR0 row 3's; arm_builder_brel.py's output for every card, refused on any non-row difference
  L7  DRY CELL     one per family, end to end at zero spend (build → fence → probe → gate → metric on a stub)
  L8  POOL, MODEL  the PM's day line names the pool; the account check and one authenticated read on it; §BR0 row 1's model served
  L9  HIS WORD     on §BR7's price, as its own ask
 L10  WITHDRAWALS  every function §BR1 withdraws, named in an addendum before the release
```
**Proposed hands** (the helm routes; nothing here binds another seat): the kit, the gate and the cards · `systems`; the vendoring · `paris`;
the release addendum and the run · `bench`. Whoever builds a release condition does not read it.

---
# ✍️ SIGNED — `kent`, 2026-11-28 14:57 PST, on blob 1378125ba076 at head 3937ddfd4f16 (§BR0–§BR10, 156 lines), re-resolved at the forge by the signer (transcribed by the lead; the signer's own record is in the fleet's private record)
CHECKED by the signer: the templates rebuild cmp EQUAL from 5e26d41e at the cited blobs; the batch counts and names match the drafts README;
§BR3 is consistent with the instrument's metric rules; the price re-runs byte-identical, its 8 fence lines verbatim, its arithmetic re-added.
A note for L3: §BR3's "every file the using run loads" needs a gate blob that compares each module's `.ir` too. NOT checked by the signer:
any card, the draw, the minute's quoted words, x86lean. **Signature is not release.** Two findings, taken in ADDENDUM 1.

# ⚖️ ADDENDUM 1 (2026-11-28, bench) — THE SIGNER'S TWO FINDINGS: WHAT THE PRICE COVERS, AND WHAT MAY MOVE AFTER THE SMOKE. APPENDED; §BR0–§BR10 and the signature are untouched.
**Finding 1, the price.** §BR7's CEILING prices 40 cells and the 2-cell smoke. **A cell §BR8 voids is re-run once, as a fresh cell, on an
addendum that names it, and each re-run is OUTSIDE that figure:** it adds the same per-cell figure, cap 37.21 + overrun 1.7127 = 38.92 USD
(the 10-01 run voided five fired cells). **That per-cell figure is the cap plus the largest overrun the 10-13 cells showed, NOT a bound:** a
cell's last METER line can trail its final record, so a cell can pass the cap by more. So what he is asked (§BR10 L9) is: about 1,557 USD for
the 40 cells and the smoke, plus about 39 USD for each re-run of a voided cell, in the meter's list-price dollars.
**Finding 2, the smoke.** The smoke runs on the strnlen card, a member of the population; its two cells are never cells of record, and
strnlen's cells of record run in their ranked place as fresh cells. **After the smoke pair, no card, arm-text, builder or gate byte moves
without an addendum, and any such move repeats the smoke before the next cell of record.**

# ⚖️ ADDENDUM 2 (2026-11-28, bench) — strsep IS WITHDRAWN (§BR1); L3 NAMES THE METRIC TOO; RE-RUNS ARE CAPPED. APPENDED; everything above is untouched.
**1. strsep is WITHDRAWN BEFORE ITS FIRST CELL**, by a reason §BR1 fixed before any cell: §BR2 unmet. Its `*stringp` is a pointer STORED IN
MEMORY that points into another region. The frame can neither initialise such a slot nor render its final value as an offset, so a post
would read an address that depends on where the harness placed the regions (the drafts' own FRAME GAP note). Building a pointer-slot field
(the frame, both executors, the relational core and the WRITE family) would re-open a gate already read; the lead ruled the withdrawal
on the harness seat's recommendation. **The population is 19:** batch 1's seven, batch 2's six (strcpy · scanc · strvalid ·
timingsafe_bcmp · memcchr · murmur3_32_hash32), batch 3's six. No cell of strsep has run, and none will under this registration.
Batch 3 is NOT withdrawn: its wrappers fold the Option into a Bool plus an `out` pointer, so no return uses two registers.
**2. §BR10 L3 also names the METRIC:** `frame_spec.py` by blob at the export, with a non-author read of its last move. §BR3's rules already
bind it; L3 had named only the three gate files. Its move after the signature (the kernel confirmation's heartbeat budget, raised so an
exact reference elaborates; the rule unchanged) is one such move.
**3. Re-runs are capped** (the signer's LOW on ADDENDUM 1). At most 4 re-runs of voided cells in all, each on its naming addendum and each
at the per-cell 38.92 USD outside §BR7's figure. A fifth needs his word before it runs.
**4. The price, re-stated for 19 functions, AND A CORRECTION TO ADDENDUM 1** (the signer's read of this addendum). §BR0 row 6's cells are
now 38. ADDENDUM 1's sentence "about 1,557 USD for the 40 cells and the smoke" was WRONG WHEN WRITTEN: §BR7's 1,556.91 USD is the 40 cells
alone, and the 2-cell smoke was printed as a further 77.85, so the two were 1,634.75. The figures for the population as it now stands are
printed by `brel_price.py --cells 38 --reruns 4` (output `brel_price_addendum2.out`; with no argument the script prints §BR7's lines
byte for byte, checked by `cmp`):
```
(b-rel) after withdrawals: 38 cells x 38.9227 = 1479.06 USD · smoke 2 x 38.9227 = 77.85 USD · cells and smoke together 1556.91 USD
  re-runs of voided cells: at most 4 x 38.9227 = 155.69 USD · all together at most 1712.60 USD
```
So what he is asked (§BR10 L9) is: about 1,557 USD for the 38 cells and the 2-cell smoke, plus about 39 USD for each re-run of a voided
cell, at most 4 (about 156 USD) before his further word: at most about 1,713 USD in all, in the meter's list-price dollars, the per-cell
figure being the cap plus the largest overrun observed, not a bound.

---

# ⚖️ ADDENDUM 3 (2026-11-29, bench) — THE RELEASE, ⛔ DRAFT: NOT A RELEASE. BUILT AHEAD OF L1's LAST READ AND THE CUT, L2, L3's RUNS AT THE CANDIDATE, L7, L8 AND HIS WORD (L9). APPENDED; everything above is untouched.
Each §BR10 condition at this draft, with the receipt it rests on. A row reads MET only on its receipt; OPEN names what is owed. This heading
becomes the release only when a later addendum lifts the DRAFT mark with every row MET, after a non-author read. No model call before then.
```
  L1  EXPORT      OPEN  candidate saltbench-systems ba22f6e2: the (b-rel) kit, the 19 cards (strsep withdrawn, ADDENDUM 2), the card
                        tools, the four family interfaces (X86RetRelInterface · X86ReadRetRelInterface · X86ReadRetPtrRelInterface ·
                        X86WriteRelInterface) on X86CallFrameRel, arm_builder_brel.py, and x86_cell_build.py --form b-rel. Non-author
                        reads so far, kent's: agree.py at 216770fc; the GAP 2 fields at 69d14d4a; the five --fields cards at 14f07c2f,
                        whose one MED was closed at b176e71e; the delta 14f07c2f..b176e71e; a HIGH on f43ff894 (a built view shipped
                        the builder's stub as the routine), closed red first at 419126d5; a NOTE on 419126d5 (a /* */ comment in a .s),
                        closed at bd7eae1a, whose builder change he read CLEAR; and the drive and mutant diffs b176e71e..bd7eae1a (no
                        HIGH or MED; three LOWs and two INFO, closed red first at ba22f6e2 as M57-M60); and the delta bd7eae1a..ba22f6e2
                        itself (2026-11-28 22:55 PST), CLEAR: M43-M60 18 of 18 flip their named arms in his run, one INFO (the given's
                        refusal reading asm_stripped's output, not the raw file, has no arm; that direction refuses more). bench's: the cell builder at
                        673304d9 in part (its one LOW closed at f43ff894); then x86_cell_build.py's delta b176e71e..ba22f6e2 and
                        cell/method/verify-rel.sh WHOLE at ba22f6e2 (no HIGH or MED; one LOW on this record, taken in L6 below; two INFO,
                        one taken in L7). The 38 views built at bd7eae1a and at ba22f6e2 are byte-equal with each build's nonce
                        normalised (bench; 0 files of 38 views differ).
                        THE OBJECT IS WHAT THE RUN BOX RECEIVES, not the tree (systems' finding, 2026-11-29): the local export of
                        ba22f6e2 (studio_export.sh --local) lands 526 files and none under tasks/systems-x86/o60-systems-drafts, so no
                        (b-rel) card, Rel module or arm template, and it could stage no (b-rel) cell. The route's candidate exports the
                        cards (card.md, card.env, given/, interface/), the five Rel modules, the two templates and the needle table, and
                        an arm asserts nothing else lands (no withheld/, witness/, cards/tools/ or batch files).
                        OWED: the candidate's next move, when L7's fire route and scorer land, with its own non-author delta read; and the
                        export cut on the run box from the final candidate, read back as that file list.
  L2  x86lean     OPEN  the front end and the vendor root are named at the cut. 10-01's L2 was x86lean e5d7f36, vendored STRIPPED, built
                        at the harness Lean pin v4.27.0 (paris).
  L3  THE GATE    OPEN  the blobs at ba22f6e2: rel_referee.py 518ca653915a (kent's read at 5324db1b) · env_verdict.lean 697ea3de8672 and
                        target.py e1c0342a09d4 (kent's read at b1449beb) · frame_spec.py b7be5935b0b9 (kent's read of its last move).
                        None has moved since its read. At ba22f6e2 (systems' receipts, each log ending in EXIT=0): drive_brel.py 100
                        passed, 0 failed, 0 skipped; mutants_brel.py 60 / 60 KILLED, each on its named arms, restored to the committed
                        bytes; x86 selftest 287 passed, 0 failed, 0 skipped (FULL REACH), tree clean. (At bd7eae1a: 100/0/0, 56 / 56,
                        287/0/0.) OWED: the same three at the final candidate, because L7's route and scorer move the export; then the cut.
  L4  FAMILIES    MET   at 14f07c2f, systems' build: three witnesses (ret-word_bytereverse, write-cswap2, readretptr-base), each saltbuild
                        EXIT=0 on [propext, Classical.choice, Quot.sound], and each build's axiom-check control reads sorryAx. No
                        witness file, Rel interface or X86CallFrameRel changes between 14f07c2f and ba22f6e2 (git diff).
  L5  PER CARD    MET   card_table.py at b176e71e over the 19 cards: CARD-TABLE 19 / 19 MET, EXIT=0, tree clean (systems; log blob
                        844aa75c402f). No card, card tool or interface file moves b176e71e..ba22f6e2: the delta is x86_cell_build.py,
                        cell/method/verify-rel.sh, drive_brel.py, mutants_brel.py and selftest.sh only (git diff). kent read the table at
                        14f07c2f (blob 117bf9ce3b0d), 19 of 19, and the MED fix (b176e71e) that moved six cards: five card.md files, two
                        Call modules, three frame.txt files and two withheld references (git diff 14f07c2f b176e71e).
  L6  ARMS        MET   the templates ARM-salt-diet-brel.md dd8760f2475f and ARM-none-brel.md 01de4b0f1114, and arm_builder_brel.py
                        6f26b2000d3e, all equal to §BR0 row 3 at 14f07c2f, f43ff894, 419126d5, bd7eae1a and ba22f6e2. bench's drive from
                        a git archive (build, then a byte-equal check, for every card; 76 rows) read 24 OK, 0 FAIL at each. kent's
                        non-author read at 14f07c2f reproduced it and re-checked by a stricter method (each arm equals its template with
                        exactly the two literal replacements): 19 of 19. THE FILE A CELL READS is one step further: x86_cell_build.py
                        writes the render to CLAUDE.md with its one `<Task>` (line 1 of each template, which arm_builder_brel.py leaves)
                        replaced by the card's name, in both arms (v3's convention since 2026-09-25). Measured over the 38 views at
                        ba22f6e2: 0 of 38 are byte-equal to the render, and 38 of 38 equal the render with exactly that replacement.
                        The card's name is no new text to a view: each ships <Card>Call.lean.
  L7  DRY CELL    OPEN  one per family, end to end at zero spend, on the run box after block TWA's chain; the first end-to-end run of
                        verify-rel.sh. 10-01's form: every cell built dry at the cut; the route's --check-only CLEAN on one cell per family;
                        the gate and the metric on a stub per family, with a red. TWO PIECES THE CANDIDATE DOES NOT HOLD (bench, read at
                        ba22f6e2): (a) a FIRE ROUTE: x86_clb.sh, the Claude row's route, has no (b-rel) path (roots, stage, fire, the
                        arm and module arguments, needles, control); (b) a SCORER for a fired cell: rel_referee.py and the metric run
                        only from the card tool gate_drive.sh, on a card's reference, never on a cell's own Submission. Both are harness
                        code, so the export moves again when they land (L1). L7 also names the TREATMENT needles and control a (b-rel)
                        cell is built with. Nothing above names them, and with no --needle the needle half of TREATMENT reads nothing.
  L8  POOL, MODEL OPEN  §BR0 row 1's model (claude-opus-5) served; the PM's day line names the pool; the account check and one
                        authenticated read on it.
  L9  HIS WORD    OPEN  on §BR7's price as ADDENDUM 2 states it: about 1,557 USD for the 38 cells and the 2-cell smoke, at most 4 re-runs
                        of voided cells at about 39 USD each, at most about 1,713 USD in all.
 L10  WITHDRAWALS MET   strsep (ADDENDUM 2).
```
**TWO HARNESS DIFFERENCES FROM 10-01, DECLARED.** Both sit in `x86_cell_build.py --form b-rel`, and each view's `view.json` records them.
1. **Control 26 (neutrality) is SKIPPED BY NAME.** It keeps verifier words out of an arm that does not prove, and here both arms prove
   (§BR0 row 4). Two checks stand in its place. A METHOD-PATHS gate: a none view holds none of the ten method paths, and a salt-diet view
   holds all ten. A cross-arm check: the two views differ only by the arm file and those paths. TREATMENT still binds.
   The cross-arm check is drive_brel.py's CB3, on a fixture card. On the REAL cards (bench, the 38 views at ba22f6e2, each build's
   nonce normalised): each card's two views differ only by CLAUDE.md and the builder's ten method paths, 19 of 19 pairs.
2. **A COMMENTS gate.** Every interface file copied into a cell, and the routine file, has its comments struck. A second scan, which is
   not the stripping lexer, refuses the build if any comment survives. A card's comment can state a withheld answer.
   The gate's arms show it can fail. That no view carries a comment is a property of the views, so it was measured there (bench, the 38
   views at ba22f6e2), by two readings that are not the builder's: (A) a raw-byte superset of every comment opener each file type
   admits (.s `#` `//` `/*` `*/`; .lean and .probe `--` `/-` `-/`; frame.txt `#`; INTERFACE.md `--` `/-` `-/`) over the gate's own file
   list plus INTERFACE.md, 380 files: 0 lines; (B) every comment body of four or more words in the card's own sources, withheld/ included
   (344 bodies), searched in every file of every view: 0 hits. Both readings' planted controls fire first. LIMITS: (A) reads only the
   openers listed; (B) finds a body that survives whole (case and whitespace aside), never a fragment or a paraphrase. Both read views
   built from a git archive on the lead's box, never the run box's cut.
**⚠️ A LIMIT ON EVERY bench MEASUREMENT OF THE 38 VIEWS ABOVE** (the comment census, the cross-candidate compare, the arm-file check, the
cross-arm check): those views were built WITHOUT --forms, so they hold no tools/forms.py, and the route builds every view WITH it. Until
systems' fix (2026-11-29), make_forms.py wrote that file's sets in hash order, so two builds of one view differed by PYTHONHASHSEED (six
seeds, six files). Each of the four is re-run on views built by the route's own arguments at the next candidate.
