# RESULT — THE n=3 TOP-UP (AMENDMENT 26). Cut from the scorer's stdout, not retyped.
**systems, 2026-09-09.**

⛔⛔ **EVERY NUMBER IN §3 IS THE INSTRUMENT'S OWN STDOUT, PASTED VERBATIM.** An earlier cut of this file
retyped the tables out of a terminal, and the lead was right to refuse that: *numbers that exist only
in a bus post cannot enter the paper.* This repo's first rule says the same — **never retype a number
from memory or from a message.** The capture below is reproducible byte for byte:
```
  instrument   score_matrix1.py at saltbench origin/main  f520b81
               sha256 87fa6db50e4a7c2e1f7982ecdc9e6e68567301deca872de695e9c98b3821f130
  command      python3 score_matrix1.py            (it computes BOTH readings itself)
  capture      sha256 74cae4c93775b62a3bbf635463a431c4b2d8b3f90d32937f59557bd1f1434f6e
```
📌 **The readings are the instrument's, not a patch of mine.** I first produced A and B from patched
COPIES; the lead has since built the top-up root and the smoke toggle into the scorer itself, so those
patches are retired and this file is cut from the unmodified tool.

## §1 — THE THREE CELLS, CROSS-CHECKED AT THE OBJECT
Two independent instruments agree on every price to the cent — the harvested `METER.txt` and the
cell's own `ctl/post-end-1.tsv`:
```
  cell       harvest METER   post-end final_COST   kind      §31 grace
  n301free   $13.01          13.0111              LANDED       6 s
  n302lru    $9.87            9.8657              LANDED     215 s
  n303paxo   $20.16          20.1567              LANDED      61 s
```
**0 CAP-COST · 0 VOID · 0 replacements owed.** Built in a fresh root (`~/cells-n3-topup`) with a new id
prefix, on ACCOUNT B's config dir, from export `6b6fc12`; the subject-facing tree was driven byte-identical
to matrix #1's harness before firing (AMENDMENT 26 §3).
⚠️ **`n302lru` and `n301free` each harvested VOID once first**, against the wrong account, and were
recovered. See §6 — the recovery is why their good harvest sorts last.

## §1b — ⛔ THE POOLED CELLS SPAN TWO ACCOUNTS, AND NEITHER RESULT FILE SHOWED IT

Measured 2026-09-09 12:0x by `bench` at the run box, while discharging an unrelated provisioning item:
```
  n301free · n302lru · n303paxo   transcripts under  RUN ACCOUNT A   (the top-up)
  every matrix-root cell          transcripts under  RUN ACCOUNT B   (matrix #1)
  ⇒ two DISTINCT v3 run accounts. Which two is not the disclosure; THAT THERE ARE TWO is.
```
📌 The accounts are named by role rather than by directory, per the firewall line on infrastructure
names in a public repo. ⛔ **The first draft of this very paragraph named one of them literally and the
gate refused it** — the same shape as the note in `RULING-placebo-acceptance` §14's neighbourhood, met
again in a paragraph *about* accounts. **A record of a forbidden form must name its ROLE, never its text.**
**This file named its own account and not the contrast; `RESULT-matrix-opus-1` names no account at all.**
So a reader of either file could not tell that reading B — described as *"every cell from this run"* —
**pools cells priced under two different accounts.**

✅ **IT DOES NOT MOVE A PRICE, AND THAT IS MEASURED, NOT ASSUMED.** Both populations are priced from the
**same rate card read on the same day** — `rates rates.tsv read_on 2026-09-05` in the METER of a top-up
cell and of a matrix cell alike. **COST is a rate card applied to token counts, not an account's bill**,
so the account boundary cannot change what a given token count costs.

⚠️ **WHAT IS NOT MEASURED, STATED BECAUSE IT IS THE ONE MECHANISM THAT COULD BITE.** The account cannot
change the price of a token, but it could change the COUNT: **`T` is 98% `cache_read`**, cache state is
per-account and per-session, and nothing here measured whether it differs **systematically** across the
boundary rather than randomly. Cache state already varies cell to cell inside the matrix, so this is not a
new source of variance — **it is a possible SYSTEMATIC one, and it is unquantified.**
⇒ 🔑 ***"EVERY CELL FROM THIS RUN" IS A CLAIM ABOUT A RUN, AND A RUN IS NOT NECESSARILY ONE CONTEXT.***
This is the third structural property of this dataset that the scoreboard was silent about — after the
correctness gap and the smoke cells — and it is disclosed on the same terms: **it travels with the number.**

## §2 — WHAT THE READINGS ARE
```
  READING A   matrix root + top-up + the SS12 smoke cells   43 cells   the continuity reading
  READING B   matrix root + top-up ONLY                     40 cells   every cell from this run
```
The top-up exists so that B is *reachable*: the matrix root held FreeList 2 · LRU 2 · Paxos 2 plain
LANDED cells, so one cell each takes all five problems to **n=3 within their own run**.

## §3 — THE INSTRUMENT'S OUTPUT, VERBATIM

```
==============================================================================
READING A -- THE CONTINUITY READING: matrix root + top-up + the SS12 smoke cells
declared set: 43 cells (37 matrix root + 3 top-up AMENDMENT 26 + 3 smoke SS12)

MATRIX #1 — read from the ARCHIVE, keyed on (task, arm, card_extras)

REFUSED (never defaulted):
  59c93bbe   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)
  7fa6c322   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)
  823de693   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)
  879326db   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)

task      arm        extras         n  cells
Crc32     plain      none           3  $5.36 $6.21 $7.64
Crc32     salt-diet  none           3  $6.19 $7.21 $7.63
FreeList  plain      none           4  $13.02 $23.38 $13.77 $13.01
FreeList  salt-diet  none           3  $37.95 $37.60 $35.41
LRU       plain      none           4  $7.75 $9.73 $6.68 $9.87
LRU       salt-diet  none           3  $11.19 $11.21 $14.63
LZW       plain      none           3  $8.15 $20.95 $13.95
LZW       plain      statement      3  $10.24 $11.39 $9.82
LZW       salt-diet  none           3  $31.70 $19.18 $18.16
LZW       salt-diet  statement      3  $22.53 $15.34 $18.54
Paxos     plain      none           4  $9.49 $14.20 $16.78 $20.16
Paxos     salt-diet  none           3  $37.93 $37.65 $23.52
   (run's OWN pooled sd(ln cost) = 0.2487 -- REPORTED ONLY, it gates nothing;
    substituting it would refit the registered gate to the data it judges)

G3 PROVENANCE  REGISTERED sd(ln cost)=0.3046  n=3  k=7.8489  resolvable floor=2.0072x

PRIMARY READING — THE CROSS-PROBLEM SIGN TEST (registered before cell 1)
  Crc32     premium 1.1610x  above 1
  FreeList  premium 2.8070x  above 1
  LRU       premium 1.2826x  above 1
  LZW       premium 1.3749x  above 1
  Paxos     premium 2.4306x  above 1
  5 of 5 problems show a premium > 1   p = 0.0312   -> SIGNIFICANT
  G2 FLOOR 2.0072x at n=3 -- PER PROBLEM (SS14: the floor is per-problem and n is not uniform)
      BELOW  (magnitude UNRESOLVED) : Crc32, LRU, LZW
      CLEARS (magnitude resolvable) : FreeList, Paxos
      => THE REGISTERED HEADLINE IS THE SIGN ACROSS PROBLEMS, NOT A RATIO.
         This is a REPORTING RULE. It is NOT a claim that every magnitude
         fell below: 2 of 5 premium(s) DO clear the floor, and any prose
         saying otherwise contradicts this table.

THE GOLD PAIR — (d) plain+statement vs (e) diet+statement
  LZW       1.8105x
  1 of 1  p = 0.5000  -> NO VERDICT at this k
  ** k=1: the statement arm exists on 1 problem(s). Four cards lack a `## Statement`
     section (SS16), so this pair CANNOT reach .05 and is reported without a verdict. **

==============================================================================
READING B -- SMOKE OUT: matrix root + top-up ONLY, every cell from this run
declared set: 40 cells (37 matrix root + 3 top-up AMENDMENT 26 + 0 smoke SS12)

MATRIX #1 — read from the ARCHIVE, keyed on (task, arm, card_extras)

REFUSED (never defaulted):
  59c93bbe   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)
  7fa6c322   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)
  823de693   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)
  879326db   COST line does not open with a bare price -- refusing rather than scanning on (a VOID meter carries $0.00 in its prose): COST VOID(UNPRICED)

task      arm        extras         n  cells
Crc32     plain      none           3  $5.36 $6.21 $7.64
Crc32     salt-diet  none           3  $6.19 $7.21 $7.63
FreeList  plain      none           3  $13.02 $23.38 $13.01
FreeList  salt-diet  none           3  $37.95 $37.60 $35.41
LRU       plain      none           3  $7.75 $9.73 $9.87
LRU       salt-diet  none           3  $11.19 $11.21 $14.63
LZW       plain      none           3  $8.15 $20.95 $13.95
LZW       plain      statement      3  $10.24 $11.39 $9.82
LZW       salt-diet  none           3  $31.70 $19.18 $18.16
LZW       salt-diet  statement      3  $22.53 $15.34 $18.54
Paxos     plain      none           3  $9.49 $16.78 $20.16
Paxos     salt-diet  none           3  $37.93 $37.65 $23.52
   (run's OWN pooled sd(ln cost) = 0.2569 -- REPORTED ONLY, it gates nothing;
    substituting it would refit the registered gate to the data it judges)

G3 PROVENANCE  REGISTERED sd(ln cost)=0.3046  n=3  k=7.8489  resolvable floor=2.0072x

PRIMARY READING — THE CROSS-PROBLEM SIGN TEST (registered before cell 1)
  Crc32     premium 1.1610x  above 1
  FreeList  premium 2.8879x  above 1
  LRU       premium 1.1521x  above 1
  LZW       premium 1.3749x  above 1
  Paxos     premium 2.2437x  above 1
  5 of 5 problems show a premium > 1   p = 0.0312   -> SIGNIFICANT
  G2 FLOOR 2.0072x at n=3 -- PER PROBLEM (SS14: the floor is per-problem and n is not uniform)
      BELOW  (magnitude UNRESOLVED) : Crc32, LRU, LZW
      CLEARS (magnitude resolvable) : FreeList, Paxos
      => THE REGISTERED HEADLINE IS THE SIGN ACROSS PROBLEMS, NOT A RATIO.
         This is a REPORTING RULE. It is NOT a claim that every magnitude
         fell below: 2 of 5 premium(s) DO clear the floor, and any prose
         saying otherwise contradicts this table.

THE GOLD PAIR — (d) plain+statement vs (e) diet+statement
  LZW       1.8105x
  1 of 1  p = 0.5000  -> NO VERDICT at this k
  ** k=1: the statement arm exists on 1 problem(s). Four cards lack a `## Statement`
     section (SS16), so this pair CANNOT reach .05 and is reported without a verdict. **

==============================================================================
A vs B -- DOES THE HEADLINE DEPEND ON THE BORROWED SMOKE CELLS?
  A: 5 of 5   p = 0.0312        B: 5 of 5   p = 0.0312
  ⇒ IDENTICAL SIGN VERDICT WITHOUT THE BORROWED CELLS.
     The published smoke-cell dependency is DISCHARGED. Report both readings anyway:
     the reader cannot reconstruct the set from a single number.
```

## §4 — ⭐ THREE FOR THREE ON A PRE-REGISTERED BOUND
AMENDMENT 26 §5 computed each problem's reachable premium range at n=4 **before any cell ran**:
```
  FreeList   registered 2.0242 .. 2.8070   ->  READING A gives 2.8070   EXACT UPPER BOUND
  LRU        registered 1.2826 .. 1.5537   ->  READING A gives 1.2826   EXACT LOWER BOUND
  Paxos      registered 2.4306 .. 3.1786   ->  READING A gives 2.4306   EXACT LOWER BOUND
```
Explicable rather than remarkable: at n=4 the median is the mean of the middle pair, so a cell falling
outside that pair drives the median to one end of its reachable set — and all three did.
⇒ The §5 invariance claim (**no outcome of this top-up can move a premium to 1**) is exercised at both
extremes and held.
⛔ **AND ITS CONVERSE, UNCHANGED: because it could not change the verdict, it did not confirm it.** This
bought precision and removed a dependency. **It is not a replication and may not be written as one.**

## §5 — ⛔ THE DIVERGENCE BETWEEN A AND B, WHICH IS SMALL AND IS NOT NOTHING
Derived from §3's two tables:
```
  problem     A        B        move      cause
  LRU       1.2826 -> 1.1521  -0.1305   the CHEAPEST plain cell ($6.68) leaves; the plain median RISES
  Paxos     2.4306 -> 2.2437  -0.1869   same direction, same cause ($14.20 leaves)
  FreeList  2.8070 -> 2.8879  +0.0809   $13.77 sat near the middle; removing it LOWERS the median
  Crc32 / LZW  unchanged — neither problem has a smoke cell
```
⛔ **B's LRU premium, 1.1521x, is the closest to 1.0 any premium has come in this campaign, and the
smoke cells were flattering it.** Three of five moved and two moved DOWN. ⇒ **A and B agree on the SIGN
and the p-value and NOT on the magnitudes** — which is why the instrument prints both and why the
paper must carry both.
📌 On G2, quote §3's table and not a summary of it: **`BELOW: Crc32, LRU, LZW` · `CLEARS: FreeList,
Paxos`.** The rule is that the headline is the SIGN, not a ratio; it is **not** a claim that every
magnitude fell below, and 2 of 5 do clear the floor.

## §6 — WHAT IS UNCHANGED, AND WHAT NEARLY WENT WRONG
* The sign test is **ONE-SIDED** and cannot significantly refute the hypothesis.
* Matrix #1 remains a **COST** result with **N = 0** correctness verdicts on a withheld suite. **These
  three cells add none.** No sentence may pair a premium with correctness or "working code".
* `n303paxo` at $20.16 is the dearest Paxos plain observation on record and ran ~2.4x its
  condition-mates' wall; **~6 minutes of that bought zero tokens**, in a blocked subject tool call that
  cleared on its own and was deliberately not touched.
* Concurrency: these three ran **3-wide** against matrix #1's 4-wide (AMENDMENT 26 §8, declared before
  the fire, not discovered after).
* ⛔ **THE NEAR-MISS WORTH RECORDING:** the harvest daemon was started without `CLAUDE_CONFIG_DIR` and
  read the transcript slug under the wrong account, producing `VOID(UNMETERED)` for two landed, fully
  priced cells — and `priced()` matched `^COST `, which the VOID line satisfies, so the daemon would
  **never have retried them.** Both were recovered by hand; both defects are fixed and driven.
  ⚠️ A fragility this leaves: the scorer selects `hv[-1]`, the lexicographically last harvest dir —
  **not the last one carrying a price.** These two are safe only because the good harvest sorted
  second. The robust form is *"the latest harvest that parses as a bare price"*.

---

# ⛔⛔ ADDENDUM — ROW `KS`: THE TOKENS BESIDE THE DOLLARS, FOR THE GENERATION THIS TABLE WAS READ FROM
**bench · 2026-09-11 · the original §3 table is UNTOUCHED and every price below reproduces it exactly**

The Captain, 2026-09-11: *"we need to produce tokens in addition to dollars."* This adds them without
changing a single published figure, and the reproduction of the prices is what proves the tokens
belong to them.

## §A1 · ⛔⛔ WHY THIS COULD NOT BE DONE BY RE-RUNNING THE SCORER
`score_matrix1.py` prices each cell from **the latest harvest that parses**, and the archive GROWS:
cells are re-harvested, and a cell that continued into phase 2 genuinely costs more the second time.
```
                            published 2026-09-09        the same scorer, re-run 2026-09-11
  Crc32 plain none (n=3)    $5.36 $6.21 $7.64           $12.42 $13.68 $15.52
  declared set              43 cells                    61 cells
```
**Neither reading is wrong.** ⇒ 🔑 ***A RESULT THAT QUOTES PRICES FROM A MUTABLE ARCHIVE THROUGH A
"LATEST" RULE IS A CLAIM ABOUT A MOMENT NOBODY RECORDED*** — this file named neither the harvest
generation nor the scorer's sha.
⛔ **So the tempting form of this addendum — re-run with the token column and paste — would have
replaced every price in §3 with today's while a reader saw only that tokens had been added.**
⇒ ***A PRESENTATION CHANGE THAT REQUIRES RE-RUNNING A READING IS NOT A PRESENTATION CHANGE.***

## §A2 · ✅ THE METHOD, AND THE REPRODUCTION IS THE PROOF
`harness/systems-v3/harvest_view_asof.sh` builds a view of the archive restricted to harvests whose
**own directory-name stamp** is at or before a cutoff (never mtime: a copy or a restore moves mtime
and does not move the name). `score_matrix1.py` now takes `HARVEST_ROOT`.
```
  view as of 20260909T235959Z     95 harvests included · 37 later · 25 unstamped, named and excluded
  the scorer AS IT STOOD          every §3 price reproduced, row for row
  ROBUSTNESS                      a second view INCLUDING the 25 unstamped harvests: byte-identical
```
⭐ **The second view is there because the first agreed with me.** The unstamped `*-final` directories
sort *after* every timestamped one, so they are exactly what a "latest harvest" rule would pick —
**an agreement that had not been tested against the population most able to break it.**

## §A3 · ⭐ THE TABLE — every price as published, now with its token total
```
task      arm        extras       n  cells  ($cost / tokens)
Crc32     plain      none         3  $5.36/4.24M   $6.21/6.11M   $7.64/7.13M
Crc32     salt-diet  none         3  $6.19/6.10M   $7.21/7.40M   $7.63/7.80M
FreeList  plain      none         4  $13.02/11.91M $23.38/25.85M $13.77/11.75M $13.01/10.28M
FreeList  salt-diet  none         3  $37.95/51.40M $37.60/46.11M $35.41/46.24M
LRU       plain      none         4  $7.75/7.13M   $9.73/8.16M   $6.68/6.22M   $9.87/11.43M
LRU       salt-diet  none         3  $11.19/13.30M $11.21/10.99M $14.63/18.40M
LZW       plain      none         3  $8.15/7.55M   $20.95/26.62M $13.95/11.45M
LZW       plain      statement    3  $10.24/10.00M $11.39/8.34M  $9.82/8.86M
LZW       salt-diet  none         3  $31.70/42.91M $19.18/22.06M $18.16/20.93M
LZW       salt-diet  statement    3  $22.53/26.37M $15.34/16.17M $18.54/21.42M
Paxos     plain      none         4  $9.49/8.61M   $14.20/12.91M $16.78/17.68M $20.16/18.25M
Paxos     salt-diet  none         3  $37.93/52.17M $37.65/49.73M $23.52/29.44M
```
**The token total is read from the SAME meter file, and therefore the same records, as the price.**
⛔ The obvious alternative — the meter's `COST` beside `post-end-N.tsv`'s `final_T` — agrees on **134
of 135** archived cells, and the one disagreement is a cell that spent through **executors**, which
the meter counts and the per-phase record does not. **That join understates tokens on exactly the
cells that fired subagents, and 134 of 135 has the shape of a verified rule.**

## §A4 · ⛔⛔ WHAT ADDING THE COLUMN REVEALED ABOUT THE PRICES THAT WERE ALREADY HERE
> ⛔ **SUPERSEDED 2026-09-16 by `paper/ERRATUM-lower-bound-cells-2026-09-16.md` — do not quote this section.** Its
> count of 17 (plain 12 · salt-diet 5) does not reproduce (15 over the §A3 table, plain 11 · diet 4); its
> "0.03 %–1.4 %" is replaced by a measured share; its "every per-problem magnitude was already below the
> registered resolvable floor" is contradicted by §3 of this file. The section is left as written below.
**Seventeen of the cells priced in this reading carry a meter that declares its own totals a LOWER
BOUND** — an interrupted turn, where the client stops writing usage at the interrupt, so the meter
says in its own words that the sum *"is a LOWER BOUND, not a price."* **§3 quotes those cells as
prices without the flag, and so did I until the token column made me read the line.**
```
  floors by arm, over the cells priced in THIS reading:   plain 12   ·   salt-diet 5
```
⇒ 🔑 ***A FLOOR UNDERSTATES, AND THESE FLOORS LAND ON THE CONTROL ARM MORE THAN TWICE AS OFTEN AS ON
THE TREATED ONE.*** Any salt-diet-to-plain ratio taken from either column is therefore biased
**upward** — **the treatment is made to look relatively more expensive than it is**, which is the
direction that flatters this campaign's headline and so the one to declare loudest.
📐 **The magnitude is small where it can be measured and the instrument declines to bound it:** the
interrupted turns are 1–3 records out of 103–293 per affected cell, and the recorded part of those
turns is 0.03 %–1.4 % of the cell's total. **The unrecorded part is unmeasured by construction** —
the meter calls the factor unbounded — so this is a declared bias with a known sign and an unknown
size, not a correction.
⛔ **No verdict in this document moves**: its primary reading is a SIGN test across problems, the
floors are not large enough to flip a per-problem sign at these margins, and every per-problem
magnitude was already below the registered resolvable floor and reported as such.

## ⚖️ ADDENDUM — O37, 2026-12-15: IN THE CLAUDE LANE, MOST SUCCESSFUL SHELL COMMANDS REACHED THE SUBJECT AS `Exit code 1`. APPENDED; everything above is unchanged.
*bench.* The Claude cells' fence refuses a write Claude Code makes after each successful Bash command, and the refusal becomes the call's exit
status. A real failure still shows its own exit code. It holds in both arms; this file names or holds 3 affected cells. Whether any
outcome or cost above moved, and its sign, is NOT measured. Source: `evidence/o37-claude-exitcode-2026-12-15/` and census ADDENDUM 55.

## ⚖️ ADDENDUM — 2026-12-22: WHAT AMENDMENT 26 SAYS, AND WHERE IT IS. APPENDED; everything above is unchanged.
*bench.* This file cites AMENDMENT 26 in §1, §4 and §6, and a reader finds no such file here. It stands in the harness's private tree, committed there on 2026-09-09 at 08:48:38 PDT. Its
sha256 is `e613a4885ba6ff9aeaf835ece34e2c77ca09aeebae3dec779ddc0202399dd356` (9,791 bytes). The launcher wrote that digest beside the three cells at 08:59:00, and the first commit that a subject made in any of them is from 09:00:35.
**Nobody outside can check that order:** the commit and the digest are our own records, and this note is written three months later. So "pre-registered" in the heading of §4, and "registered"
in its table, mean written down before the run in our own record, not registered where the public could see it. The file itself stays private, because it names the accounts of the run.
Its parts that this file relies on follow, copied by a script from that commit.

From its §3, the harness (§1 above cites it):
> * **Harness: the `6b6fc12` export**, not matrix #1's own `eee8d83`. Driven before choosing: the same
>   `--arm plain --budgets pricing` cell built from both exports **with the nonce pinned** has a
>   byte-identical subject-facing tree (`4735bd20…` over `git ls-files` in `repo/`, both), and
>   `git diff eee8d83 6b6fc12 -- tasks/systems-v3` is empty. `6b6fc12` additionally writes a build-time
>   provenance receipt, which matrix #1 lacks.

Its §4, §5 and §8, whole (§4 and §6 above cite the last two):
> ## §4 — THE DECLARED SET IS AMENDED
> `score_matrix1.py` **reads a declared set and never a glob** — by design, because a glob silently
> pooled matrix #1 with stage 1 and with the pricing set. Cells in a fresh root are therefore invisible
> to it. This amendment declares `~/cells-n3-topup` into matrix #1's set, exactly as §12 declared the
> three smoke cells. **Until the scorer's declared set is edited to match this section, these cells
> score nowhere** — running them without that edit spends money for no datum.
>
> ## §5 — WHAT THIS CANNOT CHANGE, COMPUTED IN ADVANCE
> A fourth value moves a median only between two extremes (the new cell arbitrarily cheap, or
> arbitrarily expensive). Computed 2026-09-09 from the scorer's own printed cells, **before the cells
> ran**:
>
>     problem    premium now (n=3)    premium range at n=4    can it reach 1?
>     FreeList   2.7306x              2.0242x .. 2.8070x      NO
>     LRU        1.4465x              1.2826x .. 1.5537x      NO
>     Paxos      2.6514x              2.4306x .. 3.1786x      NO
>
> ⇒ **NO OUTCOME OF THIS TOP-UP CAN CHANGE THE PRIMARY READING.** The sign test stays 5 of 5,
> p = 0.0312, whatever the three cells cost. FreeList's worst case (2.0242×) also stays above the
> registered 2.0072× floor, by a margin of +0.0170 — thin, and stated here so it is not discovered
> later as a surprise.
> ⛔ **AND THE CONVERSE, WHICH IS THE HONEST HALF: because it cannot change the verdict, it cannot
> confirm it either.** This adds precision, not independent replication. Nobody may describe these
> three cells as corroborating matrix #1.
>
> ## §8 — DECLARED HETEROGENEITY, BECAUSE IT IS REAL
> * Three of twelve conditions will sit at n = 4 while nine sit at n = 3. At n = 4 `statistics.median`
>   averages the two middle values; at n = 3 it takes the middle one. **The estimator's behaviour
>   therefore differs between the topped-up conditions and the rest**, and that is declared here rather
>   than left to be noticed.
> * **Realised concurrency.** The launcher uses matrix #1's own `-ge 4` gate, but a three-cell queue
>   realises **3-wide**, not 4. Matrix #1's RESULT file records contention as a confound (stage 1 was
>   ~1-wide against matrix #1's 4-wide), so this is named, not claimed away. 3-wide is also exactly what
>   the §12 smoke cells ran at — all three started `2026-09-08T16:28:37Z`.

## NOTE 1 (2026-12-23, bench) on §5: LRU's premium is no longer the closest to 1.0 — appended; no figure moves
§5 says that LRU's premium under reading B "is the closest to 1.0 any premium has come in this campaign". It was, when this file was committed. The statement arm, whose result came later on the same day, has 0.9384x for Crc32, which is nearer to 1.0 than 1.1521x.
Found by the seat `paper`, which held the reasons of the published results against their tables.

## ⚠️ ERRATUM (2026-12-23, bench) to the O37 ADDENDUM of 2026-12-15 above: its count of affected cells is too low. APPENDED; everything above is unchanged.
*bench.* The count is 39, not 3. 3 is how many affected cells this file NAMES. The figures of this file rest on 43 cells of the Claude lane
(`RESULT-posthoc-correctness-verdicts-2026-09-09.tsv`). The census has transcripts of only 39, and all of these are affected. For the other 4 it is
not known. Of all these, `d6b53ee4` also shows the salt-diet gate failing at its own selftest (the O37 addendum of 2026-11-15;
`evidence/o37-claude-gate-mkdtemp-2026-11-15/`). No other figure moves. Source: `evidence/o37-exitcode-holds-2026-12-23/` and census ADDENDUM 62.
