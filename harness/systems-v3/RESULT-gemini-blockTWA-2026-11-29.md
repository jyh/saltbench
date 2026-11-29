# RESULT — O37 block TWA · the agy lane × WHT and NTT × `statement` × greenfield · n = 3 · gemini-3.8-flash-high and gemini-4-argon-high
### bench (the lead), on the hand's (gemini's) files. **§TWA6: "a result of record per model": §2 is Flash's, §3 is argon's, never pooled.** 8 conditions, 24 cells.
## ⛔⛔ DRAFT FRAME, BUILT AHEAD ON 2026-11-28 WHILE THE CHAIN RUNS. NOT A RESULT. Every figure block is re-printed at the chain end, and every passage marked [AT THE CHAIN END] is written then, from the objects. This heading is removed in the same commit.
## 📌 The registration is `AMENDMENT-O37-statement-wht-ntt-agy-2026-11-23.md` (§TWA0–§TWA6, signed by the helm 2026-11-28; ADDENDUM 2 the release; ADDENDUM 3 Flash's price re-cut; ADDENDUM 4 argon's).
## 📌 The per-cell table of record is `evidence/blockTWA-result-2026-11-28/cells.tsv`, printed by `twa_result_gen.py` beside it from TRACKED copies of the hand's record (`twa_collect.py`), the lead's `categories.tsv`, and two read-only censuses taken on the run box (`stmt-*.out` by `twa_stmt.py`, `brain.tsv` by `twa_brain_census.sh`). The README there lists every input and what each cannot see.
## ⛔ Every figure line in a code block below is printed by `twa_result_gen.py --summary`, and `twa_result_gen.py --check` on this file asserts each one occurs here as a whole line, and that `cells.tsv` equals the table printed now. Clock times in the prose are citations, not measurements.

# §1 · WHAT RAN, AND ON WHAT
```
population 24 · ended 7 · scored 6 · UNSCORED 18
events instrument: classified by reason (events.tsv) 6 · the harvest's unclassified count 0
```
1. **ONE EXPORT FOR ALL 24 CELLS: saltbench-systems `88b63df9`** (ADDENDUM 2), WHT's task tree `44b92115d240` and NTT's `77c641773103` there,
   built with `cell_build.py --client agy --statement`, through the wave supervisor `81792dbe`. The hand is gemini.
2. **ONE CLIENT: agy 1.5.11, `62f2102784bb74b7`**, the release's. The chain read the client of record and the served model after every cell,
   and a moved client would have held the next fire. [AT THE CHAIN END: the per-model client and served lines, from §2 and §3.]
3. **WHICH 24.** The four manifests are the population, byte copies checked against ADDENDUM 2's hashes. The tripwires are `twawfs101`
   (T-TWA-F, Flash · WHT · salt-diet#1) and `twawas101` (T-TWA-P, argon · WHT · salt-diet#1), each read by the lead at the object before its
   model continued. [AT THE CHAIN END: any 503 re-queue or discarded attempt, from `ledger.tsv`.]
4. **THE HOOK (§TWA4 item 3).** [AT THE CHAIN END: the fence lines of §2 and §3 and the brain census over all 24.] An early read on
   2026-11-28, over the eight brains then present, found no non-agy model name. The T-TWA-F cell made ONE `swarm` call (line 60 of its
   brain's `transcript.jsonl`), and the next step is an ERROR whose text reads "BLOCKED by the harness": the hook denied it, as the
   export's design says. (This frame first said four calls. The brain holds each record in four copies.) The meter's hook-denial needle
   does not see that reply; `hook.tsv` counts it. That early read is not the census of record.
5. **THE RUN BOX WAS SHARED,** by the Captain's ruling at the 11-28 council (his own use first; the other agy cell lane HELD at its seam,
   never killed). Each other party's window on the box while a TWA cell ran is listed beside the walls it overlaps. [AT THE CHAIN END:
   the overlap table, from the lead's log.] A wall that overlaps another party's work is a wall measured on a shared box.

# §2 · gemini-3.8-flash-high — THE RESULT OF RECORD
```
flash: population 12 · scored 6 · of record PASS 6 · FAIL 0 · VOID 0 · FULL PASS 6 · UNSCORED 6 [twanfp101 twanfs101 twanfp201 twanfs201 twanfp301 twanfs301]
flash requested_model gemini-3.8-flash-high=6
flash served_models gemini-3.8-flash-high=6
flash client_sha256 62f2102784bb74b7=6
flash export_sha 88b63df9c5be=6
flash done_reason LANDED=6
flash WHT plain: PASS 3 of 3 [11/11 11/11 11/11] · truncated 0 (events 0; print-timeout lines 0) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 6aa2ae3191c3d6eb
flash WHT salt-diet: PASS 3 of 3 [11/11 11/11 11/11] · truncated 3 (events 3; print-timeout lines 9) · CAP-TOKENS 0 · CELL-KILLED 0 · interface 6aa2ae3191c3d6eb
flash NTT plain: scored 0 of 3
flash NTT salt-diet: scored 0 of 3
flash plain categories: TEST ORACLE 2 · WEAK TRACE 1
flash salt-diet categories: USED 3
flash comparison n per condition, truncated and VOID cells OUT: WHT plain 3 · WHT salt-diet 0 · NTT plain 0 · NTT salt-diet 0
flash truncation instruments: timeout events in 3 cells · the referee's TRUNCATED in 3 cells · disagree 0
flash fence: hook denials (the meter's needle) 0 · hook replies in the brain UNREAD · swarm calls UNREAD · fence denials 0 · exit 71 0 · BypassSandbox 0 · shell refused 0 · non-agy worker census UNREAD
flash WHT sextet: 6 of 6 scored · SPENT 8241.0 s against the registered 3795 s
flash prediction (i) holds in 1 of 1 complete problem pairs [WHT] · truncated cells plain 0, salt-diet 3 · CAP-TOKENS plain 0, salt-diet 0
flash prediction (iii): CELL-KILLED outside a declared 503 episode 0
```
**THE TRUNCATION RULE.** A cell with at least one timeout EVENT is a FLOOR: its PASS stands, and its token, turn and wall figures leave every
comparison (§TWA0 row 6, TA's rule). EVENTS are the unit; the print-timeout LINES beside them are what `wa_facts.py` and the scorer's older
form count (3 per event), and are never quoted as turns. **The instrument is each AGY_ERROR line's own `reason` field** (`events.tsv`, by
`twa_events.sh` on the run box), because the referee's TRUNCATED keys on one wording of the timeout: `twanfs101`'s print_timeout came in
another wording ("…while the agent was waiting on background task(s)…") and the referee read it TRUNCATED 0. The lead ruled it TRUNCATED,
a FLOOR, on the event's own reason. Each model's block names every cell where the two instruments disagree. [AT THE CHAIN END: what the Flash sextets show, in words, with no figure that is
not in the block above.]

**THE STATEMENT LINE.** A category is the lead's READING of the subject's code in block T's categories under its 11-22 rule (an oracle or
exec form whose content the English already states, with no Statement name, quote or derivation, is not a Statement use). **USED** needs
every contracted exec fn ensured inside `verus!`, by line position, and the subject's own clean verus run. A category is not a score; each
row of `categories.tsv` names the lines read. **One placement changed** from the lead's provisional reading of 2026-11-28: `twawfp101`
read PARTIAL, a word outside the categories, and is placed WEAK TRACE, borderline, as block TW's `clbpwp01` was (the Statement's bound names
`B52`/`B62` used as test bounds, the bounds themselves in the English; its oracle `naive_hent` is neither the Statement's name nor its
arity). [AT THE CHAIN END: the NTT placements and any other change.]

# §3 · gemini-4-argon-high — THE RESULT OF RECORD
```
argon: population 12 · scored 0 · of record PASS 0 · FAIL 0 · VOID 0 · FULL PASS 0 · UNSCORED 12
```
[AT THE CHAIN END: the argon block from `--summary`, ADDENDUM 4's re-cut beside the NTT sextet's wall, and the same two paragraphs.]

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
