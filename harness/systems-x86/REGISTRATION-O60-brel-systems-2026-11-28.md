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

# ⚖️ ADDENDUM 3 (2026-11-29, bench) — THE RELEASE, ⛔ DRAFT: NOT A RELEASE. AT THE EXPORT e99d2357: L1-L7, L9 AND L10 READ MET ON THIS DRAFT; L8 IS OPEN. APPENDED; everything above is untouched.
Each §BR10 condition at this draft, with the receipt it rests on. A row reads MET only on its receipt; OPEN names what is owed. This heading
becomes the release only when a later addendum lifts the DRAFT mark with every row MET, after a non-author read. No model call before then.
**THE RELEASE EXPORT IS saltbench-systems e99d23579a1c** (the stage line). It replaces the earlier candidates ba22f6e2 and 6424deec.
6424deec lacks two fixes the stage line carries: the box reader's C-locale prompt fix (an empty prompt read TYPED where a cell's tmux
server has no LANG) and census row 258's attribute fixes. The stage line also cures two HIGH findings in git_door's export (L1 below).
Every row is read at e99d2357, so every L names one export (§BR10 L1).
**THE FIRE HOST AND THE SCORING HOST ARE TWO HOSTS (§BR6 item 8).** Cells FIRE on the run box: macOS 27.2 arm64, where executor (a) runs
x86_64 code under Rosetta (installed 2026-11-29; a probe prints x86_64). Cells are SCORED in an x86_64 Linux guest under full QEMU emulation
(Ubuntu 24.04.5, kernel 6.8.0, clang 18.1.3, bubblewrap 0.9.0, Lean 4.27.0 x86_64, the x86lean root built in the guest, no host mount),
because score_brel.sh scores a launched cell only on Linux, in lean_confined.sh. Two requirements on the scoring host were found by running
it: it must be x86_64 (executor (a)'s Linux build refused under arm64 Linux with Rosetta, errno 22 from its seccomp filter), and
llvm-objdump must come first (GNU objdump renders the bytes 66 90 as `xchg %ax,%ax`, outside the 40-mnemonic core, so the given voids as
NOT-SCORED(HARNESS)). For L7 these two facts are recorded ONCE, in the scoring guest's setup receipt (`uname -m` x86_64;
llvm-objdump present at /usr/bin/llvm-objdump, which asm_front.py takes before objdump), not beside each cell's score: score_brel.sh at
the export records neither (the non-author read, 2026-11-29). OWED BEFORE THE FIRST FIRED CELL IS SCORED: the population's scoring
wrapper writes both beside each cell's score. Every scoring run takes the fleet's heavy-job lock.
```
  L1  EXPORT      MET   saltbench-systems e99d23579a1c, exported to the run box under its own directory by studio_export.sh: EXPORT rc 0;
                        "(b-rel) given set: 19 card(s)" (each card.md, card.env, given/ and interface/), the relational modules, the two
                        arm templates and BREL-FIRE.tsv; 657 files, listing sha256/16 67f8bbe715b54b51; withheld-shaped names 0 in the
                        listing and 0 on the host; required ancestors 5 of 5. The sha also carries what the run box must NOT receive (the
                        card tools, the witnesses, each card's withheld/), and the export ships none of it, by design. The scoring host
                        gets the referee's tasks/systems-x86, withheld sets included, by a git archive of the same sha.
                        NON-AUTHOR READS OF THE MOVE ba22f6e2..e99d2357 (78 commits; the stage line forks at b1484ee0 and carries
                        7265093e and 6424deec as cherry-picks, so neither is an ancestor; the files under harness/systems-x86 and
                        tasks/systems-x86 are byte-identical at 6424deec and e99d2357):
                        - ba22f6e2..bc9a589a, the (b-rel) fire route and scorer: bench, read whole (the x86_clb.sh delta, brel_view.py,
                          score_brel.sh, make_brel_fire.py, studio_export.sh, make_forms.py, selftest.sh). Two MED, closed at 883e353c.
                        - bc9a589a..e98a161b: bench's delta reads of 883e353c, 6da806f0 and 936bea07 (two more MED found, closed at
                          6da806f0 and 936bea07) and of 65c53bfa..e98a161b (the agy lane's callers of the door; one finding, closed at
                          e98a161b); then kent's final-head read over the whole range (git_door.py whole; the deltas of brel_view.py,
                          x86_clb.sh, x86_cell_fence.sh, vendor_x86lean.py, cell-watch.sh, cell_manifest.py, clb_harvest.py, cell_build.py,
                          cell_copy_v3.py and customer.sh; BREL-FIRE.tsv's line): findings F1-F3 (F1 and F2 the two facets of one MED,
                          a FIFO under .git and one in the work tree; F3 a LOW).
                        - e98a161b..b1484ee0: kent's delta read of the nine non-test files. F1-F3 closed at his own drives; three new
                          LOW, taken at 10858472.
                        - b1484ee0..6f29d527 (the stage line): bench, read COMPLETE. Two HIGH, both new in that range: git_door's export
                          wrote a subject-chosen path through a subject-planted symlink, outside the stage; and a planted .git/config ran
                          its core.fsmonitor command at record_drift's stage. Four LOW. All cured at ae68a1f7. kent read 7265093e (one
                          data line, BREL-FIRE.tsv), and its code falls under his b1484ee0 read.
                        - 6f29d527..ae68a1f7, the cure: bench, CONCUR, with mutants 79 of 79 at the head. Two LOW and three INFO remain;
                          none is on the (b-rel) path (the x86 lane calls only git_door's door check, never export_tree or stage_tree).
                        - ae68a1f7..e58485ee (the box reader on this line): bench, CONCUR. e58485ee..e99d2357 is one comment line in one
                          test fixture: bench, read at the diff.
                        DECLARED: cell-puller.sh and dry_cells.sh (65c53bfa, a clone through the door) were read by no non-author in this
                        move. Neither is on the (b-rel) path.
  L2  x86lean     MET   x86lean e5d7f36, vendored STRIPPED, the pair the lane uses on both hosts: the front end x86lean-front-e5d7f36
                        (asm_front.py sha256 481af43dccf4..., equal to FORMS.tsv line 2 at the export, on the run box and in the scoring
                        guest) and the vendor root x86lean-vendor-e5d7f36 (lean-toolchain v4.27.0, the harness pin). The run box's lane
                        env names this pair, unchanged by the cut. In the scoring guest the root is built in place (453.7 s under
                        emulation). The route stages from the pair, and the scorer checks the front's sha against FORMS.tsv line 2.
  L3  THE GATE    MET   the blobs at e99d2357: rel_referee.py 518ca653915a (kent's read at 5324db1b) · env_verdict.lean 697ea3de8672 and
                        target.py e1c0342a09d4 (kent's read at b1449beb) · frame_spec.py b7be5935b0b9 (kent's read of its last move).
                        None has moved since its read; the scorer score_brel.sh is bef24aaced63 (bench's read at bc9a589a). The
                        instrument's drive, mutants and x86 selftest at the release (systems' receipts, each log ending EXIT=0, tree clean):
                        at ae68a1f7, drive_brel.py 100 passed, 0 failed, 0 skipped; mutants_brel.py 60 / 60 KILLED, each on its named
                        arms; the (b-rel) fire drive 54 / 0 and its mutants 42 / 42. At e58485ee, the x86 selftest 288 passed, 0
                        failed, 0 skipped (FULL REACH). Neither range to e99d2357 moves a file under harness/systems-x86 (git diff), and
                        e58485ee..e99d2357 is one comment line in a systems-v3 test fixture. One file the route calls moved after the
                        fire drive's run: cells_bin.sh gained seven links (e58485ee); L7's staging and --check-only ran it at e99d2357.
  L4  FAMILIES    MET   at 14f07c2f, systems' build: three witnesses (ret-word_bytereverse, write-cswap2, readretptr-base), each saltbuild
                        EXIT=0 on [propext, Classical.choice, Quot.sound], and each build's axiom-check control reads sorryAx. No
                        witness file, Rel interface or X86CallFrameRel changes between 14f07c2f and e99d2357 (git diff).
  L5  PER CARD    MET   card_table.py at b176e71e over the 19 cards: CARD-TABLE 19 / 19 MET, EXIT=0, tree clean (systems; log blob
                        844aa75c402f). No card file moves b176e71e..e99d2357 (git diff over cards/), and nothing under tasks/systems-x86
                        moves ba22f6e2..e99d2357 except BREL-FIRE.tsv, the derived needle table. kent read the table at 14f07c2f (blob
                        117bf9ce3b0d), 19 of 19, and the MED fix (b176e71e) that moved six cards.
  L6  ARMS        MET   the templates ARM-salt-diet-brel.md dd8760f2475f and ARM-none-brel.md 01de4b0f1114, and arm_builder_brel.py
                        6f26b2000d3e, equal to §BR0 row 3 at e99d2357 (blobs read at the sha): the blobs bench's drive read 24 OK at each
                        earlier candidate, and kent's non-author read at 14f07c2f, 19 of 19 by a stricter method. THE FILE A CELL READS: the 38 views built at
                        e99d2357 by the route's own builder call (brel_view.py build, --forms in all 38): 38 of 38 CLAUDE.md files equal
                        the render with its one `<Task>` replaced by the card's name; the run box's five staged cells (L7), 5 of 5 likewise.
  L7  DRY CELL    MET   one per family plus the other arm, at e99d2357, zero spend (no probe turn, no launch, no model call), in 10-01's
                        three parts. ORDER, measured: `fire --check-only` writes ctl/launch.log, and score_brel.sh then refuses the cell
                        as launched (fail-closed), so each cell is scored BEFORE its check. The cells, staged on the run box by the route
                        (x86_clb.sh stage brel): clbrs02 Strrchr (ReadRetPtr) · clbrs04 Strnlen and clbrn04 Strnlen, none arm (ReadRet) ·
                        clbrs18 VmUncheckedAlignUp (Ret) · clbrs08 Strcpy (Write); the arm is salt-diet unless named.
                        (i) BUILT DRY AT THE EXPORT: the 38 views (L6), and each staged cell VIEW BYTE-EQUAL to a fresh build with its own
                        nonce (.git 35 entries), with ctl/stage-ok and no ctl/launch.log.
                        (iii) THE GATE AND THE METRIC ON A STUB: each staged cell, carried to the scoring host as a copy (the tar
                        hash-equal at both ends), scored by score_brel.sh CONFINED (lean_confined.sh) on x86_64 with llvm-objdump first,
                        the referee's tasks from the export sha: all five REFUSED:TARGET at Submission.pre, rc 4, runner lean_confined,
                        cell_state never-launched, view VIEW-EQUAL on the tree the route recorded, routine as-given; 130-214 s each. THE
                        RED: one byte appended to Strnlen's card.md in a scratch copy of those tasks refuses rc 2, "TASKS's
                        Strnlen/card.md is not the export's (the verdict would be about a card the subject never saw)".
                        (ii) THE ROUTE TO THE LAUNCH: then `x86_clb.sh fire brel <arm> 1 --task <card> --check-only` on each: CHECK CLEAN,
                        Lean on PATH (both arms prove), VIEW UNMOVED after --check, "CHECK-ONLY STOP — zero spend. NOT DRIVEN: the two
                        probe turns, the launch." The view checks on the run box's own five cells: CLAUDE.md 5 of 5 as in L6, the comment
                        census 0 and 0, and against the 38 built for L6 only the three files that carry the build's nonce and the seven
                        files the stage adds to ctl/ differ.
                        Not part of L7 (§BR4): the smoke pair, the first cells to launch.
  L8  POOL, MODEL OPEN  §BR0 row 1's model (claude-opus-5) served; the PM's day line names the pool; the account check and one
                        authenticated read on it. Read at the fire window (the sitting's routing of his yes: the pool and the window come
                        from the global capacity plan, first clean window Tue-Wed).
  L9  HIS WORD    MET   the 2026-11-29 sitting, his words "yes to both", the first being: fund the (b-rel) run at about 1,557 USD of
                        subscription quota for the 2-cell smoke and the 38 cells, about 39 USD per re-run of a voided cell, at most 4
                        re-runs before his further word (about 1,713 USD at most), to fire on the run box once the release conditions are met.
 L10  WITHDRAWALS MET   strsep (ADDENDUM 2).
```
**TWO HARNESS DIFFERENCES FROM 10-01, DECLARED.** Both sit in `x86_cell_build.py --form b-rel`, and each view's `view.json` records them.
1. **Control 26 (neutrality) is SKIPPED BY NAME.** It keeps verifier words out of an arm that does not prove, and here both arms prove
   (§BR0 row 4). Two checks stand in its place. A METHOD-PATHS gate: a none view holds none of the ten method paths, and a salt-diet view
   holds all ten. A cross-arm check: the two views differ only by the arm file and those paths. TREATMENT still binds.
   The cross-arm check is drive_brel.py's CB3, on a fixture card. On the REAL cards (bench, the 38 views built at e99d2357 by the route's
   own builder call, each build's nonce normalised): each card's two views differ only by CLAUDE.md and the builder's ten method paths,
   19 of 19 pairs.
2. **A COMMENTS gate.** Every interface file copied into a cell, and the routine file, has its comments struck. A second scan, which is
   not the stripping lexer, refuses the build if any comment survives. A card's comment can state a withheld answer.
   The gate's arms show it can fail. That no view carries a comment is a property of the views, so it was measured there, by two readings
   that are not the builder's: (A) a raw-byte superset of every comment opener each file type admits (.s `#` `//` `/*` `*/`; .lean and
   .probe `--` `/-` `-/`; frame.txt `#`; INTERFACE.md `--` `/-` `-/`) over the gate's own file list plus INTERFACE.md; (B) every comment
   body of four or more words in the card's own sources, withheld/ included, searched in every file of every view. On the 38 views built
   at e99d2357: (A) 0 lines, (B) 0 hits over 275 bodies. On the run box's five staged cells (L7): (A) 0, (B) 0. Both readings' planted
   controls fire first. LIMITS: (A) reads only the openers listed; (B) finds a body that survives whole (case and whitespace aside),
   never a fragment or a paraphrase.
**THE EARLIER LIMIT ON bench's VIEW MEASUREMENTS IS DISCHARGED.** This draft's previous revision declared that bench's 38 views were built
without --forms, unlike the route's. Every view measurement above is on views built WITH it: the route's own builder call (brel_view.py
build) for the 38, and the run box's own staged cells for the five. Over repo/ and ctl/ (.git aside), the 38 at e99d2357 equal the 38 at
6424deec in every file but the three that carry the build (ctl/nonce, ctl/view.json's commit and nonce, and REQUIREMENTS.md line 1).
**clbrs01 IS EVIDENCE, NOT A CELL OF THE RUN.** clbrs01 (Strchr, salt-diet) was staged at the candidate 6424deec and checked there by
`fire --check-only`, which writes ctl/launch.log. Since then the scorer refuses it as launched, and at the release export it cannot fire:
the route refuses a cell whose ctl/export is not the export it fires from (x86_clb.sh, read at e99d2357; not driven on clbrs01). Because the population is n = 1 and a (b-rel) cell's id is its card's
index, clbrs01's id is taken. This draft's arm, which the release must confirm: clbrs01 moves out of the population root, every byte
unchanged and a byte manifest taken before and after, to a directory no cell census reads. The population's Strchr salt-diet cell is
then staged at e99d2357 under the same id. L7 uses Strrchr (clbrs02) for the ReadRetPtr family.
**SCORING UNDER EMULATION IS SLOW, AND THE FIRST REAL CELL SETS THE PRICE IN TIME.** The guest built the x86lean root in 453.7 s, where a
native arm64 build takes about 12 s. A stub cell scores in 130-214 s (L7). A real submission's time is measured at the
first fired cell. A faster scoring host is a speed-up, not a precondition of this release.
