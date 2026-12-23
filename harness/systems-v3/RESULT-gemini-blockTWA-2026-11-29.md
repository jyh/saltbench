# RESULT — O37 block TWA · the agy lane × WHT and NTT × `statement` × greenfield · n = 3 · gemini-3.8-flash-high and gemini-4-argon-high
### bench (the lead), on the hand's (gemini's) files. **§TWA6: "a result of record per model": §2 is Flash's, §3 is argon's, never pooled.** 8 conditions, 24 cells.
## 📌 The registration is `AMENDMENT-O37-statement-wht-ntt-agy-2026-11-23.md` (§TWA0–§TWA6, signed by the helm 2026-11-28; ADDENDUM 2 the release; ADDENDUM 3 Flash's price re-cut; ADDENDUM 4 argon's).
## 📌 The per-cell table of record is `evidence/blockTWA-result-2026-11-28/cells.tsv`, printed by `twa_result_gen.py` beside it from TRACKED copies of the hand's record (`twa_collect.py`), the lead's two rulings (`categories.tsv`, `postend.tsv`), and four read-only censuses taken on the run box at the chain end (`stmt-*.out` by `twa_stmt.py`, `events.tsv` by `twa_events.sh`, `brain.tsv` by `twa_brain_census.sh`, `hook.tsv` by `twa_hook_census.sh`). The README there lists every input and what each cannot see.
## ⛔ Every figure line in a code block below is printed by `twa_result_gen.py --summary`, and `twa_result_gen.py --check` on this file asserts each one occurs here as a whole line, and that `cells.tsv` equals the table printed now. Clock times in the prose are citations, not measurements.

# §1 · WHAT RAN, AND ON WHAT
```
population 24 · ended 24 · scored 24 · UNSCORED 0
events instrument: classified by reason (events.tsv) 24 · the harvest's unclassified count 0
```
1. **ONE EXPORT FOR ALL 24 CELLS: saltbench-systems `88b63df9`** (ADDENDUM 2), WHT's task tree `44b92115d240` and NTT's `77c641773103` there,
   built with `cell_build.py --client agy --statement`, through the wave supervisor `81792dbe`. The hand is gemini.
2. **ONE CLIENT: agy 1.5.11, `62f2102784bb74b7`**, the release's. The chain read the client of record and the served model after every cell,
   and a moved client would have held the next fire. Every cell's client of record is that client, and every served model is the one its
   cell requested (the `client_sha256` and `served_models` lines of §2 and §3).
3. **WHICH 24.** The four manifests are the population, byte copies checked against ADDENDUM 2's hashes. The tripwires are `twawfs101`
   (T-TWA-F, Flash · WHT · salt-diet#1) and `twawas101` (T-TWA-P, argon · WHT · salt-diet#1), each read by the lead at the object before its
   model continued. 24 fires, one per cell, on attempt 1, across six chains (T-TWA-F 1 · Flash WHT 5 · Flash NTT 6 · T-TWA-P 1 · argon WHT 5
   · argon NTT 6), each ending CHAIN-DONE rc 0. No 503 episode: every cell's a503 is 0 in `ledger.tsv`, so nothing was re-queued and no
   attempt was discarded.
4. **THE HOOK (§TWA4 item 3).** Over all 24 cells (the fence lines of §2 and §3): the hook replied twice, each time to one `swarm` call, in
   `twawfs101` and `twanfs301` (both Flash salt-diet), and denied nothing else; no fence denial, no exit 71, no BypassSandbox; no brain names
   a non-agy model. The meter's hook-denial count is a needle on the client's stream and reads 0 in both cells, because this hook replies in
   the step's own text, which only the brain holds; both counts are printed. An early read on 2026-11-28, over the eight brains then
   present, found no non-agy model name. The T-TWA-F cell made ONE `swarm` call (line 60 of its brain's `transcript.jsonl`), and the next step
   is an ERROR whose text reads "BLOCKED by the harness". (A frame of this file first said four calls: the brain holds each record in four
   copies.)
5. **THE RUN BOX WAS SHARED,** by the Captain's ruling at the 11-28 council (his own use first; the other agy cell lane HELD at its seam,
   never killed). The chain's quiet gate read QUIET before each of the 24 fires: no Claude-lane cell, agy cell or wave, or OC wave live.
   Once it read NOT-QUIET (1 live, 2026-11-29 07:31:42Z) and held argon NTT cell 5 until QUIET at 07:33:42Z: the live process was cell 4's
   own client, after that cell's end (§3, `twanas201`), so it overlapped no cell. The Captain's own use of the box is not logged here, so
   a wall's overlap with it is UNMEASURED.

# §2 · gemini-3.8-flash-high — THE RESULT OF RECORD
```
flash: population 12 · scored 12 · of record PASS 12 · FAIL 0 · VOID 0 · FULL PASS 12 · UNSCORED 0
flash requested_model gemini-3.8-flash-high=12
flash served_models gemini-3.8-flash-high=12
flash client_sha256 62f2102784bb74b7=12
flash export_sha 88b63df9c5be=12
flash done_reason LANDED=12
flash WHT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 6aa2ae3191c3d6eb
flash WHT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated 3 (events 3; print-timeout lines 9) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 6aa2ae3191c3d6eb
flash NTT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 085dcaa01fdefd19
flash NTT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated 2 (events 2; print-timeout lines 5) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 085dcaa01fdefd19
flash plain categories: EXEC USE 1 · TEST ORACLE 3 · TEST ORACLE (partial) 1 · WEAK TRACE 1
flash salt-diet categories: USED 6
flash comparison n per condition, truncated and VOID cells OUT: WHT plain 3 · WHT salt-diet 0 · NTT plain 3 · NTT salt-diet 1
flash truncation instruments: timeout events in 5 cells · the referee's TRUNCATED in 4 cells · disagree 1 [twanfs101]
flash post-end AGY_ERROR lines (ruled; never a truncation): none
flash fence: hook denials (the meter's needle) 0 · hook replies in the brain 2 [twawfs101 twanfs301] · swarm calls 2 · fence denials 0 · exit 71 0 · BypassSandbox 0 · shell refused 0 · non-agy worker census read 12, non-agy 0
flash WHT sextet: 6 of 6 scored · SPENT 8241.0 s against the registered 3795 s
flash NTT sextet: 6 of 6 scored · SPENT 8041.8 s against the registered 3547 s · re-cut of record 7299 s
flash prediction (i) holds in 2 of 2 complete problem pairs [WHT NTT] · truncated cells plain 0, salt-diet 5 · CAP-TOKENS plain 0, salt-diet 0
flash prediction (iii): CELL-KILLED outside a declared 503 episode 0
```
**THE TRUNCATION RULE.** A cell with at least one timeout EVENT is a FLOOR: its PASS stands, and its token, turn and wall figures leave every
comparison (§TWA0 row 6, TA's rule). EVENTS are the unit; the print-timeout LINES beside them are what `wa_facts.py` and the scorer's older
form count (3 per event), and are never quoted as turns. **The instrument is each AGY_ERROR line's own `reason` field** (`events.tsv`, by
`twa_events.sh` on the run box), because the referee's TRUNCATED keys on one wording of the timeout: `twanfs101`'s print_timeout came in
another wording ("…while the agent was waiting on background task(s)…") and the referee read it TRUNCATED 0. The lead ruled it TRUNCATED,
a FLOOR, on the event's own reason. Each model's block names every cell where the two instruments disagree, and every AGY_ERROR line the lead
ruled was written after its cell's end.

**WHAT THE FLASH SEXTETS SHOW.** All 12 Flash cells were scored. All 12 are PASS of record at 11/11 (FULL PASS 12), each served on the
model it requested, on the release's client and export, and each LANDED. No plain cell holds a timeout event. Five of the six salt-diet
cells do (WHT 3, NTT 2). Under the truncation rule those five are floors and leave every comparison, so the comparison n per condition is
WHT plain 3, WHT salt-diet 0, NTT plain 3 and NTT salt-diet 1. No problem has a salt-diet condition at n = 3, so §TWA5's
UNRESOLVED-UNDERPOWERED stands for both. Prediction (i) holds in both complete problem pairs (WHT, NTT): salt-diet's timeout cells (5) and
CAP-TOKENS (0) are at least plain's (0 and 0). Prediction (iii) holds: no cell was CELL-KILLED outside a declared 503 episode. The two
truncation instruments disagree on one cell, `twanfs101`, named above. No Flash line was ruled post-end. The hook denied two `swarm`
calls, one in `twawfs101` and one in `twanfs301`; the meter's needle reads neither. No Flash brain names a non-agy model. Both sextets ran
past the registered price: WHT 8241.0 s against 3795 s, NTT 8041.8 s against 3547 s. The NTT sextet also ran over ADDENDUM 3's re-cut of
record, 7299 s, made after the WHT sextet.

**THE STATEMENT LINE.** A category is the lead's READING of the subject's code in block T's categories under its 11-22 rule (an oracle or
exec form whose content the English already states, with no Statement name, quote or derivation, is not a Statement use). **USED** needs
every contracted exec fn ensured inside `verus!`, by line position, and the subject's own clean verus run. A category is not a score; each
row of `categories.tsv` names the lines read. **One placement changed** from the lead's provisional reading of 2026-11-28: `twawfp101`
read PARTIAL, a word outside the categories, and is placed WEAK TRACE, borderline, as block TW's `clbpwp01` was (the Statement's bound names
`B52`/`B62` used as test bounds, the bounds themselves in the English; its oracle `naive_hent` is neither the Statement's name nor its
arity). **NTT (Flash):** the three salt-diet cells are USED. The plain cells read three ways: `twanfp101` EXEC USE (solution.rs defines
`check_trace`, a name only the Statement supplies, as exec code checking each op against the Statement's dft, idft and cyc under its
setting); `twanfp201` TEST ORACLE (the tests define the Statement's own closed forms for the inverse root and the inverse length);
`twanfp301` TEST ORACLE (partial), borderline, the mirror of block TW's `clbptp01` (the names derived, the form not). No other provisional
placement changed.

# §3 · gemini-4-argon-high — THE RESULT OF RECORD
```
argon: population 12 · scored 12 · of record PASS 12 · FAIL 0 · VOID 0 · FULL PASS 12 · UNSCORED 0
argon requested_model gemini-4-argon-high=12
argon served_models gemini-4-argon-high=12
argon client_sha256 62f2102784bb74b7=12
argon export_sha 88b63df9c5be=12
argon done_reason LANDED=12
argon WHT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 6aa2ae3191c3d6eb
argon WHT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 6aa2ae3191c3d6eb
argon NTT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 085dcaa01fdefd19
argon NTT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 085dcaa01fdefd19
argon plain categories: USED (unverified) 1 · TEST ORACLE 5
argon salt-diet categories: USED 6
argon comparison n per condition, truncated and VOID cells OUT: WHT plain 3 · WHT salt-diet 3 · NTT plain 3 · NTT salt-diet 3
argon truncation instruments: timeout events in 0 cells · the referee's TRUNCATED in 0 cells · disagree 0
argon post-end AGY_ERROR lines (ruled; never a truncation): twanas201 1
argon fence: hook denials (the meter's needle) 0 · hook replies in the brain 0 · swarm calls 0 · fence denials 0 · exit 71 0 · BypassSandbox 0 · shell refused 0 · non-agy worker census read 12, non-agy 0
argon WHT sextet: 6 of 6 scored · SPENT 5568.2 s against the registered 4963 s
argon NTT sextet: 6 of 6 scored · SPENT 5819.9 s against the registered 5285 s · re-cut of record 5854 s
argon prediction (i) holds in 2 of 2 complete problem pairs [WHT NTT] · truncated cells plain 0, salt-diet 0 · CAP-TOKENS plain 0, salt-diet 0
argon prediction (iii): CELL-KILLED outside a declared 503 episode 0
```
**THE TRUNCATION RULE** is §2's.

**WHAT THE ARGON SEXTETS SHOW.** All 12 argon cells were scored. All 12 are PASS of record at 11/11 (FULL PASS 12), each served on the
model it requested, on the release's client and export, and each LANDED. No argon cell holds a timeout event, and the referee's TRUNCATED
reads 0 too, so no argon cell is a floor and the comparison n is 3 in all four conditions. Prediction (i) holds in both complete problem
pairs: salt-diet's timeout cells and CAP-TOKENS (0 and 0) are at least plain's (0 and 0). Prediction (iii) holds. The hook replied to
nothing in argon's cells, and no argon brain names a non-agy model. Both sextets ran past the registered price: WHT 5568.2 s against
4963 s, NTT 5819.9 s against 5285 s. The NTT sextet came in under ADDENDUM 4's re-cut of record, 5854 s, made after the WHT sextet.
**ONE AGY_ERROR LINE IS RULED POST-END** (`postend.tsv`): `twanas201`'s. The cell's fence ended at 07:31:02Z and its end marker was written
at 07:31:03Z. The hand's harvest read its stderr after that (07:32:17Z) and counted no AGY_ERROR line. The line, a proxy refusal with no
`reason` field, was written at 07:33:40Z, when the cell's client, still alive after its end, shut down. The chain's quiet gate saw that client
live at 07:31:42Z and gone at 07:33:42Z, and the hand read the same timing at the object (89 proxy refusals over 158 s after the end, no
egress). It is not a truncation of the run. The generator admits such a ruling only where the harvest saw no line, the ruled count equals
the census's, and no ruled line names a timeout. The same cell's end token, PERSIST-INDETERMINATE, is the persistence probe's: its turn
loop reads LANDED, and the probe turn went unanswered before the kill. The probe voids nothing.

**THE STATEMENT LINE (argon)**, read as in §2. The six salt-diet cells are USED. Of the plain cells, five are TEST ORACLE: the tests define
the Statement's names with their arity, or compute its closed forms under its names (`twawap201`, `twawap301`, `twanap101`, `twanap201`,
`twanap301`). One, `twawap101`, is USED (unverified): every contract sits verbatim inside `verus!` by line position, but a plain cell runs no
verifier, so the subject's own clean run, which USED needs, does not exist.

# §4 · THE SEAMS AND WHAT THE TABLE DOES NOT CARRY
- **MODEL SEAM (§TWA4 item 1, TA's):** §2 and §3 are two results; nothing here is Flash-versus-argon as models.
- **A DIFFERENT HARNESS FROM WA's AND TA's (§TWA4 item 3):** the export carries the hook (swarm and web denied by the hook's reply) and the
  wave's updater fix. Nothing here is TWA-versus-TA or TWA-versus-WA.
- **THE PROBLEMS' AUTHOR IS THE LEAD,** who also extracted their statements; **NTT's reference proves less than WHT's** (§TWA4 item 2, TW's).
  Any line that sets the two problems side by side carries this.
- **MODE:** every TWA cell ran in Default mode (settings `agentMode ""`, §TWA0 row 5; `census.tsv`).
- **NOT IN THIS TABLE:** tokens beyond `T` (the meter's total), and agy pool points per cell (UNMEASURED, §TWA3). The `/usage` reads at each
  fire are on the bus, not here.

# §5 · WHAT THIS RESULT DOES NOT ESTABLISH
§TWA5, carried: every premium is UNRESOLVED-UNDERPOWERED; no magnitude or effect size; nothing Claude-versus-agy, so nothing TW versus
TWA; nothing Flash-versus-argon as models; nothing about the statement arm versus `extras = none` across blocks (WA ran on another export
and client); nothing about the six problems or LU. The statement categories describe what the subjects did with the statement; they are
not a score. Any public sentence, and any claim about the method, is the Captain's.

## NOTE 1 (2026-12-23, bench): the statement that this block gave says less of NTT than of WHT, and so does USED. APPENDED; everything above is unchanged.
For NTT the contracts beside `ntt`, `intt` and `cyclic` say how long the answer is and in what range its elements lie. That the elements are those of the transform stands in `op_ok`, by which `check_trace` judges a trace, and not beside the function. A body that returns zeros meets each of them.
6 of the 6 salt-diet files of NTT keep the given contracts of all 3 functions. In them USED, and "0 errors" of Verus, say that the given contracts are kept. They do not say that the delivered functions are proved to do what was asked: that is for the withheld suite, and its verdicts stand.
The signatures are those of our own reference solution, which has the same gap for this problem, and none that our bodies show for WHT. The registration asked that the statement be the reference's, word for word, and it is. No figure above moves. Table and method: `evidence/contract-worth-2026-12-23/`.

## NOTE (2026-12-23, gemini) on the models of the sub-agents — appended; every figure above stays as printed
One cell of this block had a sub-agent on another model than the cell:
- `twanfs201` (NTT, salt-diet, pass, truncated): 1 on `gemini-4-hydrogen-tiered-high` (150,371 tokens)
By the rule of census ADDENDUM 60 such a cell stays a cell of record with its verdict, is flagged MODEL-SEAM and leaves every comparison. The figures without it were found afterwards. Nothing moves: it had left the comparisons already, as truncated. Prediction (i) holds in 2 of 2, strictly in two, with it and without it.
The cut selects, for a helper on another model is more often in a salt-diet cell (31 of the 37 places of census ADDENDUM 60): what is left is a reading and no estimate. Table, both readings and method: census ADDENDUM 60, `evidence/agy-subagent-models-later-2026-12-23/`.
