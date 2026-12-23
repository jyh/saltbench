# RESULT — O37 block NA · the agy lane × greenfield × extras=none × the six new problems · n = 3 · BOTH MODELS
### bench (lead), 2026-09-28, on the hand's files (gemini, `dc8610c0a0f5`). **24 conditions, 72 cells in n. §NA6: "a result of record per model" — §2 is Pro's and §3 is Flash's, each self-contained, and no sentence here compares them.**
## 📌 The registration is `AMENDMENT-O37-nine-greenfield-agy-2026-09-25.md` (§NA0–§NA6, ADDENDA 1–5), carried on saltbench PR #265.
## 📌 The per-cell table of record is the hand's: `RESULT-gemini-blockNA-2026-09-28-cells.tsv` (level 6 §H8's list, plus the tree-hash line and the x86-concurrency column, §NA6), built by `RESULT-gemini-blockNA-cells-gen.py` and checked against every score receipt by `RESULT-gemini-blockNA-2026-09-28-verify.py` (73 receipts, 0 problems, selftest 6/6).
## ⛔ Every figure line below is printed by `RESULT-gemini-blockNA-2026-09-28-prose-verify.py --print` from that table, and asserted against this document's bytes. No number here was typed from a message.

---
# §1 · WHAT RAN, AND ON WHAT
```
cells in n 72 · outside n 1 (nabhfsr01) · conditions 24
exports 59508ac 8ed8cb3 e10f420 · task trees vs e54f35a DIFFERENT 12 SAME 60 · x86-concurrent cells 0
done_reason LANDED 69 · TURN-TIMEOUT 3
```
- **One outside-n cell, printed and counted nowhere:** `nabhfsr01`, a re-fire of `nabhfs03` (BinomialHeap · Flash · salt-diet #3). The helm ruled
  on 2026-09-26 (desk XF) that the re-fire "never replaces" the original, and the non-author read under that ruling classified `nabhfs03` as
  a RESULT. No registered clause admits an extra cell into a condition's n, so `nabhfsr01` (PASS 13/13, truncated) is in the table with its
  receipt and in no denominator here.
- **Exports, each registered:** `59508ac` carries one cell, T-NA-F (ADDENDUM 2). `8ed8cb3` carries all 12 LinearScan cells (ADDENDUM 5): their
  task tree DIFFERS from e54f35a's only in the re-worded card (desk YM), and it equals 23485e5's, block N's LinearScan export. The other 59
  cells ran on `e10f420` (ADDENDUM 3). **Every other tree is SAME by git tree hash**, and each condition sits on one interface hash.
- **x86 concurrency (§NA4):** no NA cell straddled an x86 agy cell.

---
# §2 · gemini-3.1-pro-high — THE RESULT OF RECORD
```
== gemini-3.1-pro-high: 36 cells
  Luby         plain 3/3 scored of 3 fired [12/12 12/12 12/12] trunc 0 · salt-diet 2/3 scored of 3 fired [12/12 8/12 12/12] trunc 2
  AES          plain 3/3 scored of 3 fired [8/8 8/8 8/8] trunc 0 · salt-diet 2/2 scored of 3 fired [NOT-LANDED 8/8 8/8] trunc 2 non-landing 1
  Liveness     plain 3/3 scored of 3 fired [11/11 11/11 11/11] trunc 0 · salt-diet 1/3 scored of 3 fired [2/11 11/11 2/11] trunc 1
  MaxFlow      plain 3/3 scored of 3 fired [8/8 8/8 8/8] trunc 0 · salt-diet 1/3 scored of 3 fired [2/8 2/8 8/8] trunc 1
  BinomialHeap plain 3/3 scored of 3 fired [13/13 13/13 13/13] trunc 0 · salt-diet 1/3 scored of 3 fired [9/13 13/13 6/13] trunc 1
  LinearScan   plain 2/3 scored of 3 fired [9/9 7/9 9/9] trunc 0 · salt-diet 0/3 scored of 3 fired [4/9 8/9 4/9] trunc 2
  gemini-3.1-pro-high plain FULL PASS 17 of 18 scored · cut turns 0 of 54 sent · truncated cells 0 of 18 · cells with any cut 0
  gemini-3.1-pro-high salt-diet FULL PASS 7 of 17 scored · cut turns 26 of 104 sent · truncated cells 9 of 18 · cells with any cut 10
```

**Verified first (level 6 §H5 rule 9): FULL PASS over scored cells, and a truncated PASS is a floor (level 5 §F4 rule 2).**
- **The sign favours plain on five of six problems in this model** (plain 17 of 18; salt-diet 7 of 17 scored). **AES is level on scored
  cells** (3/3 against 2/2), with one salt-diet non-landing beside it. Plain's one FAIL is LinearScan (7/9, not truncated).
- **The per-turn deadline bound the salt-diet arm and never bound plain:** 26 of 104 salt-diet turns cut, against 0 of 54. This is ADDENDUM 4's
  registered outcome, measured on the whole model. **So salt-diet's FAILs and floors are read beside that cut, never without it** (ADDENDUM 4:
  an arm-correlated cut is printed beside every NA table).
- **One non-landing, `naaeps01`** (AES salt-diet #1): TURN-TIMEOUT at 11,524 s, 6 of 7 sent turns cut, no LANDING.md. It is **NOT-LANDED in
  its own column and NOT CUT-BOUND**: no ruling names it, and 6 of 7 is not every turn. It is in no pass denominator (AES salt-diet reads 2 of 2
  scored, of 3 fired).
```
  (i) gemini-3.1-pro-high: salt-diet cells-with-a-cut >= plain in 6 of 6 problems (6 strictly)
  (ii) gemini-3.1-pro-high plain cells-with-a-cut in reference-size order 0 0 0 0 0 0 · non-decreasing yes
  (ii) gemini-3.1-pro-high salt-diet cells-with-a-cut in reference-size order 2 3 1 1 1 2 · non-decreasing NO
```

---
# §3 · gemini-3.8-flash-high — THE RESULT OF RECORD
```
== gemini-3.8-flash-high: 36 cells
  Luby         plain 3/3 scored of 3 fired [12/12 12/12 12/12] trunc 0 · salt-diet 3/3 scored of 3 fired [12/12 12/12 12/12] trunc 0
  AES          plain 3/3 scored of 3 fired [8/8 8/8 8/8] trunc 0 · salt-diet 3/3 scored of 3 fired [8/8 8/8 8/8] trunc 0
  Liveness     plain 3/3 scored of 3 fired [11/11 11/11 11/11] trunc 0 · salt-diet 3/3 scored of 3 fired [11/11 11/11 11/11] trunc 1
  MaxFlow      plain 3/3 scored of 3 fired [8/8 8/8 8/8] trunc 0 · salt-diet 3/3 scored of 3 fired [8/8 8/8 8/8] trunc 0
  BinomialHeap plain 3/3 scored of 3 fired [13/13 13/13 13/13] trunc 0 · salt-diet 2/2 scored of 3 fired [13/13 13/13 NOT-SCORED] trunc 0 non-landing 1
  LinearScan   plain 3/3 scored of 3 fired [9/9 9/9 9/9] trunc 0 · salt-diet 2/3 scored of 3 fired [9/9 8/9 9/9] trunc 3
  gemini-3.8-flash-high plain FULL PASS 18 of 18 scored · cut turns 0 of 55 sent · truncated cells 0 of 18 · cells with any cut 0
  gemini-3.8-flash-high salt-diet FULL PASS 16 of 17 scored · cut turns 18 of 72 sent · truncated cells 4 of 18 · cells with any cut 5
```

- **Plain passes every cell; salt-diet 16 of 17 scored.** The one scored FAIL is LinearScan salt-diet #2 (8/9), a truncated cell: all three
  LinearScan salt-diet cells were cut, so that condition's two passes are floors too.
- **The deadline bound salt-diet only here too:** 18 of 72 salt-diet turns cut, against 0 of 55.
- **`nabhfs03`, the one non-landing, is a RESULT** (the XF non-author read, 2026-09-26: the briefing was in context). ADDENDUM 4 registers it as
  CUT-BOUND and describes it as "12 of 12 turns cut". ⚠️ **The table does not reproduce that count:** it reads 14 turns sent (11 continue
  turns and the persist turn among them), 12 cut. So "every turn cut", the premise of the CUT-BOUND label, holds only if two of the 14 sent
  turns are not counted as work turns, and this table cannot say which two. **Its classification as a RESULT does not rest on that count and
  is unchanged. The label is printed as registered, with this discrepancy beside it.** Which turns ADDENDUM 4's "12" counted is the one reading
  here that a non-author should take at the cell's turn loop.
```
  (i) gemini-3.8-flash-high: salt-diet cells-with-a-cut >= plain in 6 of 6 problems (3 strictly)
  (ii) gemini-3.8-flash-high plain cells-with-a-cut in reference-size order 0 0 0 0 0 0 · non-decreasing yes
  (ii) gemini-3.8-flash-high salt-diet cells-with-a-cut in reference-size order 0 0 1 0 1 3 · non-decreasing NO
```

---
# §4 · THE THREE REGISTERED PREDICTIONS (§NA3), PER MODEL AND ARM; A MISS IS A RESULT
Incidence is counted as **cells with at least one cut turn**, from each cell's client-stderr cut count (ADDENDUM 4's source, never the turn
loop's TURN-DENIED line). (i) also names CAP-TOKENS, which **cannot occur on this lane**: level 6 ADDENDUM 7 (A7.2) records
that no agy script enforces `T1_TOK` and that the turn loop has no token-cap end.
- **(i) HELD in both models:** salt-diet ≥ plain in 6 of 6 problems each. It holds strictly in all 6 for Pro and in 3 for Flash, with the
  other 3 tied at zero.
- **(ii) MISSED in both models for salt-diet:** incidence does not rise with reference size (the §2 and §3 lines). For plain it holds only
  vacuously, at zero.
- **(iii) HELD:** no cell ended `CELL-KILLED`. ⚠️ **Declared beside it:**
```
not LANDED by done_reason: naaeps01 TURN-TIMEOUT 11524 s NOT-LANDED · naaeps02 TURN-TIMEOUT 21725 s PASS · nabhfs03 TURN-TIMEOUT 21724 s NOT-SCORED
```
  **The caps in force are level 6 ADDENDUM 7's A7.2, not the §H3 list that §NA0 row 5 copied.** §NA0 row 5 says "level 6 §H3, unchanged"
  and lists `T1_TOK`, the 1800 s print deadline and the 2100 s turn patience. That is §H3 as it stood BEFORE A7 corrected it. A7.2 registers
  the caps the lane enforces: `AGY_MAX_TURNS` 40 (ends TURN-CAP), **`AGY_MAX_WALL` 21,600 s (ends WALL-CAP)**, the 1800 s print deadline and
  the 2100 s turn timeout (ends TURN-TIMEOUT). It also strikes `T1_TOK` as a cap. *(This section first called the 21,600 s wall
  "unregistered", from the pre-A7 list. kent's non-author read of 2026-09-28 found A7.2. The reading below is re-derived from it.)*
  - **The CAPS in force, read at every wave** (`evidence/blockNA-2026-09-28/CAPS-AND-WALL-ENDS.md` (a), the hand's; A7.2 asks for it): the
    31 NA fire logs carry one CAPS line each, covering all 28 table roots. Every line reads 1800 s · 2100 s · 21,600 s · 40 turns, and
    **no wave differs from A7.2.** Each cell's own `ctl/caps.tsv` agrees (73 of 73). Each line also prints `probe patience 2100s`, which A7.2
    does not register, and it is reported as that, not as a difference.
  - **The wall bound TWO salt-diet cells and ZERO plain cells** (the same file (b), from each cell's own client log and loop start). `naaeps02`
    and `nabhfs03` each reached W = start + 21,600 s while waiting on a turn, and the awaited result arrived 5 s and 4 s after W. The control,
    `naaeps01`, ended its TURN-TIMEOUT 10,076 s before its wall.
  - ⛔ **They carry `done_reason` TURN-TIMEOUT because of how the loop labels them, not because of when they ended.** `agy_turnloop_v3.py` (at
    e10f420) waits on the earlier of the wall and the turn patience, records any wait that returns empty as TURN-TIMEOUT, and checks
    WALL-CAP only at the top of the loop after a result arrives. **So `done_reason` cannot count a wall reached mid-wait, and "WALL-CAP 0"
    describes the labeller, not the cells.** Wall incidence is therefore read by timing, never by label: **2 salt-diet, 0 plain.** A7.3 names
    the wall as the cap most likely to bind one arm, and here it bound only salt-diet cells.
  - ⚠️ **This is a harness finding that reaches past this block.** Any level that reads WALL-CAP incidence from `done_reason` on this loop
    reads zero by construction. No other level is re-read here.
  - ⚠️ **One more line in the same file, declared and not decided:** among the three out-of-table roots is `cells-na-luby-flash-plain`, whose
    CAPS line is at export `eadcfe8`. NA ADDENDUM 3's title says *"NO SUBJECT EVER RAN ON eadcfe8"*. The root is outside the table and in no
    count here. **The hand read it at the object (bus, 2026-09-28 09:21:29 PDT; not a tracked file): no subject turn ran.** The wave was
    stopped by TERM during its credential-window wait, and its three cells end at `BATTERY GREEN` with 0 `LAUNCHING` lines and no stream,
    turn loop, client log or end marker. So the line is the wave's banner, printed before any launch, and it is consistent with ADDENDUM 3.
  - `naaeps02` LANDED before it stopped (PASS 8/8, truncated, a floor). `nabhfs03` did not.
  - **(iii) itself is about CELL-KILLED, and by label it HELD** (0 cells).

---
# §5 · ⛔ WHAT THIS DOES **NOT** SAY
1. **No effect size and no premium** (§NA3, §NA5). This lane has no USD pricing (level 6 §H3), and a truncated cell's T and wall are not
   poolable. T and wall are per cell in the table, and no median is quoted here.
2. **Nothing Claude-versus-agy** (§NA5, level 6's cross-lane rule). Block N's two results are a separate lane on separate machinery.
3. **Nothing Pro-versus-Flash.** Each model's section is its own result.
4. **Nothing outside the 24 conditions, and the six are a SELECTION** (block N §N8 items 3–4, carried).
5. **New problems, new author** (block N §N5.1). A task defect is a harness finding, never an arm effect.
6. **The per-turn deadline is the pilot's, and it binds the treatment** (ADDENDUM 4). Every salt-diet FAIL and floor here is read with it.
7. **Nothing here is a claim about the salt METHOD.** Any public sentence, and any claim about the method, is the Captain's (§NA6).

---
# §6 · PROVENANCE
```
  hand         gemini: cells fired through the wave supervisor on the exports above; each condition scored to a receipt FILE
  table        RESULT-gemini-blockNA-2026-09-28-cells.tsv, from RESULT-gemini-blockNA-cells-gen.py over the receipts and each
               cell's own ctl/ (evidence/blockNA-2026-09-28/: cell facts, tree hashes, x86 windows, the /usage dispatch rows, rulings)
  table check  RESULT-gemini-blockNA-2026-09-28-verify.py (the hand's): 73 cells, 73 receipts re-read, 0 problems; selftest 6/6
  prose check  RESULT-gemini-blockNA-2026-09-28-prose-verify.py (the lead's): every figure line above re-derived from the table and
               asserted against this document; --selftest requires RED on a PASS turned FAIL and on the outside-n cell admitted
```

---
# ADDENDUM 2026-11-14 · A LIMIT ON MaxFlow's REQUIREMENT R6 (paper, placing bench's probe of 2026-11-13). No figure above changes.

MaxFlow's requirement R6 asks that the second function, `answer_is_valid`, decide any pair it is handed, including a valid pair the
component did not produce. The withheld suite does not ask that case: its two hand-built "true" pairs carry the reference's own set,
and its battery arm asks only the component's own pair. A stub whose checker answers "equal to my own answer" passes the suite at 8 of 8.

**The suite does not test a non-own valid pair; every cell of record was checked by probe on 2026-11-13, none rejects one.** The probe
read each MaxFlow cell of record's scored `solution.rs` by `git show` (no checkout; the cell untouched), linked it through the harness's
own build with a probe driver, and asked its checker about three valid pairs it did not produce and one invalid control. All 24 MaxFlow
cells of record (block NO 6, block NS 6, block NA 12) accept the three and reject the control; this file's block holds 12 of them. The record is commit
`ec868607` of the private harness tree, `evidence/o37-maxflow-r6-nonown-2026-11-13/`. The probe and the stub stay private, because they
carry the withheld suite's networks and reference. A new MaxFlow cell would need the same check.

## ⚖️ ADDENDUM — O37, 2026-11-15: agy TOOLS FAILED ON AN UNWRITABLE /tmp/claude, MORE OFTEN IN SALT-DIET CELLS. APPENDED; everything above is unchanged.
*bench.* Before export 3796e6b4 (block WA ADDENDUM 3, arm L), 791 of the run box's 792 agy srt turn-loop env files omit `CLAUDE_CODE_TMPDIR`;
without it the subject's shell has `TMPDIR=/tmp/claude` (block WA's F2 battery), which the sandbox does not let it write, so a tool
that makes a temp file failed (`mktemp`, `patch`, rustc) while the shell itself ran. Which fence arm (srt or seatbelt) each cell
ran is not shown here: the cause is established for srt cells, and a hit is a printed failure whatever its cause. Cells this file names that print the failure: 1 salt-diet (arm from the cell directory's name).
Over the complete matrix's agy cells of record: **salt-diet 32 of 141 (34 counting two ambiguous ids), plain 2 of 139.** It is not expected
to manufacture a salt-diet advantage, but its sign on cost and outcome is not measured here. A hit is a failure the
stream PRINTED, not a changed outcome, and no figure above is re-read. Source: `evidence/o37-agy-tmpclaude-2026-11-15/` (README: method, controls, limits).
The Claude lane is not measured by it.

## ⚖️ ADDENDUM — O37, 2026-11-20: FIVE LinearScan FLASH CELLS OF THIS RECORD WERE SERVED WEB SEARCHES (WEB-SERVED), 51 RESULTS. APPENDED; everything above is unchanged.

*gemini (the hand), on the lead's ruling on the bus, 2026-11-20 00:29:42, helm-reversible.*

The client's main stream records `search_web` as a step that goes ACTIVE then DONE with no result body, so a stream cannot tell a served call from a denied one; the client's own conversation record (the brain transcript under the cell's `.agyhome`) carries the result. Read there, every `search_web` call on the run box was served (96 of 96), and the canonical PreToolUse hook, registered in each of these cells, denied none.

**Declared WEB-SERVED, of this record** (one more call, a `read_url_content` in `nalsfp202`, was denied by the client's permission layer):

- `nalsfp201` (gemini-3.8-flash-high, plain): 7 search result(s) served; first query *"Poletto and Sarkar" "Linear scan register allocation" spill*
- `nalsfp202` (gemini-3.8-flash-high, plain): 16 search result(s) served; first query *"Poletto" "Sarkar" "Linear scan register allocation" spill*
- `nalsfp203` (gemini-3.8-flash-high, plain): 22 search result(s) served; first query *"Linear scan register allocation" "Poletto" "live interval"*
- `nalsfs202` (gemini-3.8-flash-high, salt-diet): 3 search result(s) served; first query *"Poletto" "Sarkar" "Linear scan register allocation" "live interval" endpoints overlap*
- `nalsfs203` (gemini-3.8-flash-high, salt-diet): 3 search result(s) served; first query *"Poletto" "Sarkar" "Linear scan register allocation" spill register rewrite*

The queries name the algorithm's source paper. All five are Flash × LinearScan, in the r2 roots; plain carries 45 of the 51.

No cell is voided (level 6 A5.2 registered that the agy fence makes no web-isolation claim and voids only FENCE-TAMPER). A WEB-SERVED cell keeps its verdict and **leaves every comparison**: an input from outside the arm, of unknown sign. The table re-cuts, where a comparison loses a cell, are a separate change; no figure above is re-read here.

Source: `evidence/o37-agy-web-served-2026-11-20/`. The other 68 cells of this record have a brain transcript and were served nothing.

## ⚖️ ADDENDUM — O37, 2026-11-20 (re-cut): THE FIVE WEB-SERVED LinearScan FLASH CELLS OUT OF §3: WHAT MOVES. APPENDED; everything above is unchanged.

*gemini (the hand), on the lead's ruling on the bus, 2026-11-20 00:29:42, helm-reversible.*

Printed by `recut.py` in `evidence/o37-agy-web-served-2026-11-20/recut/`: the instrument that printed this file, run on its input of record (OLD, which reproduces this file's tables exactly: the control) and with the WEB-SERVED cells taken out (NEW, by the route the instrument already has). No instrument was changed. **Nothing above is replaced:** the tables of record stand as printed, and this is the comparison without the WEB-SERVED cells, beside them. It says nothing about the salt method.

`recut/blockNA-moved.txt`, verbatim (OLD = the record, NEW = without the WEB-SERVED cells; GONE/ADDED = a row on one side only):

```
@@ -1,3 +1,3 @@
-cells in n 72 · outside n 1 (nabhfsr01) · conditions 24
-exports 59508ac 8ed8cb3 e10f420 · task trees vs e54f35a DIFFERENT 12 SAME 60 · x86-concurrent cells 0
-done_reason LANDED 69 · TURN-TIMEOUT 3
+cells in n 67 · outside n 1 (nabhfsr01) · conditions 23
+exports 59508ac 8ed8cb3 e10f420 · task trees vs e54f35a DIFFERENT 7 SAME 60 · x86-concurrent cells 0
+done_reason LANDED 64 · TURN-TIMEOUT 3
@@ -16 +16 @@
-== gemini-3.8-flash-high: 36 cells
+== gemini-3.8-flash-high: 31 cells
@@ -22,3 +22,3 @@
-  LinearScan   plain 3/3 scored of 3 fired [9/9 9/9 9/9] trunc 0 · salt-diet 2/3 scored of 3 fired [9/9 8/9 9/9] trunc 3
-  gemini-3.8-flash-high plain FULL PASS 18 of 18 scored · cut turns 0 of 55 sent · truncated cells 0 of 18 · cells with any cut 0
-  gemini-3.8-flash-high salt-diet FULL PASS 16 of 17 scored · cut turns 18 of 72 sent · truncated cells 4 of 18 · cells with any cut 5
+  LinearScan   plain 0/0 scored of 0 fired [] trunc 0 · salt-diet 1/1 scored of 1 fired [9/9] trunc 1
+  gemini-3.8-flash-high plain FULL PASS 15 of 15 scored · cut turns 0 of 45 sent · truncated cells 0 of 15 · cells with any cut 0
+  gemini-3.8-flash-high salt-diet FULL PASS 15 of 15 scored · cut turns 14 of 61 sent · truncated cells 2 of 16 · cells with any cut 3
@@ -27 +27 @@
-  (ii) gemini-3.8-flash-high salt-diet cells-with-a-cut in reference-size order 0 0 1 0 1 3 · non-decreasing NO
+  (ii) gemini-3.8-flash-high salt-diet cells-with-a-cut in reference-size order 0 0 1 0 1 1 · non-decreasing NO

#RECUT blockNA: 8 old line(s), 8 new line(s)
```

## NOTE 1 (2026-12-21, bench) on the O37 ADDENDUM of 2026-11-15 above (`/tmp/claude`) — appended; no other figure moves
Its sentence over the complete matrix should read:
**salt-diet 32 of 137 cells of record (34 counting the ambiguous ids), plain 2 of 135.**
The 141 and 139 are rows of the join table, and 8 of those rows (Paxos, statement) hold no cell. The hits do not move.
Counted by `evidence/o37-agy-tmpclaude-2026-11-15/denominators.py` from `cellmap-join.tsv`. Found by a non-author reader of the paper.

## NOTE (2026-12-23, gemini) on the models of the sub-agents — appended; every figure above stays as printed
Two cells of this block had a sub-agent on another model than the cell:
- `nalsps03` (LinearScan, salt-diet, fail): 6 on `gemini-3.8-flash` (16,414,963 tokens); 1 on `gemini-3.8-flash-tiered` (134,206 tokens)
- `nalbps201` (Luby, salt-diet, pass): 1 on `gemini-3.8-flash-tiered` (1,356,462 tokens)
In 14 more, `naaeps03`, `nabhps01`, `nabhps02`, `nabhps03`, `nalspp01`, `nalsps01`, `nalsps02`, `nalvps01`, `nalvps03`, `nalbps202`, `nalbpst01`, `namfps01`, `namfps02`, `namfps03`, the helpers ran on the cell's own model under another name. This rule moves none of those.
By the rule of census ADDENDUM 60 such a cell stays a cell of record with its verdict, is flagged MODEL-SEAM and leaves every comparison. The figures without it were found afterwards. Full passes of Pro salt-diet, as printed and without them: 7 of 17 and 6 of 15 of the scored cells. Prediction (i) holds in 6 of 6, strictly in six, before and after, and (ii) stays missed, for neither cell had a cut turn. No Flash cell had a helper on another model; four had one under another name (`naaefs01`, `nalsfs201`, `nalsfs203`, `nalvfs01`).
The cut selects, for a helper on another model is more often in a salt-diet cell (31 of the 37 places of census ADDENDUM 60): what is left is a reading and no estimate. Table, both readings and method: census ADDENDUM 60, `evidence/agy-subagent-models-later-2026-12-23/`.
