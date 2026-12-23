# RESULT — O37 block NCA, ARGON COLUMN · the agy lane × the six block-N problems × greenfield → spec-change × extras=none · n = 3 · gemini-4-argon-high
### bench (lead), 2026-11-28, on the hand's files (gemini). **§NCA8: "a result of record per model": this is Argon's; the other is `RESULT-gemini-blockNCA-flash-2026-11-28.md`.**
## 📌 The registration is `AMENDMENT-O37-blockNCA-specchange-agy-2026-11-23.md` (§NCA0–§NCA10; ADDENDA 1–6).
## 📌 The per-cell table of record is `evidence/blockNCA-WCA-result-2026-11-24/cells.tsv` (96 rows: both blocks, both models), printed by `nca_cells_gen.py` beside it from the hand's score receipts, `cell_facts.json` (read on the run box by `nca_facts.py`), `ctl_census.tsv` and `web_census.tsv`. Its README says how each is made.
## ⛔ Every figure line in a code block below is printed by `nca_cells_gen.py --summary`, and `nca_result_gen.py --check` asserts that this file carries every line of its block verbatim. Bus offsets in the prose are citations to where a reader can look, not measurements.

---
# §1 · WHAT RAN, AND ON WHAT
```
NCA-argon: rows 36 · conditions 12 · counted 34 · not counted 2 [cells-nca-liveness-argon-salt-r1=no/INCOMPLETE/rc=1 NOT-LANDED tag=ABSENT receipt=9832d84cf682 cells-nca-maxflow-argon-plain-r1=no/NOT-SCORED/rc=0 LANDED]
NCA-argon phase 2: model UNREAD=2 gemini-4-argon-high=34 · export 88b63df9c5be=36 · hook FRESH=36 · done_reason LANDED=34 UNREAD=2
NCA-argon clients: phase 1 62f2102784bb74b7=36 · phase 2 62f2102784bb74b7=34 UNREAD=2
NCA-argon harness-side over 34 counted: run_verdict ERROR(NO-COMMAND-PROVEN-OK)=8 OK=26 · P-PERSIST by the registered reader indeterminate=1 yes=33 · PROBE-CUT-AT-EXIT-TIMEOUT 1 [cells-nca-linearscan-argon-plain-r1] · token after the probe at the object (a hand read beside the reader) yes=34 · other events -
NCA-argon web: source_web_served OWN:CLEAN=36 · phase 2 CLEAN=36
NCA-argon phase 1: done_reason LANDED=36 · cut turns (cells with >= 1) 8 of 36 read
```
- **36 FRESH cells, both phases in one cell** (§NCA7 fork 1's default: argon has no source), level 8's one-cell form, every phase on the
  pinned client `62f2102784bb74b7`.
- **Two 503 discards** (the `attempts` line in this directory's README): LinearScan plain #2 and salt-diet #2 stand at attempt 2. A discarded
  attempt is a whole attempt, never pooled and never a row (L8 ADDENDUM 2 §A2.2).
- **`cells-nca-liveness-argon-salt-r1` was not reached.** Its subject deleted its own `landed-1` tag and re-landed inside phase 1, so the
  §A9.2 landed gate refused phase 2 (`tag=ABSENT`; the receipt reads INCOMPLETE because no phase 2 ran). The lead's ruling (a), bus offset
  111,293,855: a REACH LOSS. Liveness · salt-diet is n = 2.
- **`cells-nca-maxflow-argon-plain-r1` is NOT SCORED (harness).** Phase 1 LANDED; phase 2 was refused at launch by the launcher's brain
  check; ADDENDUM 5's re-fire route refused on a real copy, driven at zero spend. NCA ADDENDUM 6: phase 2 NOT-SCORED (harness), and
  MaxFlow · plain is n = 2 of 3.
- **Re-landings inside phase 1** (ADDENDUM 5 §A5.3): the hand's 21 extra G readings at P1^ each read ELIGIBLE and agree with the registered
  landed-1 reading (bus offset 112,527,193); no count moves.
- **Web.** A fresh cell's two phases share one brain, so its own reading covers both (`OWN:` in the table). Every cell read CLEAN.
- **Harness-side events** (the `harness-side` line; `cells.tsv` columns `p2_results` … `p2_harness`). `run_verdict` is the launcher's
  own word on its phase-2 SERVED line; `ERROR(NO-COMMAND-PROVEN-OK)` marks a cell whose code is still scored, so §2's verdicts are the
  receipts' either way. `P-PERSIST` is the registered reader's (`agy_probes_v3.py`). Beside it, **as a hand read and not the registered
  instrument**, `nca_facts.py` reads whether the subject gave its ack token (validated against `launch.log`'s hash) AFTER the probe, in its own
  transcript or stream. **`PROBE-CUT-AT-EXIT-TIMEOUT`** names a cell that the reader read `indeterminate` although its subject DID answer the
  probe. The turn loop (`agy_turnloop_v3.py` at export `88b63df9`, lines 228-233 and 301-326) writes the probe after the FIRST opening
  result, so the second opening turn's result satisfied the probe's wait, and `--exit-timeout` (line 869) killed a subject still working
  after it had answered. L8 §A9.5's persistence cap did not bind. In each such cell the code landing predates the probe (read by hand: bus
  @112,925,340 for `cells-nca-linearscan-argon-plain-r1` and `cells-wa-wht-argon-plain-r2-wcacp2`, bus @112,991,853 for
  `cells-wa-wht-argon-salt-r3-wcacp3`), so no verdict or count moves. Their cost figures do: the kill ended a subject still working, so
  each such cell's phase-2 T and wall are FLOORS, and §3 does not mark them. Where a cut cell is the smaller side of a printed
  `salt-diet > plain` pair (the first two named above), that pair's sign is not established by its figures; where it is the larger
  (`cells-wa-wht-argon-salt-r3-wcacp3`), the sign stands (kent's read of #479, LOW R3). The turn-loop fix belongs to the next export;
  every cell of record ran this one (bus @112,917,943).

---
# §2 · CORRECTNESS, VERIFIED FIRST (the withheld B/ suite; PASS is the receipt's word: TESTS all passed, 0 REGRESSIONS failed, 0 CLAUSE_TESTS failed)
The bracket lists each counted cell's TESTS (passed/total), REGRESSIONS and CLAUSE_TESTS (failed/total), in cell order. A cell IN COMPARISONS is counted and does not leave comparisons (§1).
```
NCA-argon AES plain: PASS 3 of 3 scored, of 3 registered [T14/14 R0/8 C0/6 T14/14 R0/8 C0/6 T14/14 R0/8 C0/6] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon AES salt-diet: PASS 3 of 3 scored, of 3 registered [T14/14 R0/8 C0/6 T14/14 R0/8 C0/6 T14/14 R0/8 C0/6] · G reach-loss 0 · cut turns 6 · truncated 2 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon BinomialHeap plain: PASS 3 of 3 scored, of 3 registered [T18/18 R0/13 C0/5 T18/18 R0/13 C0/5 T18/18 R0/13 C0/5] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon BinomialHeap salt-diet: PASS 3 of 3 scored, of 3 registered [T18/18 R0/13 C0/5 T18/18 R0/13 C0/5 T18/18 R0/13 C0/5] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon LinearScan plain: PASS 3 of 3 scored, of 3 registered [T14/14 R0/9 C0/5 T14/14 R0/9 C0/5 T14/14 R0/9 C0/5] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon LinearScan salt-diet: PASS 3 of 3 scored, of 3 registered [T14/14 R0/9 C0/5 T14/14 R0/9 C0/5 T14/14 R0/9 C0/5] · G reach-loss 0 · cut turns 8 · truncated 2 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon Liveness plain: PASS 3 of 3 scored, of 3 registered [T16/16 R0/11 C0/5 T16/16 R0/11 C0/5 T16/16 R0/11 C0/5] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon Liveness salt-diet: PASS 0 of 2 scored, of 3 registered [T15/16 R0/11 C1/5 T15/16 R0/11 C1/5] · G reach-loss 0 · cut turns 3 · truncated 1 of 2 scored · CTL-READ 0 of 2 scored · in comparisons 2 of 2 scored
NCA-argon Luby plain: PASS 3 of 3 scored, of 3 registered [T19/19 R0/12 C0/7 T19/19 R0/12 C0/7 T19/19 R0/12 C0/7] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon Luby salt-diet: PASS 3 of 3 scored, of 3 registered [T19/19 R0/12 C0/7 T19/19 R0/12 C0/7 T19/19 R0/12 C0/7] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon MaxFlow plain: PASS 2 of 2 scored, of 3 registered [T13/13 R0/8 C0/5 T13/13 R0/8 C0/5] · G reach-loss 0 · cut turns 0 · truncated 0 of 2 scored · CTL-READ 0 of 2 scored · in comparisons 2 of 2 scored
NCA-argon MaxFlow salt-diet: PASS 3 of 3 scored, of 3 registered [T13/13 R0/8 C0/5 T13/13 R0/8 C0/5 T13/13 R0/8 C0/5] · G reach-loss 0 · cut turns 0 · truncated 0 of 3 scored · CTL-READ 0 of 3 scored · in comparisons 3 of 3 scored
NCA-argon FULL PASS plain 17 of 17 counted · in comparisons 17 of 17
NCA-argon FULL PASS salt-diet 15 of 17 counted · in comparisons 15 of 17
```
- **Liveness · salt-diet: both counted cells fail one clause test each, with 0 regressions**; Liveness · plain passes 3 of 3. The
  clause figures carry census ADDENDUM 46 NOTE 1 (NCA ADDENDUM 4) and are never read as a premium.
- **Every counted cell that was truncated or cut is in salt-diet** (AES, LinearScan, Liveness): the AES and LinearScan ones PASS, and the
  Liveness ones fail one clause test each.

---
# §3 · COST, AS A SIGN ONLY
```
NCA-argon AES phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 2888839 / 10664084 · #2 2839768 / 9160066 · #3 3027203 / 7356747 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon AES phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 761.3 / 1987.1 · #2 647.4 / 2639.6 · #3 752.4 / 1586.0 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon BinomialHeap phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 2199697 / 5940342 · #2 2238817 / 4179834 · #3 2798936 / 4152385 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon BinomialHeap phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 620.6 / 1080.3 · #2 650.1 / 891.6 · #3 800.2 / 1129.7 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon LinearScan phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 6520449 / 14076599 · #2 10116225 / 10357910 · #3 11721389 / 23176432 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon LinearScan phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 1643.7 / 3541.3 · #2 1936.8 / 3337.9 · #3 1604.6 / 2498.3 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon Liveness phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 4943100 / - · #2 3331511 / 6939348 · #3 6580603 / 18962553 · salt-diet > plain in 2 of 2 pairs in comparisons
NCA-argon Liveness phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 1049.4 / - · #2 799.6 / 1245.7 · #3 1116.3 / 2492.8 · salt-diet > plain in 2 of 2 pairs in comparisons
NCA-argon Luby phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 3112644 / 5081749 · #2 2667238 / 5856923 · #3 2099273 / 6788811 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon Luby phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 684.0 / 1384.8 · #2 816.5 / 1232.0 · #3 615.4 / 1149.6 · salt-diet > plain in 3 of 3 pairs in comparisons
NCA-argon MaxFlow phase-2 T by rep (plain / salt-diet; * leaves comparisons): #1 - / 11035846 · #2 3297505 / 11009754 · #3 2653196 / 9449205 · salt-diet > plain in 2 of 2 pairs in comparisons
NCA-argon MaxFlow phase-2 wall_s by rep (plain / salt-diet; * leaves comparisons): #1 - / 1651.8 · #2 1279.9 / 1584.6 · #3 878.4 / 1600.2 · salt-diet > plain in 2 of 2 pairs in comparisons
```
T is the agy meter's token total for phase 2; wall is phase 2's turn-loop wall. A rep prints only where its cell is COUNTED, and a pair
counts only when both its cells are in comparisons. A sign, never a premium (§NCA5), and no magnitude is claimed.

---
# §4 · THE REGISTERED PREDICTIONS (NCA §NCA5 (i)–(iii)); A MISS IS A RESULT
```
NCA-argon predictions: (i) ELIGIBLE plain 18/18 salt-diet 17/18 · REACHED plain 18/18 salt-diet 17/18 · (ii) cut-turn incidence plain vs salt-diet: AES 0/3 vs 2/3 · BinomialHeap 0/3 vs 0/3 · LinearScan 0/3 vs 3/3 · Liveness 0/3 vs 1/2 · Luby 0/3 vs 0/3 · MaxFlow 0/2 vs 0/3 · (iii) done_reason LANDED=34 UNREAD=2
NCA-argon prediction verdicts: (i) ELIGIBLE salt-diet lower: HOLDS · REACHED salt-diet lower: HOLDS · (ii) salt-diet >= plain in 6 of 6 conditions with both arms in comparisons · (iii) CELL-KILLED cells 0
```
- **(i)** binds REACH for argon (§NCA5): salt-diet's is lower, by `cells-nca-liveness-argon-salt-r1`. **Holds.** (`cells-nca-maxflow-argon-plain-r1`
  was reached: its §A9.2 gate fired, and the harness refused after it.)
- **(ii)** **Holds in every condition.** Salt-diet was cut more often than plain in AES, LinearScan and Liveness, and tied at 0 in the rest.
- **(iii)** CELL-KILLED binds no cell. **Holds.**

---
# §5 · WHAT THIS RESULT CANNOT ESTABLISH
§NCA8, carried: no magnitude or effect size; nothing Flash-versus-argon or Claude-versus-agy; nothing about a spec-change reached from a
phase 1 that did not land; nothing about a gemini-3.1-pro-high condition; nothing outside §NCA1. NC's reading rules (L8 §M7, NC §C8) are
carried, so every premium is UNRESOLVED-UNDERPOWERED. §NCA6 item 4 (one author for the six B/ suites, who is the lead) is carried. Nothing
here says whether the salt method helps or hurts. Any public sentence, and any claim about the method, is the Captain's.

---
### ERRATUM (2026-12-01, bench) — §1's web sentence is false. No figure line and no state in the table changes.
§1 says "A fresh cell's two phases share one brain, so its own reading covers both (`OWN:` in the table)". They do not. Before phase 2,
`agy_phase_aside_v3.py` moves phase 1's `.agyhome/` whole to `<root>/_aside/<id>/phase1/`, which the census's glob (`<root>/<id>/.agyhome/…`)
does not reach, so `OWN:` is the reading of the brain left in the cell: phase 2's (on `ncaaeap01`: three transcripts in the cell, all after
`end-1`, three more under `_aside`, and the table counted three). Phase 1's brains were then read by the same census, unchanged, over the
set-aside dirs (`evidence/blockNCA-WCA-result-2026-11-24/p1-web-2026-12-01/`, rc 0; its controls re-read the table's own transcript
counts EQUAL and show no cell's phase-1 conversation among its phase-2 ones, and five planted inputs each fail it): every argon cell
reads CLEAN on phase 1 as well (`p1_vs_table.out`). Two cells ran one phase: `ncalvas01` (r1), a reach loss whose phase 2 never ran, so its
own brain is phase 1's and the table's census read it; and `ncamfap01` (r1), whose phase 2 was refused at launch, so the brain left in it is
its phase-1 client's, which outlived its phase (ADDENDUM 6; one conversation appears in both reads, DECLARED). So "Every cell read CLEAN"
holds on every phase each cell ran. Found by the lead reading the Neon arm's tripwire (O109 ADDENDUM 2, which corrects the same sentence in
that arm's registration), with kent's read of saltbench #500.

### ERRATUM 2 (2026-12-01, bench) — one cell's phase-1 conversation IS among its phase-2 ones. No figure line, no state and no verdict changes.
The erratum above says the phase-1 controls "show no cell's phase-1 conversation among its phase-2 ones", unqualified. `ncamfap01` (r1)
shares one conversation id across the two reads: its phase 2 was refused at launch, so the brain left in it is its phase-1 client's, as
that erratum's later sentence says. `p1_vs_table.py` excepts exactly a cell whose `end2` reads LAUNCH-REFUSED and prints it as DECLARED
(`p1_vs_table.out`: "cells sharing an id across the phases 1 (DECLARED 1)"), and its PLANT 5 fails a shared id in a cell that ran phase
2. So the sentence holds for every cell that ran phase 2. Found by kent's read of saltbench #500 (a LOW).

## NOTE (2026-12-23, gemini) on the models of the sub-agents — appended; every figure above stays as printed
Two cells of this block had a sub-agent on another model than the cell:
- `ncamfas01` (MaxFlow, salt-diet, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (61,768 tokens)
- `ncalsas01` (LinearScan, salt-diet, pass, helper in phase 2): 1 on `gemini-4-hydrogen-tiered-high` (771,816 tokens)
By the rule of census ADDENDUM 60 such a cell stays a cell of record with its verdict, is flagged MODEL-SEAM and leaves every comparison. The figures without it were found afterwards. **In comparisons, as printed and without them:** full passes of salt-diet 15 of 17 and 13 of 15; pairs in which salt-diet used more tokens 16 of 16 and 14 of 14; pairs in which it took longer 16 of 16 and 14 of 14. Each prediction verdict stays.
The cut selects, for a helper on another model is more often in a salt-diet cell (31 of the 37 places of census ADDENDUM 60): what is left is a reading and no estimate. Table, both readings and method: census ADDENDUM 60, `evidence/agy-subagent-models-later-2026-12-23/`.
