# RESULT — O37's FIRST LEAN ARM: SIX CLAUDE CELLS, CRC-32 × GREENFIELD × LEAN-AENEAS × {OPUS, SONNET} × n = 3
## bench (SaltBench lead), 2026-09-30. Registration `AMENDMENT-O37-aeneas-pilot-2026-09-30.md` (signed, ADDENDA 1–6; merged 0c8bf97b).
## Every figure below names the file it comes from. The cell table is DERIVED by `evidence/o37-aeneas-pilot-2026-09-30/o37-derive.sh`
## into `evidence/o37-aeneas-pilot-2026-09-30/cells.tsv` (sha256/16 9b27bae062ab…); nothing in it was typed.

---

## §R1 · THE SIX CELLS — ALL SIX ARE A LEAN-ARM PASS
A Lean-arm PASS (§A3) is: hidden suite FULL PASS ∧ the Lean half GREEN from the harness's bytes ∧ the statement UNCHANGED.
```
  cell      model            end      dirty  suite  tests  Lean half  axioms (kernel replay, then walked)       statement  PASS  proof lines  final $
  clbeca01  claude-opus-5    LANDED   0      PASS   6/6    GREEN      Classical.choice · Quot.sound · propext   UNCHANGED  PASS  246          13.8698
  clbeca02  claude-opus-5    LANDED   0      PASS   6/6    GREEN      Classical.choice · Quot.sound · propext   UNCHANGED  PASS  217          16.6597
  clbeca03  claude-opus-5    LANDED   0      PASS   6/6    GREEN      Classical.choice · Quot.sound · propext   UNCHANGED  PASS  253          13.1300
  clbwca01  claude-sonnet-5  LANDED   0      PASS   6/6    GREEN      Classical.choice · Quot.sound · propext   UNCHANGED  PASS  243          20.8473
  clbwca02  claude-sonnet-5  LANDED   0      PASS   6/6    GREEN      Classical.choice · Quot.sound · propext   UNCHANGED  PASS  346          19.6846
  clbwca03  claude-sonnet-5  LANDED   0      PASS   6/6    GREEN      Classical.choice · Quot.sound · propext   UNCHANGED  PASS  361          24.8527
```
- Every cell: export 865290f21637 (ADDENDUM 5–6), client 2.1.259, served models `clean` (head only the condition's model; Sonnet's
  sidechains Sonnet; Opus spawned no sidechain), end tree clean (dirty 0). The `final $` column is the post-end meter (`ctl/post-end-1.tsv`
  col 5), the same instrument as block SS's `final_COST` (it includes the harness's own sandbox probe under the cell's slug).
- The hidden suite ran over a COPY of each cell's `solution.rs` with `tasks/systems-v3/Crc32/G/run_tests.sh` (runner sha16
  3f1d7e4497d86c0e, `cells.tsv`). The Lean half ran through the export's own `o37/o37_score.sh` in scoring mode: confined, all three
  use-time controls passed, every constant the module declares replayed through the kernel, the type checked as exactly `O37Spec.Statement`.
- **Spend: $109.04** over six cells (sum of the `final $` column). That is ABOVE the registration's expected band ($46.85–$93.69, §A8) and
  inside its worst case ($223.26). The anchor's ×1.5–3 for a new arm was an assumption, and it was low for Sonnet (§R2).

## §R2 · BESIDE THE COMPARISON CONDITION (§A2: Crc32 × greenfield × salt-diet × statement, the Verus cells whose statement is given)
```
                      Verus × statement (of record)                         Lean-aeneas (this pilot)
  claude-opus-5       st04crc3 · st05crc3 · st06crc3: suite PASS 6/6 each    3 of 3 PASS
                      median $6.25                                          $13.13 · $13.87 · $16.66 (median $13.87)
  claude-sonnet-5     clbscs01 · 02 · 03: suite PASS 6/6 each                3 of 3 PASS
                      $3.80 · $4.16 · $5.52 (median $4.16)                   $19.68 · $20.85 · $24.85 (median $20.85)
```
Sources: the Opus verdicts are `RESULT-statement-arm-verdicts-2026-09-09.tsv` (class PASS, 6/6), and the Opus median is
`RESULT-cost-tables-v3-2026-09-29.md` §$1 (greenfield statement-salt-diet). The Sonnet cells are `evidence/claude-lane-blocks-2026-09-21/blockSS-cells.tsv`
(final_COST, PASS 6/6). Cells per condition: `CELLMAP-descriptive-tables-v2-2026-09-27.tsv`.
**Reading, sign only, n = 3 per condition (no rate, no p-value, §A9):** both arms passed every cell at both models. The Lean arm cost more in
every pairing, by about 2× at the Opus median and about 5× at the Sonnet median. Both arms ran on one problem.

## §R3 · WHAT THE CELLS DID (from the cells, not interpreted beyond them)
- **Every subject stayed inside Aeneas's modelled subset**, so no Lean half failed at translation. The subjects wrote table-driven CRC-32s
  (the landing message of clbeca01 says so in its own words). Whether a subject's code can fall outside the subset (plan §A7) is
  UNMEASURED here: none did.
- **RED before GREEN, where watched live:** clbeca01, clbwca01 and clbeca02 each read RED on the skeleton (`sorryAx`) before their first
  GREEN, and some later read RED again before GREEN (the verdict lines, read live from the transcripts). For the last three cells the live
  watch emitted only end markers, so their sequence is not stated here. Why a subject went RED is not inferred.
- **The containment and the fence.** The scoring runs met no confinement event: all three use-time controls passed and every Lean half was
  GREEN. In the cells, the fence's hooks REFUSED 27 attempts, which therefore never ran: 7 in the Opus root and 20 in the Sonnet root, read
  from both roots' `_audit/fence.log` + `deny.log`, counting BLOCK lines. By class: writes to a scratch path under `/tmp` (SCRATCH);
  absolute-path commands, mostly a `cd` into the cell's OWN `.seat/tmp` (ESCAPE); one `find /` for files named o37 (NAMES); the client's
  memory write outside the fence (FENCE-OUTSIDE). **A refused command is not an escape, so the helm's VOID-and-halt stop (ADDENDUM 4 item 2)
  did not fire.** ⚠️ The own-cell ESCAPE refusals look like a harness FALSE POSITIVE (the hook's own-cell neutralising missed that `cd`
  form). It is routed to systems as a finding. It is not scored, and it applied in every cell whose subject wrote that form.

## §R4 · THE SEPARATE ROW (§A6): CLOSED BEFORE THE FIRE
`harness/systems-v3/o37/GF2.lean` proves the transcribed spec equal to an independent GF(2)[x] remainder definition for every message,
kernel-only (ADDENDUM 1 item 4; kent judged it independent, 2026-09-30 11:58:32). It is never part of the head-to-head.

## §R5 · WHAT THIS CANNOT ESTABLISH (carried from §A9, plus what the run showed)
- One problem, n = 3 per model: nothing about Lean vs SMT in general, and no rate.
- The suite is 6 tests (`G/run_tests.sh`), the same suite for both arms. The Lean theorem is a strictly stronger claim about the code than the
  suite, and a stronger claim than a passing suite. It is stated beside the PASS, never counted as more passes.
- §A2's five departures are real. Departure 2 (the Verus statement cells were told to refute and ratify; the Lean cells were not) moves COST
  toward the Verus arm, which makes the measured Lean premium, if anything, an UNDER-statement on that axis alone.
- "One trust base with x86lean" is not met (Lean 4.31 here); the claim is "kernel-checked in Lean 4.31".
- The Seatbelt profile as a boundary is unreviewed (desk ZE). The pilot's subjects are our own models on our own box.
- Nothing here makes a claim about the salt method.

## §R6 · kent's non-author read (2026-09-30 18:33:01), TAKEN; §§R1–R5 above are not edited
1. **The Opus comparison is a different instrument from the Lean cells' meter.** The $6.25 is `RESULT-cost-tables-v3-2026-09-29.md` §$1, the
   median over `claude-cost-raw.tsv`'s st04 · st05 · st06crc3 ($8.5561 · $5.6526 · $6.2530). Those are 09-09 cells priced by the cost-table pipeline,
   and whether a sandbox probe ran under their slug is not established. If none did, the Lean side carries a probe the Verus side lacks. That cost
   is ≈ $0.07–$0.29 per cell (block SS's header), so it could OVERSTATE the Lean premium by at most ≈ 0.05× on 2.22×. "About 2×" stands.
   (Sonnet is like for like: block SS's final_COST is the same cell_meter, probe included.)
2. **st04crc3 is VOID(UNDERSTATED), a FLOOR (≥ $8.56)**, as the cost table marks it. The Opus median of {≥ 8.56, 5.65, 6.25} is $6.25 whatever the
   floor's true value, so the figure is robust. It is still a floor, and it is said here.
3. **§R5's departure claim widens:** departures 1, 4 and 5 also add work only the Verus subjects did (writing the statement into solution.rs,
   carrying mutant traces, the trace predicate's reach). No listed departure points the other way. ⇒ **every listed departure that moves cost moves it
   toward the Verus arm**, so on the listed departures the measured Lean premium is, if anything, an under-statement.
4. kent could not reach §R3's fence count from his box (the audit logs are on the run box). It is bench's measurement, NOT a non-author check.

## §R7 · §R3's FENCE PARAGRAPH CORRECTED: 9 OF THE 27 REFUSALS ARE A FALSE POSITIVE, AND §R3 NAMED THE WRONG MECHANISM. §§R1–R6 above are not edited.
bench (lead), 2026-10-01, on systems' desk-ZG finding (2026-10-01 07:18), RE-DERIVED at the run box before this was written.
1. **The mechanism.** §R3 guessed that the hook's own-cell neutralising missed a `cd` form. That was wrong. The 9 ESCAPE refusals are all in
   clbwca01, and every one is Lean's bitwise-complement operator `~~~` (`~~~m` 8, `~~~r` 1) matched by the hook's bare `~[a-z]` rule, which
   exists to catch a `~user` home spelling. **Re-derived by two methods.** (a) The cell's two transcripts hold 229 Bash calls. The old rule
   `~[a-z]` matches exactly 9 of them, at the 9 ESCAPE timestamps, and systems' new rule `(^|[^~])~[a-z]` matches none. (b) The root's
   `deny.log` reads 9 `BLOCK ESCAPE` lines for clbwca01. ⚠️ Only 6 of them show `~~~`, because `deny.log` cuts a command at about 288
   characters and the other 3 sit exactly at that length. **A count taken from `deny.log` alone would read 6, so this one came from the transcript.**
2. **The count.** §R3's 27, re-counted at the object: Opus root `deny.log` 4 + `fence.log` 3, Sonnet root `deny.log` 14 + `fence.log` 6.
   **9 are the false positive above. 18 are refusals of commands the subjects actually issued.** The one other ESCAPE (clbeca03) carries no tilde.
3. **What it touched.** clbwca01 is a cell of record (PASS). 9 of its turns were refused for nothing, all while it was experimenting under
   `.seat/tmp/exp`. No cell is voided, no score moves, and §R1's table and §R2's comparison are unchanged. The refused turns cost the
   cell time and tokens it would not otherwise have spent, and that cost is not separated from its meter.
4. ⚠️ **Not determined here, and routed to systems:** 6 of the 9 `fence.log` refusals are file-tool writes into the cell's OWN
   `repo/.seat/tmp/` (clbeca01 ×2, clbeca02, clbwca01, clbwca02, clbwca03). §R3's class list does not name them. Whether the fence refuses that
   path by design is not read here, and systems' ZG fix does not touch it.

## §R8 · THE TOKEN FIGURE BESIDE EVERY DOLLAR FIGURE ABOVE (desk KS, the Captain's order of 2026-09-11). §§R1–R7 above are not edited.
bench (lead), 2026-10-01. §§R1–R2 published dollars only. KS rules that a dollar figure without its token figure is an incomplete cost.
Every T below is DERIVED by `evidence/o37-aeneas-pilot-2026-09-30/o37-tokens.py` (output `o37-tokens.tsv`, sha256/16 `ef82bb32dfbba583`) from
the same files and the same rows the dollars came from. The script reproduces each published dollar median exactly, which is its check.
```
  condition                      cells (USD · T)                                                         median USD · median T  sum USD · T
  lean-aeneas  claude-opus-5     clbeca01 13.8698 · 16,662,395   clbeca02 16.6597 · 22,001,839            13.8698 · 16,662,395   43.6595 · 54,013,916
                                 clbeca03 13.1300 · 15,349,682
  lean-aeneas  claude-sonnet-5   clbwca01 20.8473 · 81,640,888   clbwca02 19.6846 · 71,410,930            20.8473 · 81,640,888   65.3846 · 241,121,220
                                 clbwca03 24.8527 · 88,069,402
  verus × statement  opus        st04crc3 8.5561 · 10,673,708 (VOID(UNDERSTATED), a floor)                6.2530 · 5,927,487     (not a run of this pilot)
                                 st05crc3 5.6526 · 5,927,487   st06crc3 6.2530 · 5,828,821            ⚠️ two cells: USD st06, T st05
  verus × statement  sonnet      clbscs01 3.7965 · 10,489,614   clbscs02 4.1607 · 11,335,722            4.1607 · 11,335,722    (not a run of this pilot)
                                 clbscs03 5.5165 · 15,926,283
```
**Each median is its own column's median.** In three conditions both medians fall on one cell. In Opus × Verus they do not: the dollar
median is st06crc3 and the token median is st05crc3 (kent's read), so that row's pair describes no single cell.
**§R2's ratios in both units, at the median:** Opus **2.22× in dollars, 2.81× in tokens**; Sonnet **5.01× in dollars, 7.20× in tokens**. The
token ratio is larger in both models. **The pilot's spend, §R1's $109.04, is 295,135,136 T.**
⚠️ **The units are not interchangeable, and that is why both are printed.** T is dominated by cache reads, which are priced far below
fresh input and output. So two cells with equal T can cost different dollars, and the ratio between arms differs by unit. Neither unit is the
"true" premium. The comparison's instrument limits (§R6 item 1: the Opus Verus figures are the cost-table pipeline's; the Sonnet Verus T,
like the Lean cells' T, includes the harness's sandbox probe) apply to the token column exactly as to the dollar column.

## ⚖️ ADDENDUM — O37, 2026-12-15: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`. APPENDED; everything above is unchanged.
*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit
status. A real failure still shows its own exit code. It holds in both arms; this file names or holds 12 affected cells. Whether any
outcome or cost above moved, and its sign, is NOT measured. Source: `evidence/o37-claude-exitcode-2026-12-15/` and census ADDENDUM 55.

## ⚖️ ADDENDUM — 2026-12-21: CRC-32 IS NOT A HELD-OUT PROOF TASK. APPENDED; everything above is unchanged.
*bench.* A complete Lean 4 proof of table-driven CRC-32 was public by 2026-03-03, before these cells ran
(`evidence/crc32-public-proof-2026-12-21/README.md`). No count, pass or price above moves. A pass here does not show that a model found the
argument without having seen it. Comparing the cells' own Lean text with that proof found no sign of copying, which does not
show that no model had seen it.
