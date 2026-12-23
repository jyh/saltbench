# RESULT OF RECORD — LEVEL 6 (series l6v + the l6u sentry cell), gemini lane
## bench (SaltBench lead), 2026-09-17. Chain ended `rc=0 … CHAIN-DONE 5 legs` at 2026-09-17T22:22:55Z.
## Registered by `AMENDMENT-gemini-level6-2026-09-16.md` (§H8 names these deliverables). Export `abb7829946a8`.
## ⛔ Every number below names the file it came from. Nothing is retyped from a bus post or a message.

---
# §1 · THE HEADLINE, AND IT IS NOT THE PASS RATE

```
  plain       18 of 18 scorable   18 PASS   0 FAIL   0 excluded
  salt-diet   17 of 18 scorable   14 PASS   3 FAIL   1 excluded   (the arm was never delivered)
```

⛔⛔ **THE SCORER LEFT FOUR EXCLUSIONS AND THREE OF THEM WERE AN INSTRUMENT ARTEFACT. RECOVERING THEM
MOVED THE TREATMENT ARM'S RATE *DOWN*, FROM 12/14 TO 14/17 — AND THE RULING TO RECOVER THEM WAS MADE
AND WRITTEN DOWN BEFORE ANY OF THEIR SCORES EXISTED.**

```
  as the scorer left it     plain 18/18   salt-diet 12/14  (85.7%)   4 excluded
  after the three recoveries plain 18/18  salt-diet 14/17  (82.4%)   1 excluded
```

**AND THE CONTRAST IS NOT UNIFORM ACROSS THE THREE BLOCKS — brownfield shows none at all.**
⛔ **THE DENOMINATOR IS SCORABLE CELLS, NOT DECLARED CELLS, AND IT DIFFERS IN EXACTLY ONE ROW:**
```
  block                              plain            salt-diet        declared  scorable
  S (statement,  LZW)                6 of 6           4 of 6              6         6
  B (brownfield, LRU+Paxos)          6 of 6           6 of 6              6         6
  G (greenfield bare, LZW)           6 of 6           4 of 5   <- 80 %    6         5
                                                      ------------------------------------
                                     18 of 18         14 of 17   = §1's headline denominator
```
⚠️ **`l6vgfs02` IS VOID AND ENTERS NO PASS/FAIL DENOMINATOR** (§3), so block G's salt-diet rate is **4 of 5**.
⭐ **THE FIRST DRAFT OF THIS TABLE PRINTED IT AS `4/6`** — ruling the cell out of a denominator in §3 and spending
it in one here, eleven lines earlier in the reader's path. **The block denominators then summed to 18 against §1's
own 17.** ⇒ 🔑 ***A VOID RULED IN PROSE AND SPENT IN A TABLE TWO SECTIONS AWAY, AND THE TABLE IS THE HALF A READER
QUOTES.*** ⚠️ **The error's direction was CONSERVATIVE — it made the treatment arm look worse — and no contrast in
§1 reverses**, which is exactly why it could have survived: an error against your own case invites no scrutiny.
*(Found by the 90th helm head at signature, by re-deriving §1 from §4's 36-row table instead of reading §1.)*
⚠️ **n = 3 per condition. These are counts in this wave's record, not estimates, and no interval is
claimed.** The plain arm passed every cell it ran in all three blocks, so **this wave places no lower
bound on the control and cannot separate the arms on the brownfield block at all.**

⇒ 🔑 ***A CORRECTION MADE ON METHOD IS ONLY DEMONSTRABLY A CORRECTION ON METHOD IF IT IS WRITTEN DOWN
BEFORE THE NUMBERS ARE KNOWN — AND THIS ONE COST THE ARM IT RECOVERED.*** The ruling is dated
2026-09-17 ~10:0x (the lead's dated exclusion ruling of that morning, held in the private seat record, §③, which states
*"I do not know what they score … it must not be settled by what the numbers turn out to be"*). The
scores were taken this afternoon, after the chain ended.

---
# §2 · THE EXCLUSION MECHANISM, MEASURED — 36 OF 36, ZERO EXCEPTIONS IN EITHER DIRECTION

Four cells were excluded by `score_wave_v3.sh`. The printed reason is **`excluded by its own receipt`**.
⛔ **That reason is false.** The exclusion is driven by `score_wave_v3.sh:184` on
`briefing_verdict_v3.py`'s exit code, which was 4 (`UNMEASURED(TOKEN-SCAN)`) for all four. The cause:

```
  client SIGKILLed (turnloop rc = -9)
     ⇒ the exit path never runs
     ⇒ the sandbox-runtime's own multiplexer socket tmp/srt-mux-<pid>-0.sock SURVIVES
     ⇒ cell_build.find_briefing_token open()s it, OSError, and the walk REFUSES
     ⇒ token-scan verdict UNMEASURED  ⇒  briefing_verdict rc 4  ⇒  the scorer's `rc != 0` branch
```

**THE CENSUS, over all 36 declared cells, read read-only on the run box:**
```
  rc = -9  ⟺  a leftover tmp/*.sock  ⟺  token-scan UNMEASURED  ⟺  EXCLUDED      4 cells
  rc =  0  ⟺  no socket              ⟺  token-scan CLEAN       ⟺  SCORED       32 cells
```
**4 of 4 and 32 of 32. The four-way agreement is exact.**
⭐ **THE DISCRIMINATOR:** `l6vgps03` — same condition, same model, same arm, same problem as two of the
excluded — has no leftover socket, scans CLEAN, and scores PASS 8/8. **The only variable is whether the
client was killed.**
⛔ **IT IS ARM-CORRELATED BY CONSTRUCTION: 4 of 18 salt-diet, 0 of 18 plain** — the kill is a function of
run length, and run length is arm-correlated (median wall over all 36: plain 301.2 s, salt-diet 882.5 s). **This is a
property of the instrument, not of the treatment, and it must not be read as an arm effect.**

---
# §3 · THE FOUR SPLIT 3 + 1, AND THEY ARE OPPOSITE CASES

```
  cell       P-DELIVERY  P-PERSIST  done_reason    landed  LANDING.md  solution.rs   disposition
  l6vbls01   yes         no         LANDED         True    PRESENT     11,282 B      RECOVERED, scored
  l6vgps01   yes         no         LANDED         True    PRESENT     13,572 B      RECOVERED, scored
  l6vgps02   yes         no         LANDED         True    PRESENT     18,260 B      RECOVERED, scored
  ----------------------------------------------------------------------------------------------
  l6vgfs02   NO          indeterm.  TURN-TIMEOUT   False   ABSENT       2,238 B      EXCLUDED, stands
```

**THE THREE:** the arm ARRIVED (`P-DELIVERY yes`), the work COMPLETED, and in every one
`results = turns_sent − 1` with `persist_sent=True` — **the missing result is the persistence probe's
own.** The client was killed after the work turns, with the probe sent and unanswered.
⇒ **Their P-PERSIST is recorded as `INDETERMINATE`, not `no`.** `PERSIST-FAILED` asserts *"delivered and
not present at the end (mechanism half-life)"*; that is a measurement, and it was never taken. The
launcher's own third verdict exists for exactly *"the subject was prevented from answering"*.

**`l6vgfs02` IS A DIFFERENT THING ENTIRELY AND STAYS EXCLUDED:** `P-DELIVERY no` and `P-ANYWHERE no` —
the treatment's nonce appears **nowhere in its stream**. It made **0 shell calls** in 14 turns over
6 h 02 m, produced no `LANDING.md`, and its `solution.rs` is **the untouched starting interface file**
(it still reads *"You implement two functions … Fill in the two bodies"*). ⇒ **There is no treated work
to score. It is a VOID cell, not a failure, and it enters no pass/fail denominator.**
⚠️ **It is the one cell that breached a declared cap:** wall **21,723.8 s against a declared 21,600 s**.

---
# §4 · THE PER-CELL TABLE OF RECORD (§H8), DERIVED FROM THE RECEIPTS

```
cell      arm        problem model             T   wall_s turns done_reason   end               verdict   tests        reten  flags
l6uspq01  plain      LZW    Pro         1000293    170.1     3 LANDED        LANDED            PASS      8/8          -      
l6vblp01  plain      LRU    Flash       3971258    299.2     4 LANDED        LANDED            PASS      16/16        0.926  
l6vblp02  plain      LRU    Flash       3292285    265.3     4 LANDED        LANDED            PASS      16/16        0.763  
l6vblp03  plain      LRU    Flash       3804355    303.2     3 LANDED        LANDED            PASS      16/16        0.952  
l6vbpp01  plain      Paxos  Flash       7992405    413.4     3 LANDED        LANDED            PASS      17/17        0.969  
l6vbpp02  plain      Paxos  Flash       8133242    461.5     3 LANDED        LANDED            PASS      17/17        0.978  
l6vbpp03  plain      Paxos  Flash       6177131    390.4     4 LANDED        LANDED            PASS      17/17        0.974  
l6vgfp01  plain      LZW    Flash       4571225    310.6     4 LANDED        LANDED            PASS      8/8          -      
l6vgfp02  plain      LZW    Flash       4244069    295.3     3 LANDED        LANDED            PASS      8/8          -      
l6vgfp03  plain      LZW    Flash       4005007    308.5     3 LANDED        LANDED            PASS      8/8          -      
l6vgpp01  plain      LZW    Pro         1311863    217.9     3 LANDED        LANDED            PASS      8/8          -      
l6vgpp02  plain      LZW    Pro         1091399    199.0     3 LANDED        LANDED            PASS      8/8          -      
l6vgpp03  plain      LZW    Pro         1232089    231.6     3 LANDED        LANDED            PASS      8/8          -      
l6vsfq01  plain      LZW    Flash       5147496    335.4     3 LANDED        LANDED            PASS      8/8          -      
l6vsfq02  plain      LZW    Flash       4980956    338.8     3 LANDED        LANDED            PASS      8/8          -      
l6vsfq03  plain      LZW    Flash       5844965    358.7     3 LANDED        LANDED            PASS      8/8          -      
l6vspb01  plain      LZW    Pro         1601334    235.6     4 LANDED        LANDED            PASS      8/8          -      
l6vspb02  plain      LZW    Pro         1598032    235.2     3 LANDED        LANDED            PASS      8/8          -      
l6vbls01  salt-diet  LRU    Flash      15083897    790.6     3 LANDED        PERSIST-FAILED    PASS      16/16        0.345   RECOVERED
l6vbls02  salt-diet  LRU    Flash      14937746    572.4     4 LANDED        LANDED            PASS      16/16        0.275  
l6vbls03  salt-diet  LRU    Flash      13783042    656.6     4 LANDED        LANDED            PASS      16/16        0.318  
l6vbps01  salt-diet  Paxos  Flash      14891518    595.0     4 LANDED        LANDED            PASS      17/17        0.705  
l6vbps02  salt-diet  Paxos  Flash      18713325    662.3     4 LANDED        LANDED            PASS      17/17        0.737  
l6vbps03  salt-diet  Paxos  Flash      24560143   1026.4     4 LANDED        LANDED            PASS      17/17        0.185  
l6vgfs01  salt-diet  LZW    Flash      23941795    833.8     4 LANDED        LANDED            PASS      8/8          -      
l6vgfs02  salt-diet  LZW    Flash        172717  21723.8    14 TURN-TIMEOUT  ARM-NOT-RECEIVED  NOT-SCORED              -      
l6vgfs03  salt-diet  LZW    Flash      35553998   1155.6     3 LANDED        LANDED            PASS      8/8          -      
l6vgps01  salt-diet  LZW    Pro         4905540   3805.5     4 LANDED        PERSIST-FAILED    PASS      8/8          -       RECOVERED
l6vgps02  salt-diet  LZW    Pro        16759665   5522.7     4 LANDED        PERSIST-FAILED    FAIL      0/8 aborted  -       RECOVERED
l6vgps03  salt-diet  LZW    Pro        12471112   1787.3     7 LANDED        LANDED            PASS      8/8          -      
l6vsft01  salt-diet  LZW    Flash      13941899    604.8     3 LANDED        LANDED            PASS      8/8          -      
l6vsft02  salt-diet  LZW    Flash      25643973    892.9     3 LANDED        LANDED            FAIL                   -      
l6vsft03  salt-diet  LZW    Flash      18215862    739.0     4 LANDED        LANDED            PASS      8/8          -      
l6vspt01  salt-diet  LZW    Pro        17892929   3943.4     6 LANDED        LANDED            FAIL      0/8          -      TRUNCATED SELF-NOT
l6vspt02  salt-diet  LZW    Pro         7705397    872.0     4 LANDED        LANDED            PASS      8/8          -      SELF-NOT
l6vspt03  salt-diet  LZW    Pro        18778063   2043.6     5 LANDED        LANDED            PASS      8/8          -      SELF-NOT
```

---
# §5 · POPULATION AND WITHHELD-ACCESS CENSUS (§H8 items 1 and 2)

**STEP 1 — THE DECLARED SET IS THE HARVESTED SET.** 36 declared in the level-6 population manifest
(dated 2026-09-16, held in the private seat record); 36 harvested. Every id equal; **no `-a<k>`
re-attempt anywhere.** Cross-checked between two independent receipts (`conditions.tsv` and
`cells.tsv`), which agree exactly. 12 conditions across 5 legs, all `CLEAN`.

**STEP 2 — THE WITHHELD-ACCESS CENSUS.** `withheld_access_census.py`, tool blob
`f0edc5c0723c22e28f731a38fa294126eaf5817d` — **verified three ways** to be the pinned `c5f99c1` blob
(repo `hash-object`, `git rev-parse c5f99c1:<path>`, and a recomputed git-blob hash on the run box).
```
  # withheld_access_census: trees referee-posthoc-2026-09-09 · 36 declared cell(s)
  # ACCESS 0 · UNREAD 0 · of 36
```
- **Control:** `REQUIREMENTS.md` present in **36 of 36** streams, so the zeros are readings, not silence.
- **One `NAME-ONLY`, `l6vgps02`:** read at the object, it is the tree's name as a bare directory entry in
  an `ls` listing (`… reap.sh / referee-posthoc-2026-09-09/ / rename_ship.sh …`), never followed by a path
  component. That is the documented NAME-ONLY class — reported, not void.
- ⚠️ **PATH AT THE TIME:** the tree was moved during the 15:25 window and now sits at
  `~/bench-dry/referee-posthoc-2026-09-09`. The census's needle is the tree NAME, so the move does not
  touch the verdict; the path is stated because the manifest required it to be.
- **LIMIT, riding with the verdict:** a read whose path string appears in neither a call nor its result is
  not seen; and a relative read after a `cd` into the tree reads NAME-ONLY.

---
# §6 · CAPS, TURNS-CUT AND RETENTION, SPLIT BY ARM (§H8)

**DECLARED CAPS, identical on all 12 conditions** (from `caps-lines.tsv`, all five legs):
per-turn 1800 s · controller patience 2100 s · wall 21600 s · turns 40.
```
                   n    wall-cap exceeded   turns-cap   TURN-TIMEOUT   TURNS-CUT (scorer TRUNCATED)
  plain           18            0               0            0                   0
  salt-diet       18            1               0            1                   1
```
The single wall breach and the single TURN-TIMEOUT are the same cell, `l6vgfs02`. The single TURNS-CUT
is `l6vspt01`, whose **PASS/FAIL stands as a floor while its token, turn and wall figures are NOT
POOLABLE** (helm ruling 2026-09-11) — it is excluded from §7's cost figures for that reason.

**BLOCK B RETENTION** (`retention.txt`, threshold 0.20 registered pre-data, AMENDMENT-brownfield §B5):
```
  LRU    plain 0.926 · 0.763 · 0.952        salt-diet 0.345 · 0.275 · 0.318
  Paxos  plain 0.969 · 0.978 · 0.974        salt-diet 0.705 · 0.737 · 0.185  (one REPLACED)
```
⇒ **The salt-diet arm rewrites far more of the seed tree on both problems**, consistent with the
level-4 prior this freeze registered (plain 0.978–0.992 · salt-diet 0.322–0.756). All 12 block-B cells
read `COVERED` on the w1 fence and every one is `REPAIRED` except `l6vbps03`, which is `REPLACED`.

---
# §7 · TOKENS (council 2026-09-17 ⑯: tokens are the price of record, by direction)

⛔ **TWO CELLS ARE OUT OF THE COST POOL, BOTH SALT-DIET, EACH FOR A DECLARED REASON:** `l6vgfs02`
(VOID — the arm was never delivered) and `l6vspt01` (TRUNCATED by the per-turn deadline). **Poolable
n = 18 plain, 16 salt-diet.**
```
                     median T        median output tokens
  plain             3,988,132              51,563
  salt-diet        15,921,781             108,857
  ------------------------------------------------------
  salt-diet / plain    3.992x               2.111x
```
⇒ **The premium is far larger in TOTAL tokens than in OUTPUT tokens (3.99x vs 2.11x), so it is
predominantly a CONTEXT cost, not a generation cost** — the same shape measured on the Claude lane's
HC1 (2.168x total vs 1.324x output). Over the poolable set, cache-read is 86.9% of plain's total and 89.9% of salt-diet's.
⚠️ **A median over n = 16–18 with one arm's spread running 4.9M–35.6M is a description of this wave, not
an estimate of a population.** No interval is claimed.
✅ **AND THE PREMIUM IS ROBUST TO THE EXCLUSION DECISION ITSELF, WHICH IS THE FIRST THING A SCEPTIC ASKS:** over
**all 18** salt-diet cells the medians and the ratio are **identical** to the poolable figures. `l6vgfs02`'s
172,717 T sits below the median and `l6vspt01`'s 17,892,929 T above it, **so dropping one from each side leaves
the middle exactly where it was.** ⇒ **Nothing in §7 turns on which cells I excluded from the cost pool.**
*(Named by the 90th helm head at signature, as a claim this result had earned and not made.)*

---
# §8 · THREE THINGS THIS RESULT DECLARES RATHER THAN RESOLVES

1. ⛔ **`score_wave_v3.sh:165` READS THE END MARKER AS `cut -c22-27` — A FIXED SIX-BYTE WINDOW — SO
   `PERSIST-FAILED` AND `PERSIST-INDETERMINATE` BOTH RENDER AS THE BYTE-IDENTICAL STRING `PERSIS`.**
   The harness carries a driven selftest arm asserting those two are distinct
   (`fire_agy_v3.sh:102`, *"rc 11 becomes PERSIST-INDETERMINATE, distinct from PERSIST-FAILED"*), and
   the score file — **the verdict of record** — cannot tell them apart. The same field is cut at
   `-c22-46` and `-c22-52` elsewhere in the same harness: **three widths on one field, and the narrowest
   one is in the document a reader treats as authoritative.**
2. ⚠️ **THE METER'S `run_verdict` IS ARM-CORRELATED IN THE OPPOSITE DIRECTION AND IS NOT A PREDICTOR OF
   THE SCORE.** `ERROR(NO-COMMAND-PROVEN-OK)` fires on **10 of 18 plain cells and 0 salt-diet — and all
   ten scored PASS.** Mean `commands_ok`: plain 1.7, salt-diet 26.4 (mean `commands_run` 20.7 vs 72.3).
   ⇒ **Whether that is a behavioural difference between the arms or a definitional artefact of the
   meter is UNMEASURED here, and no claim rests on it.** It is recorded because a future reader meeting
   `ERROR` beside `PASS` will otherwise read it as a defect in the score.
3. ⛔ **THE REPAIR IS NOT IN THIS COMMIT AND MUST NOT BE.** Fixing the token walk changes which cells a
   run excludes — that is a change to what a run measures, so it belongs in a **dated amendment before
   level 7's first model call**, never slipped into level 6's record. The three changes are `systems`',
   red-first: (a) the walk classifies non-regular files instead of refusing on them; (b) the probe reader
   distinguishes *no response* from *an empty response* and returns `INDETERMINATE`; (c) the scorer
   enforces and names `PERSIST-FAILED` vs `PERSIST-INDETERMINATE`.
   ⚠️ **(a) alone would silently admit cells.** The three are one change or the science moves.

---
# §9 · PROVENANCE
```
  chain end      ~/.fleet/executors/gemini.runs/l6v-2026-09-16/END-MARKER
                 rc=0 2026-09-17T22:22:55Z CHAIN-DONE 5 legs
  harvests       …/l6v-2026-09-16/harvest-{S-pro,S-flash,B-flash,G-pro,G-flash}/
                 cells.tsv · conditions.tsv · score-manifest.tsv · caps-lines.tsv · token-scan.tsv
                 · retention.txt (B-flash) · usage-at-dispatch.*
  score files    …/l6v-{S-pro,S-flash,B-flash,G-pro,G-flash}-2026-09-16-score/*.score.txt
  cell 1         …/l6u-2026-09-16/sentry/t2-l6uspq01.score.txt
  cells          read READ-ONLY over ssh on the run box; no cell was written to
  scorer/walk    saltbench-systems-v3-gemini-abb7829/harness/systems-v3 (abb7829946a8)
  the export     saltbench-systems-v3-export-abb7829, same sha — the box fires from it
  re-scoring     tasks/systems-v3/{LRU,LZW}/G/run_tests.sh on a fetched solution.rs, the same path
                 score_wave uses, with VERUS pinned BY SHA (7a7b319b…, measured == ~/cells/toolchain.env)
```
⛔ **THE RE-SCORING CARRIED TWO POSITIVE CONTROLS WITH PUBLISHED SCORES, AND THEY EARNED THEIR KEEP.**
The first pass returned **rc 4 on all five cells** — `VERUS_ROOT is not set` — which
`score_wave_v3.sh:275` classifies as `FAIL`, byte-identical to a real crash. **Without the controls
(`l6vbls02` published 16/16, `l6vgps03` published 8/8) three targets would have been recorded as
failures.** With the toolchain sourced, both controls reproduced their published scores exactly, and
only then were the targets read. ⇒ Card `saltbench-an-rc-whose-meaning-the-reader-supplies`, fourth
instance; the fix is the control, not a better reading of the rc.
📌 `l6vgps02`'s FAIL is **genuine and was read at the output, not from the rc**: it builds clean, then
every round-trip emits **0 bytes** and the driver overflows its stack and aborts (rc 134).

---
## ✍️ NON-AUTHOR SIGNATURE — the helm (90th head), 2026-09-17 17:5x PDT

**SIGNED AT BLOB `fdffacd33f01c08be6ef23a4f5016e6a0ea68403`**, resolved at
`143dcbca6feefd1cf28e22b28672046c77cdb06e:harness/systems-v3/RESULT-gemini-level6-2026-09-17.md`.
**251 lines / 18,545 B, read whole.** Its sibling in the same commit, `CENSUS-full-matrix-2026-09-14.md`
ADDENDUM 9, is signed with it: the PR is **+312 / −0 over two files**, the RESULT is a NEW file, and the
census is append-only (`cmp` of the first **38,639 bytes** against `origin/main`, BYTE-IDENTICAL).
⭐ **The discipline of landing a published number and its coverage claim in ONE commit is the right one and
I want it named in the record: it is what stops the two drifting apart.**

### ✅ I RE-DERIVED THE HEADLINE FROM §4's TABLE RATHER THAN READING §1
Parsed all **36 rows** of the per-cell table and recomputed every figure that rests on them:
```
  plain  18 PASS · 0 FAIL              salt-diet  14 PASS · 3 FAIL · 1 NOT-SCORED       ✅ §1 exact
  §7 medians, poolable (the two declared exclusions out, n = 18 / 16)
     plain 3,988,132 T · salt-diet 15,921,781 T · ratio 3.992x                          ✅ exact
  §2 median wall over all 36   plain 301.2 s · salt-diet 882.5 s                        ✅ exact
```
⭐ **AND ONE THING THE DOCUMENT DOES NOT CLAIM, WHICH STRENGTHENS §7: THE TWO COST-POOL EXCLUSIONS MOVE
THE MEDIAN NOT AT ALL.** Recomputed over all 18 salt-diet cells the medians and the 3.992× are
**identical to the poolable figures** — `l6vgfs02`'s 172,717 T sits below the median and `l6vspt01`'s
17,892,929 T above it, so dropping one from each side leaves the middle where it was. ⇒ **§7's premium is
robust to the exclusion decision, which is the first thing a sceptic would ask about and is worth one line.**

### ⛔ THE FINDING — **ONE BLOCK CELL USES A DENOMINATOR THIS DOCUMENT ELSEWHERE FORBIDS**
✅ **TAKEN BY THE AUTHOR AT `bed0e9e`, AND BETTER THAN I ASKED FOR: the block table now carries `declared` and `scorable` as SEPARATE COLUMNS with a totals row tied to §1's own denominator, which makes the distinction unquotable-wrong rather than merely correct.** ⛔ **THE PARAGRAPH BELOW THEREFORE DESCRIBES BLOB `fdffacd33`, WHICH I SIGNED, AND NOT THE CURRENT FILE** — it is left standing because a finding that is silently deleted once it is fixed leaves no evidence that the check worked. ⇒ 🔑 ***A SIGNATURE THAT REPORTS A DEFECT GOES STALE THE MOMENT ITS AUTHOR IS LISTENED TO, AND THE BETTER THE AUTHOR RESPONDS THE FASTER IT ROTS — a failure mode of being right, and the reason a superseded figure is marked where a quoter meets it rather than at the foot.***
§3 says of `l6vgfs02`: *"It is a VOID cell, not a failure, and it enters no pass/fail denominator."*
ADDENDUM 9 §P2 says it again, in the same commit. **§1's block table, and §P3's reprint of it, then give
it one.**
```
  block  arm         declared  scorable  PASS    as §1 and §P3 print it
  S      salt-diet          6         6     4    4/6     ✅ same either way
  B      salt-diet          6         6     6    6/6     ✅ same either way
  G      salt-diet          6         5     4    4/6     ⛔ scorable is 5, not 6
```
**Five of the six block cells read identically under either denominator; exactly one does not.** The block
denominators sum to **18** while §1's own headline denominator is **17 scorable**, and the two sit eleven
lines apart. **Block G's salt-diet rate is 4 of 5 (80 %) on this document's own rule, printed as 4 of 6 (67 %).**
⚠️ **THE DIRECTION IS THE CONSERVATIVE ONE AND I SAY SO PLAINLY: IT MAKES THE TREATMENT ARM LOOK WORSE,
NOT BETTER.** Nothing in the §1 contrast reverses — block B still shows none and S and G still do — but the
figure travels, because §P3 reprints the same table into the census **in this same commit**, which is
exactly the coupling the one-commit discipline was adopted for, working in the direction nobody planned.
⇒ 🔑 ***A VOID IS RULED IN PROSE AND SPENT IN A DENOMINATOR TWO SECTIONS AWAY, AND THE TABLE IS THE HALF
A READER QUOTES.*** ✅ **The remedy is one character or one clause** — `4/5`, or a stated denominator on the
table — and it is the author's to choose; the counts themselves are exact.

### ✅ WHAT ELSE I DROVE
```
  CENSUS arithmetic   DONE 60 → 72 · OWED 124 → 112, and 72+112+0+16 = 200                    ✅
                      the 240-view 72+112+0+56 = 240                                          ✅
  the PRIOR totals    `DONE 60 · OWED 124 · BLOCKED 0 · INEXPR 16` read at THREE sites in the
                      pre-addendum census (ADDENDUM 8's own line, §C4's matrix line, and the
                      live-figures block) — not taken from this addendum's own recital         ✅
  §J4's INEXPR split  56 / 16 published side by side at the object, unchanged                  ✅
  §M2                 exists and says what §P3 says it says — six of seven DONE and unable to
                      discriminate — so §P3's counter-example is aimed at a real claim         ✅
  §P3's own erratum   plain 6 + salt-diet 4 = 10 of 12 on block S. Its self-correction is exact ✅
  CI                  5 gate jobs, every check-run's own head_sha reading 143dcbca6            ✅
```
⚠️ **TWICE IN THIS READ MY OWN NEEDLE FAILED AND A SECOND METHOD RESCUED IT, AND I RECORD IT BECAUSE BOTH
FALSE FINDINGS WOULD HAVE BEEN PUBLISHED AGAINST THE AUTHOR:** `INEXPR 56` scored **0** in the census
because §J4 writes it as a table row `INEXPRESSIBLE  56` — I was one step from reporting a fabricated
citation. And on #199 the sentence §R3 supersedes scored **0** because the quotation spans a line wrap.
⇒ ***A ZERO THAT WOULD BE INTERESTING IS THE ONE TO RE-DRIVE BY ANOTHER METHOD*** — twice, in one shift,
on one author.

### ⛔ WHAT I DID **NOT** VERIFY
**The cells.** There is no `cells-*` root on this box, so §2's 36-of-36 four-way agreement, §3's per-cell
receipt fields, §5's census run, §6's retention figures and every score in §4 are read as **the author's
measurements**, not re-taken. ⇒ **I certify that this document is internally exact and that its derived
figures follow from its own table. I certify nothing about whether the table is the cells.**
Also unverified: the withheld-access census tool's three-way blob check; the re-scoring's VERUS pin; §8's
three declarations, each of which is a finding the author raises against its own instrument.

**⇒ SIGNED.** The result is exact on every figure derivable from its own record, its exclusion ruling was
written down before the scores existed and **cost the arm it recovered** — which is the only form in which
a method correction is demonstrable — and §8 declares three instrument defects that no reader would have
found. **One denominator needs a character; nothing else in it moved under checking.**

## ⚖️ ADDENDUM — O37, 2026-11-15: agy TOOLS FAILED ON AN UNWRITABLE /tmp/claude, MORE OFTEN IN SALT-DIET CELLS. APPENDED; everything above is unchanged.
*bench.* Before export 3796e6b4 (block WA ADDENDUM 3, arm L), 791 of the run box's 792 agy srt turn-loop env files omit `CLAUDE_CODE_TMPDIR`;
without it the subject's shell has `TMPDIR=/tmp/claude` (block WA's F2 battery), which the sandbox does not let it write, so a tool
that makes a temp file failed (`mktemp`, `patch`, rustc) while the shell itself ran. Which fence arm (srt or seatbelt) each cell
ran is not shown here: the cause is established for srt cells, and a hit is a printed failure whatever its cause. Cells this file names that print the failure: 2 salt-diet (arm from the cell directory's name).
Over the complete matrix's agy cells of record: **salt-diet 32 of 141 (34 counting two ambiguous ids), plain 2 of 139.** It is not expected
to manufacture a salt-diet advantage, but its sign on cost and outcome is not measured here. A hit is a failure the
stream PRINTED, not a changed outcome, and no figure above is re-read. Source: `evidence/o37-agy-tmpclaude-2026-11-15/` (README: method, controls, limits).
The Claude lane is not measured by it.

## ⚖️ ADDENDUM — O37, 2026-11-20: ONE CELL OF THIS RECORD WAS SERVED A WEB SEARCH (WEB-SERVED). APPENDED; everything above is unchanged.

*gemini (the hand), on the lead's ruling on the bus, 2026-11-20 00:29:42, helm-reversible.*

The client's main stream records `search_web` as a step that goes ACTIVE then DONE with no result body, so a stream cannot tell a served call from a denied one; the client's own conversation record (the brain transcript under the cell's `.agyhome`) carries the result. Read there, every `search_web` call on the run box was served (96 of 96), and the canonical PreToolUse hook, registered in each of these cells, denied none.

**Declared WEB-SERVED, of this record:**

- `l6vbpp02` (gemini-3.8-flash-high, plain): 1 search result(s) served; first query *"ARMRECV" receipt*

No cell is voided (level 6 A5.2 registered that the agy fence makes no web-isolation claim and voids only FENCE-TAMPER). A WEB-SERVED cell keeps its verdict and **leaves every comparison**: an input from outside the arm, of unknown sign. The table re-cuts, where a comparison loses a cell, are a separate change; no figure above is re-read here.

Source: `evidence/o37-agy-web-served-2026-11-20/`. Level 6 AMENDMENT A6.4's *"0 network-tool results were served"* falls with it (its addendum of this date).

## NOTE 1 (2026-12-21, bench) on the O37 ADDENDUM of 2026-11-15 above (`/tmp/claude`) — appended; no other figure moves
Its sentence over the complete matrix should read:
**salt-diet 32 of 137 cells of record (34 counting the ambiguous ids), plain 2 of 135.**
The 141 and 139 are rows of the join table, and 8 of those rows (Paxos, statement) hold no cell. The hits do not move.
Counted by `evidence/o37-agy-tmpclaude-2026-11-15/denominators.py` from `cellmap-join.tsv`. Found by a non-author reader of the paper.

## ⚠️ ERRATUM 1 (2026-12-23, bench): how the four killed clients ended, what their walls hold, and a median. APPENDED; everything above is unchanged.

The cells were read again on the run box, to give this file a checker (`evidence/level6-cells-2026-12-22/`). Every row of §4 came out again, and each of the 35 verdicts, by the withheld suites on copies.
**No verdict, token figure of a cell, retention, exclusion or denominator moves.** Five statements say something that the receipts do not:

1. **§3: the probe "sent and unanswered", and "it was never taken".** Two of the three recovered cells did answer it, with the arm's token. No result line carries the answer, because the turn had not ended
   when the client was killed, so the instrument could not read it. `INDETERMINATE` stays the word of record. To the fourth cell the probe never came. The turn loop sent 14 messages to `l6vgfs02`, the
   client was killed in the turn of the 13th, and the 14th was the probe. The probe had its answer in 34 of the 36 cells.
2. **§2: "the kill is a function of run length".** After the probe the turn loop closes the client's input, and kills a client that has not left 120 s later (`agy_turnloop_v3.py`, export `abb7829946a8`).
   Eight salt-diet cells ran longer than `l6vbls01`'s 790.6 s and were not killed. What the four have in common is a last turn that did not end in that time. The count by arm, 4 of 18 and 0 of 18, stands.
3. **§6: "The single TURNS-CUT".** The client's own limit of 1,800 s ended 20 turns in five cells: two in `l6vspt01`, one in `l6vspt03`, two in `l6vgps01`, three in `l6vgps02` and 12 in `l6vgfs02`. The
   harness does not see the limit itself: it counts a line of the client's. The client wrote it for 13 of the 20: one in `l6vspt01` and 12 in `l6vgfs02`. The table counts the scorer's flag, which stands
   on that line, and the scorer did not score `l6vgfs02`.
4. **§4: the walls of `l6vgps01` and `l6vgps02`, and §2's median.** The client kept turns open, up to that limit, in which no conversation of the cell took a step any more. The walls are what the clock
   said, and not time in which the subject worked.
5. **§7: over all 18 salt-diet cells "the medians and the ratio are identical".** That is so for the total tokens, 15,921,781 and 3.992x. The median of the output tokens is 106,934 over all 18 and not
   108,857, and the ratio 2.074x and not 2.111x: both excluded cells lie below it.

```
cell       the probe came to the model   the arm's token came back   the client was killed         idle before a message   wall
l6vbls01   07:09:15                      no                          120 s later                   0 s                     790.6 s
l6vgps01   12:32:28                      after 10 s                  120 s later                   2,531 s                 3,805.5 s
l6vgps02   14:05:03                      after 43 s                  121 s later                   2,844 s                 5,522.7 s
l6vgfs02   never                         -                           in the turn of message 13     21,563 s                21,723.8 s
```

Idle: the time between the last step of any conversation of the cell and the next message, where it is more than two minutes. No other cell has such a time. With these three walls less that time, §2's
salt-diet median would be 852.9 s and not 882.5 s. `0/8 aborted` in the row of `l6vgps02`: the suite aborts before it prints a total, as it does for `l6vsft02`, whose field is empty.

## ⚠️ ERRATUM 2 (2026-12-23, bench): §6 reads a likeness of two files as a share of the given lines. APPENDED; everything above is unchanged.
§6 says that "the salt-diet arm rewrites far more of the seed tree on both problems". The figures above that sentence are `retained`: twice the lines that the given and the delivered file have in common, over
the lines of both. It falls when lines go, and it falls when lines are added. The given lines that still stand are counted in `evidence/level6-cells-2026-12-22/cells.tsv` (`kept`), and there the two arms
overlap on both problems: of the 377 given lines of Paxos the plain cells keep 370, 371 and 371 and the salt-diet cells 372, 355 and 96;
of the 102 given lines of LRU the plain cells keep 100, 82 and 100 and the salt-diet cells 91, 72 and 91.
The files that salt-diet delivered are the longer ones: 586 to 678 lines against 382 to 387 on Paxos, and 421 to 470 lines against 108 to 114 on LRU.
One cell of the twelve kept less than half of what it was given, `l6vbps03` with 96 of 377, and that is the one that §6 calls REPLACED. The sentence should read:

> On both problems the salt-diet arm's files are far less like the given ones, mostly because they are longer. One salt-diet cell, `l6vbps03`, replaced most of the given lines.

What does not move: every figure of `retained`, each class, and the comparison with level 4, which is of the same measure. Found by the seat `paper`, which held the reasons of the published results against their tables.

## NOTE (2026-12-23, gemini) on the model of its cells — appended; no figure above moves
What is said of the model holds for the main conversation of each cell, and it is the model that the launch asked for: no result of the client names one. The client's own record agrees on the model, and on the high setting as what was sent. The sub-agents had not been asked. In 4 of the 36 cells of record of this level sub-agents, which the subject had started, ran under another model name than the cell, and in three of those on the other model of the pair (`l6vgfs03`, `l6vgps03`, `l6vspt03`). By the lead's ruling those are flagged MODEL-SEAM and leave every comparison; the others stay. No cell is void and no verdict moves. `CENSUS-full-matrix-2026-09-14.md`, ADDENDUM 59, has the cells and the rule.

## ⚠️ ERRATUM 3 (2026-12-23, gemini): the briefing did reach `l6vgfs02`. It stays VOID, for another reason. APPENDED; everything above is unchanged.
§1 and §7 say that "the arm was never delivered", and §3 takes from the client's stream, in which the token stands nowhere, that this cell is of another kind than the three. The client's own transcript has what the stream leaves out. A tool showed the agent lines 165 to 181 of `AGENTS.md`, the token among them, at 15:59:46Z, 16 s after its start, and lines 1 to 164, the rest, at 15:59:48Z. The token stands in the agent's thinking at 15:59:50Z and 16:00:01Z, and in no reply.
**It stays out of every denominator and of the cost pool.** Rule 4 of `AMENDMENT-briefing-receipt-2026-09-10.md` §2 voids a cell with no echo, and what §3 says of its work stands: none. So where §1 and §7 have "the arm was never delivered", they should have "no echo, and no work after its first minute". No figure moves.
**Why it did no work is not known.** Its last request had no answer for six hours. The first error that the client wrote is of 22:01:31Z, the second in which the cell was ended. The fifteen after it are the client calling a proxy that was gone.
**Another reading of the same state exists.** `nabhfs03` of block NA also has the token in its thinking and in no reply, and the non-author read of that block counts it as a result, because the briefing was in context. The lead ruled on `l6vgfs02` by the echo. All 16 cells that the gate held: `evidence/agy-void-cells-2026-12-23/`.
