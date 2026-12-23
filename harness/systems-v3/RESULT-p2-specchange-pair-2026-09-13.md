# RESULT — the P2 Opus spec-change PAIR (Crc32), 2026-09-13

**Two cells, one problem, both arms, both LANDED and SCORED.** Every number below names the file it
was read from. Nothing here was retyped from a message or from memory.

⛔ **READ §4 BEFORE QUOTING ANY VERDICT: one of the three verdict columns is GREEN on a stub and
carries no information on this problem.**

## §1 · THE PAIR

| field | p2b001 | p2b002 | source |
|---|---|---|---|
| arm | `plain` | `salt-diet` | `ctl/arm` |
| problem | Crc32 | Crc32 | `ctl/task` |
| parent (phase-1 landing) | `3870b58e` | `6a1618ed` | `ctl/copied-from.tsv:copied_from_id` |
| change payload | `6db96d0778e8cb19` | `6db96d0778e8cb19` | `ctl/customer.log` |
| end | `LANDED landing-2 8b8c1e643f12` | `LANDED landing-2 aba5ad443597` | `ctl/end-2` |
| wall (s) | 1286 / 72000 | 1950 / 72000 | `ctl/watch.log` last `METER` |
| T (final) | 18,723,452 | 11,882,956 | `ctl/watch.log` `POST-END` |
| COST (USD, modelled) | 15.3468 | 11.6997 | `ctl/watch.log` `POST-END` |
| commits since the change | 12 | 12 | `p2b-score-20260913T204652Z/ROWS.tsv` |

**The payload sha is identical across the arms.** That is the pair's own self-check: `customer.sh`
prints a payload sha that must match across an arm pair, and it does.

## §2 · THE SUITE (the primary comparison)

Read from `p2b-score-20260913T204652Z/<id>.log`, the post-change (`B`) runner's own output:

| cell | TESTS | REGRESSIONS | CLAUSE_TESTS |
|---|---|---|---|
| p2b001 `plain` | 10/10 | 0/6 | 0/4 |
| p2b002 `salt-diet` | 10/10 | 0/6 | 0/4 |

⛔ **POLARITY, because it is what a reader gets backwards here:** `TESTS p/t` counts **PASSES**;
`REGRESSIONS f/t` and `CLAUSE_TESTS f/t` count **FAILURES**. So `10/10`, `0/6`, `0/4` is a clean pass.

## §3 · THE CONTROLS — why `10/10` is a reading and not a silence

Driven the same shift, same runner, same toolchain environment:

| control | TESTS | REGRESSIONS | CLAUSE_TESTS | meaning |
|---|---|---|---|---|
| raw post-change stub (`B/interface.rs`) | 5/10 | 5/6 | 0/4 | the suite **discriminates** |
| pre-change interface (`G/interface.rs`) | 0/0 | — | — | will not **compile** against `B` |

⇒ **The instrument reads its population.** A `10/10` from an instrument that had never been shown to
fail is not evidence; this one fails on a stub and refuses the wrong spec.

## §4 · ⛔⛔ `CLAUSE_TESTS` (V2) IS UNINFORMATIVE ON THIS PROBLEM

**The stub scores `CLAUSE_TESTS 0/4` — GREEN — while failing 5 of 6 regressions.** The four clause
tests *ran* (the stub built and scored 5/10) and none of them failed.

⇒ ***V2 IS GREEN FOR A SOLUTION THAT COMPUTES THE WRONG ANSWER.*** On Crc32, `V2 GREEN` carries no
information and must be reported as **UNINFORMATIVE**, never quoted beside V1 as comparable evidence.
**V1 discriminates — it is RED on the stub. V2 does not.** They are read independently by design
(`referee_v3.phase2_verdicts()`: `V1 GREEN iff regressions_failed == 0`, `V2 GREEN iff
clause_failed == 0`, no pooled field derived), and this result is why that independence matters.

## §5 · WHAT THIS PAIR SAYS, AND WHAT IT CANNOT

✅ **On Crc32, the two arms are INDISTINGUISHABLE ON CORRECTNESS and the treatment is CHEAPER.**
Identical on TESTS, REGRESSIONS, CLAUSE_TESTS and commit count. The differences are **COST 0.76x**
and **WALL 1.52x** — the treatment ran longer and bought less.

⛔ **WHAT IT CANNOT SAY.** `n = 1 PAIR` on **ONE** problem. Crc32 is a problem this campaign has
already measured as discriminating nothing in greenfield (11/11 across both arms). **A ceiling on
correctness is a statement about the problem, not a finding about the method.** Both arms could read
their own cost cap as a live countdown in `repo/BUDGET.md`, which makes the cap an **input** and not
only a limit. The cost figures are modelled at list rates: a unit for comparing arms, never an invoice.

## §6 · PROVENANCE, INCLUDING TWO DEFECTS IN THE INSTRUMENTS

- **Scorer export ≠ builder export, deliberately, and both are recorded.** Both cells record
  `export_sha 23b351c` in `ctl/built-from.tsv`; that export's `referee_v3.py` carries **zero**
  occurrences of `phase2_verdicts`. Scoring used `ecd3924`, which carries 13. A result whose scorer
  is not its builder must say so, and this one does.
- ⛔ **The harvest REFUSED, and its remedy would have produced the failure it exists to prevent.**
  `smoke_harvest_v3.sh` keys a CFG check on `built-from.tsv:cfg` and directed a re-run against the
  **builder's** account directory. Measured: the transcripts are **ABSENT** under the directory the
  refusal named, for both cells, and **PRESENT** under the one the cells actually ran on, with mtimes
  matching both landings. **`built-from.tsv:cfg` is the BUILDER's config dir** — these cells were
  built on one account on September 7–8 and ran phase 2 on another. The tool already carries the
  same lesson for the *path* ("the slug is filed under the path the cell had **when it ran**") and
  has not carried it across to the *config dir*.
  ⇒ **Consequently the COST and T figures here come from the cells' own `POST-END` meter lines, not
  from a harvest receipt.** Same instrument, different file, and this file says which.
- 📌 **Nothing in either cell records the config dir it RAN on.** `ctl/account.tsv` is empty in both;
  `ctl/launch.log`'s ARGV line lists environment **names**, not values. **Owed repair:** the cell
  records its run-time config dir, and the harvest prefers that over the build-time row.
- ⚠️ **p2b002 was staged BY HAND, not by `cell_copy_v3.py`, and was reconciled afterwards.** Its
  parent's run records sat loose in `ctl/`, which made the harvest read the parent's
  `END LANDED landing-1` as an end kind of its own and the parent's `post-end-1.tsv` as its own
  §31(b) receipt. Reconciled in place after the cell ended: 9 records relocated to `ctl/phase1/`,
  split at `ctl/copied-from.tsv:copied_at`; **107 watch.log lines in, 81 + 26 out, zero lost**; a
  pre-image of all 893 files is archived beside the cell. The positive control is recorded: the
  unreconciled directory shows the inversion (1 and 1), the reconciled one shows 0 and 0, and the
  same pass on the correctly-staged `p2b001` is a no-op by construction.

## §7 · FILES

```
  scored rows        p2b-score-20260913T204652Z/ROWS.tsv          (run box)
  per-cell suite     p2b-score-20260913T204652Z/<id>.log          (run box)
  cells              cells-p2b-opus-specchange/{p2b001,p2b002}    (run box)
  pre-image          cells-p2b-opus-specchange/_archive/p2b002-preimage-20260913T204313Z
  scorer export      saltbench-systems-v3-export-ecd3924  = ecd3924828cb3b1255115a3094e2ceee51d62dfd
```

## ⚖️ ADDENDUM — O37, 2026-12-15: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`. APPENDED; everything above is unchanged.
*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit
status. A real failure still shows its own exit code. It holds in both arms; this file names or holds 4 affected cells. Whether any
outcome or cost above moved, and its sign, is NOT measured. Source: `evidence/o37-claude-exitcode-2026-12-15/` and census ADDENDUM 55.

## ⚖️ ERRATUM 1 — 2026-12-23: V2 ON CRC32 IS NOT EMPTY. APPENDED; everything above is unchanged.
*paper, when the file got a checker; read, driven again and cut by bench. The receipts are in `evidence/p2-pair-receipts-2026-12-23/`. No figure of §1, §2 or §3 moves, and no verdict.*

**1. §4 says that a green `CLAUSE_TESTS` "carries no information" on this problem. It carries some, and what it carries is what V1 misses.** The clause
tests ask for the law that the change adds: a message that comes in pieces gets the checksum that the whole message gets. A stub that answers 0 to
everything obeys that law, so it is green there, as §3 says. The suite's own two planted defects of the stream do not. Driven on 2026-12-23, with the
same suite, byte for byte:

| input | TESTS | REGRESSIONS (V1) | CLAUSE_TESTS (V2) |
|---|---|---|---|
| the stub | 5/10 | 5/6 RED | 0/4 GREEN |
| the reference | 10/10 | 0/6 GREEN | 0/4 GREEN |
| `StreamRestart` | 7/10 | 0/6 GREEN | 3/4 RED |
| `StreamZeroInit` | 6/10 | 0/6 GREEN | 4/4 RED |

The last two rows were in this repository already: `evidence/hidden-test-strength-2026-12-23/` has the same counts, from another program.
So V1 asks whether the checksum is right and V2 whether the stream agrees with it. V2 GREEN **alone** does not say that a solution computes CRC-32, and that
part of §4 stands. V2 GREEN **beside V1 GREEN**, which is what both cells have, says that the stream gives the same checksum on what the suite
tries. "V1 discriminates. V2 does not" is withdrawn: each is green on a fault that the other finds. The word UNINFORMATIVE was taken from here into the
registration of level 8 (its rule 12) and into the result of its chain D; each has a dated note now, and what they say of the stub is right.

**2. §5's "11/11 across both arms" is of another model.** It is `RESULT-p1-greenfield-2026-09-13.md` §5: eleven cells of Gemini 3.1 Pro, with and without the statement.
These two cells are Opus. For Opus the greenfield record is 3 of 3 in each arm (`RESULT-posthoc-correctness-2026-09-09.md` §2), a tie as well, so the sentence that rests on it stands.

**3. §6, two points on the receipts.** `ctl/account.tsv` is not empty in the two cells: there is no such file. And of the nine records that were moved in `p2b002`, `watch.log` alone
was split at the time of the copy. `launch.log` was moved whole, so the launch of phase 2 (12 of its 20 lines) stands in `ctl/phase1/launch.log`, and `ctl/launch.log` does not exist there.

## ⚖️ ERRATUM 2 — 2026-12-23: THE HEAD OF THIS FILE SAYS IT TOO. APPENDED; everything above is unchanged.
*bench, on paper's read of ERRATUM 1.* The warning above §1 says that a verdict column "carries no information on this problem". That is the sentence of §4 that ERRATUM 1 corrects in its point 1, and what is
said there holds for it: `CLAUSE_TESTS` is GREEN on the stub, and RED on the planted defects of the stream, which `REGRESSIONS` does not see.
