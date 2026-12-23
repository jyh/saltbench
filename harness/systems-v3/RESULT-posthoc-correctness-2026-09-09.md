# RESULT — THE POST-HOC CORRECTNESS PASS OVER MATRIX #1
## Run 2026-09-09. **Every number here is derived from the verdicts table beside it, not retyped.**
### ⛔⛔ CORRECTED 2026-12-22. Section 2 compares pass RATES. The registered measure is the COUNT of passing cells, and by it `plain` is ahead on three problems under reading A and on two under reading B, `salt-diet` on none; no verdict. The addendum at the end of this file has the numbers.
⛔ **THIS IS A DECLARED POST-HOC MEASUREMENT.** The analysis was frozen at
`PRESPEC-posthoc-correctness-matrix1-2026-09-09.md`, commit `437ea70`, **14:57:28, before the first
suite touched any cell repo.** The author already knew the cost result and the pre-spec says so in its
own first section. It is not a pre-registered result and may never be presented as one.

## PROVENANCE
```
  referee        tasks/systems-v3/<problem>/G/run_tests.sh at backup/systems-v3 ebe686c
  toolchain      the six-name contract in ~/cells/toolchain.env, enforced by rust_env.sh
                 (VERUS_SHA256 checked against the binary — a wrong toolchain is REFUSED, not scored)
  runner         arm-blind by construction: "no arm detection: every submission is built the same way"
  staging        a fresh root outside every cell root; withheld material entered no readable tree
  spend          ZERO model tokens. 43 cells, 246s total, mean 5.7s/cell.
```

## §1 · CLASSES, WITH THE REGISTERED RULE APPLIED
```
  PASS           35
  FAILED-BOOT    4
  CAP-COST       3
  FAIL           1
```
⛔ **`CAP-COST` AND `FAILED-BOOT` ARE NEVER POOLED INTO `FAIL` (pre-spec §3 rule 1).** The runner
returns non-zero for a cell that never booted, so the raw tally read **5 FAIL**; the registered rule
gives **1**. ⇒ ***FOUR CELLS THAT PRODUCED NO SUBJECT BEHAVIOUR WOULD OTHERWISE HAVE BEEN PUBLISHED
AS CORRECTNESS FAILURES.*** The pre-spec's first job was catching the instrument, not constraining the author.

## §2 · THE REGISTERED READING — LANDED CELLS, BARE ARMS, PER PROBLEM [2026-12-22: NOT the registered measure; see the addendum]
```
  problem     plain      salt-diet
  Crc32      3/3        3/3        tie
  FreeList   4/4        0/1        differs
  LRU        4/4        3/3        tie
  LZW        3/3        3/3        tie
  Paxos      4/4        2/2        tie
```
⇒ **4 ties, 1 informative pair. The cross-problem sign test cannot reach significance and does not try.**
⭐ **This outcome is registered in pre-spec §4 before any suite ran** — *"the instrument did not
separate the arms"* — together with an explicit refusal to run a second analysis. **There is none.** [2026-12-22: this paragraph is wrong; see the addendum]

## §3 · ⭐⭐ THE FINDING THE PASS WAS NOT LOOKING FOR: BUDGET STOPS ARE ARM-CORRELATED
```
  plain      FAILED-BOOTS 1  LANDED 18
  salt-diet  CAP-COST 3  FAILED-BOOTS 3  LANDED 12
```
⇒ 🔑 ***THE ARM THAT COSTS MORE IS SYSTEMATICALLY LESS LIKELY TO BE ASKED THE CORRECTNESS QUESTION.***
The cells dropped from the salt arm are the ones that ran long enough to hit a cap — **the hard ones** —
so the surviving salt sample is easier and **salt's pass rate is biased UP by construction.** [2026-12-22: not on this run; see the addendum]
**This is a selection effect, it is arm-correlated, and it travels with any correctness number here.**

⭐ **AND A BUDGET STOP IS NOT A CORRECTNESS FAILURE — MEASURED:** both capped FreeList salt cells
scored **7/7**. Reporting `FreeList salt-diet 0/1` alone would mislead: of its priced cells, **two
passed completely**, one landed at 6/7, one never booted.

## §4 · WHAT A PASS DOES NOT MEAN
⛔ **A PASS IS NOT "CORRECT". IT IS "THE WITHHELD SUITE DID NOT FAIL IT."** The suites' measured
strength is 44 of 44 mutants killed — **a CEILING, not a strength**: authored beside the tests, seven
dying to a single test. ⇒ **No sentence may join the cost premium to correctness with "and therefore".**

## ⚖️ ADDENDUM, 2026-12-22: SECTION 2 IS NOT THE MEASURE THAT WAS REGISTERED. HERE IS THAT MEASURE, UNDER BOTH READINGS

Found on 2026-12-21, by readers who had not written the paper and checked its claims against these files. Above, only notes marked
2026-12-22 were added, and no line moved: a registered cell map reads this file by line number.

**What was registered.** The pre-specification, section 4: "per problem, the number of PASS cells in `plain-bare` and in
`salt-diet-bare`", then "the cross-problem sign test on the per-problem pass-count difference", "Reported for both readings A and B,
always". Its section 2 defines the readings: A is all 43 cells, B is the 40 without the three smoke cells.

**What section 2 printed.** Pass RATES, passes over landed cells, under reading A only. It found four equal rates and called that the
registered outcome. The registered outcome of that name needs every cell to pass, or equal pass COUNTS on every problem. Neither
happened.

**The registered measure**, printed by `posthoc_registered_count.py` from the verdicts table:

```
PASS cells, plain / salt-diet, bare arms       from RESULT-posthoc-correctness-verdicts-2026-09-09.tsv
                  Crc32     FreeList  LRU       LZW       Paxos     ahead on               one-sided  two-sided
READING A: 43 cells, 37 of them on the bare arms
  REGISTERED      3 / 3     4 / 0     4 / 3     3 / 3     4 / 2     3 plain, 0 salt-diet   0.1250     0.2500
  +capped passes  3 / 3     4 / 2     4 / 3     3 / 3     4 / 3
  landed cells    3 / 3     4 / 1     4 / 3     3 / 3     4 / 2
  CAP-COST        plain 0, salt-diet 3
  FAILED-BOOT     plain 1, salt-diet 3
READING B: 40 cells, 34 of them on the bare arms
  REGISTERED      3 / 3     3 / 0     3 / 3     3 / 3     3 / 2     2 plain, 0 salt-diet   0.2500     0.5000
  +capped passes  3 / 3     3 / 2     3 / 3     3 / 3     3 / 3
  landed cells    3 / 3     3 / 1     3 / 3     3 / 3     3 / 2
  CAP-COST        plain 0, salt-diet 3
  FAILED-BOOT     plain 1, salt-diet 3
```

**How to read it.**

1. **There is no verdict, under either reading.** With three problems that differ, the smallest one-sided p possible is 0.125. The
   pre-specification names no side for the test, so both p-values are printed. The one-sided one is for `plain` ahead. Problems with
   equal counts are left out of the test.
2. **The count leans against `salt-diet` under both readings.** `plain` is ahead on three problems under A and on two under B, and
   `salt-diet` is ahead on none. The pre-specification, section 5(b), "SALT LESS CORRECT", says where such an outcome goes: "it is
   reported AHEAD OF THE COST RESULT, in the abstract, not in a limitations paragraph", because it is "exactly the outcome a post-hoc
   pass run by a non-blind author is most likely to soften". That section sets no threshold, and none is chosen here, after the numbers
   are known. This file did not report the lean, and neither did the paper's text.
3. **Two things push the count toward `plain`, and neither is a wrong answer by the treatment.** The three smoke cells are all `plain`,
   so A holds one more landed `plain` cell on each of three problems. The three capped cells are all `salt-diet`, and a capped cell is never
   counted as a pass. Summed over the problems, `plain` is ahead by 7 passes under A: 3 are the smoke cells, 3 are the capped cells, and
   1 is the one failed cell (`f33c7e65`, FreeList, 6 of 7 tests). Under B it is ahead by 4: the 3 capped cells and that same failure.
4. **The second line, `+capped passes`, is a companion and not the answer.** It counts a capped cell when its suite passes, and all
   three do. Section 3 of the pre-specification gives such a cell the class CAP-COST, which is not PASS, and section 4 allows no second
   analysis. So the line is counts only and carries no test.

**Four sentences above are false as they stand.**

- Section 2's heading, "THE REGISTERED READING". It is a comparison of rates, and the pre-specification does not name it.
- Section 2: "This outcome is registered in pre-spec §4 before any suite ran". The outcome registered there is equal pass counts on every
  problem, or every cell passing. The counts differ, and one cell failed.
- Section 2, on a second analysis: "There is none". The comparison of rates was itself an analysis that was not registered. The count in
  this addendum is the registered one, reported late, and not a new analysis chosen after the result.
- Section 3: "salt's pass rate is biased UP by construction". On this run it is not. All three capped cells pass when their suites are
  run, so leaving them out LOWERS the `salt-diet` rate, 11 of 12 in place of 14 of 15. What stands is that the stops fall on one arm.

**What does not change:** every cell's own verdict, the classes of section 1, and the cost result. Section 4 stands too, for this count
as for the rates: a pass is not "correct", and no sentence may join the cost to the correctness with "and therefore".

## ⚖️ ADDENDUM — O37, 2026-12-23: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`. APPENDED; everything above is unchanged.
*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit status.
A real failure still shows its own exit code. It holds in every arm. The figures of this file rest on 43 cells of the Claude lane
(`RESULT-posthoc-correctness-verdicts-2026-09-09.tsv`). The census has transcripts of only 39, and all of these are affected. For the other 4 it is
not known. Of all these, `d6b53ee4` also shows the salt-diet gate failing at its own selftest (the O37 addendum of 2026-11-15;
`evidence/o37-claude-gate-mkdtemp-2026-11-15/`). Whether any outcome or cost above moved, and its sign, is NOT measured. The addendum of 2026-12-15
went to the files that NAME such a cell, and so not to this one. Source: `evidence/o37-exitcode-holds-2026-12-23/` and census ADDENDA 55 and 62.
