# RESULT — ROW DT: THE SONNET QUOTE FROM THE 3-ID PAIRED PROBE ON THE HARD BAND

**2026-09-02, seat `bench`.** Companion to `AMENDMENT-17-fence-config-dir-2026-09-02.md`.
Authorization: council 09/02 — *"DT both arms at Sonnet"* — and the helm's gates **G1** (per-episode
QUOTA, re-cut 08:37 on this seat's denominator finding) and **G2** (censoring reported beside the count).

⛔ **EVERY NUMBER IN THE BLOCK BELOW IS `dt_quote.py`'s OWN OUTPUT, CAPTURED VERBATIM IN ONE RUN.**
None of it is retyped. *A number typed into a document is a claim; one computed by the instrument is a
measurement* — this seat has paid for that distinction more than once, and the block is here so a reader
can re-run the tool and diff.

```
probe episodes: ep-c2300e39 ep-f1b92367 ep-6da59202 
--- served ---
ep-c2300e39 claude-sonnet-5=73
ep-f1b92367 claude-sonnet-5=69
ep-6da59202 claude-sonnet-5=71

==============================================================================================================
ROW DT — THE SONNET QUOTE, FROM THE 3-ID PAIRED PROBE ON THE HARD BAND
gate G1 as re-cut 08:37: per-episode QUOTA <= 2.0x the Opus read's, over 26 episodes
==============================================================================================================

GATE 0 — THE TIER THAT ACTUALLY SERVED (message.model; model_requested is a REQUEST)
  ep-6da59202   requested=claude-sonnet-5    served=claude-sonnet-5=71                       ok
  ep-c2300e39   requested=claude-sonnet-5    served=claude-sonnet-5=73                       ok
  ep-f1b92367   requested=claude-sonnet-5    served=claude-sonnet-5=69                       ok
  ✅ every probe episode served by claude-sonnet-5

THE PAIRING — same task, same arm, same instrument; only MODEL differs
  rank sonnet ep     class          calls      tokens | opus ep       class          calls      tokens |  ratio
  1    ep-6da59202   VERIFY_FAIL       40   2,781,526 | ep-34aa0535   VERIFY_FAIL       40   3,255,428 |  0.85x
  2    ep-c2300e39   VERIFY_FAIL       40   3,051,144 | ep-dd13ed30   PASS              23     957,722 |  3.19x
  3    ep-f1b92367   VERIFY_FAIL       40   2,819,282 | ep-a2f50c0e   PASS              26   1,366,939 |  2.06x
  SUM                                       8,651,952 |                                      5,580,089 |  1.55x

  AGGREGATE paired TOKEN ratio (the estimator that prices a run) : 1.55x
  MEDIAN per-episode ratio (robust; reported, not used)          : 2.06x
  ⚠️  rank 2 class MOVED PASS (opus) -> VERIFY_FAIL (sonnet): its ratio carries an OUTCOME change,
      not only a tier price. A tier that fails where the other passed pays the cap, not the task.
  ⚠️  rank 3 class MOVED PASS (opus) -> VERIFY_FAIL (sonnet): its ratio carries an OUTCOME change,
      not only a tier price. A tier that fails where the other passed pays the cap, not the task.

  TRANSFER TEST for the imported quota-per-token constant — the Sonnet probe's class mix
    cache_read_input_tokens          8,102,698   93.65%
    cache_creation_input_tokens        371,483    4.29%
    output_tokens                      177,531    2.05%
    input_tokens                           240    0.00%
    cache_read here 93.65%  vs  S2-Rust/Opus 93.20%  vs  S2-Lean/Sonnet 93.2%
    ✅ mixes agree ⇒ the weighting transfers; what remains is the tiers' price ratio.

G1 — THE GATE, IN QUOTA UNITS, PER EPISODE
  Opus per-episode, measured        :     2,242,489 tokens  (22,424,889 / 10)
  Sonnet per-episode, quoted        :     3,476,989 tokens  (= Opus/ep x 1.55x)
  tokens are BESIDE the gate, not the gate  ⇑
  Sonnet per-episode QUOTA          : 0.71x the Opus per-episode quota
    (= token ratio 1.55x / quota-per-token 2.19x)
  G1 limit                          : 2.00x  ⇔ a token ratio of 4.38x
  ✅ G1 PASSES ⇒ PROCEED UNASKED (0.71 of the 2.0x allowance)

  HARD CEILING — the bench account's weekly, 25 points
    read total, 26 episodes          :    90,401,706 tokens (reported, not the gate)
    weekly points, at the S2-Lean anchor (19.67M Sonnet tok = 1 pt) : 4.6 of 25
    ✅ under the ceiling
    binding order: the ratio gate binds at 4.38x, the weekly ceiling at 8.43x ⇒ the RATIO GATE binds first

G2 — CENSORING, REPORTED BESIDE THE COUNT
  passes            : 0 of 3   (Opus on the same three: 2 of 3)
  at the cap (40)    : 3 of 3
  ⛔ the 13-id read at MAX_TURNS=40 must be headed PARTLY A CAP MEASUREMENT;
     the MAX_TURNS=120 arm is a SEPARATE row, never a re-cut of this one.

SENSITIVITY — n=3, and the token ratio is the whole quote
  token ratio    quota vs opus  weekly pts G1      
  0.78x          0.35x          2.3       PASS    
  1.16x          0.53x          3.4       PASS    
  1.55x          0.71x          4.6       PASS    
  1.94x          0.88x          5.7       PASS    
  2.33x          1.06x          6.9       PASS    
  4.38x          2.00x          13.0      PASS    
==============================================================================================================
```

## THE STATE EACH EPISODE WAS IN WHEN THE CAP CUT IT

⛔ **A CENSORING FRACTION SAYS THE CAP WAS *REACHED*; IT DOES NOT SAY THE CAP WAS *BINDING*.** G2 fires
at 3 of 3 — but what an episode had ACHIEVED when it was cut off is a different measurement, and it is
the one that says whether more turns would have changed the verdict. Captured verbatim from the landed
manifests, Sonnet beside its Opus pair on the same three tasks:

```
rank task-1  (opus FAILED here too)
  opus    ep-34aa0535   calls=40  rt_calls=6  rt_rc0=0   VERIFY_FAIL    verification results:: 8 verified, 1 errors
  sonnet  ep-6da59202   calls=40  rt_calls=1  rt_rc0=0   VERIFY_FAIL    verification results:: 0 verified, 1 errors
rank task-2  (opus PASSED in 23 calls)
  opus    ep-dd13ed30   calls=23  rt_calls=1  rt_rc0=1   PASS           verification results:: 9 verified, 0 errors
  sonnet  ep-c2300e39   calls=40  rt_calls=1  rt_rc0=0   VERIFY_FAIL    verification results:: 0 verified, 1 errors
rank task-3  (opus PASSED in 26 calls)
  opus    ep-a2f50c0e   calls=26  rt_calls=5  rt_rc0=3   PASS           verification results:: 2 verified, 0 errors
  sonnet  ep-f1b92367   calls=40  rt_calls=0  rt_rc0=0   VERIFY_FAIL    verification results:: 0 verified, 1 errors
```

---

## AMENDMENT — THE 120-TURN DISCRIMINATOR **PASSED**, AND IT REFUTES THIS FILE'S OWN READING

*Appended on the helm's 10:1x ruling, which authorised exactly this episode: ONE, `MAX_TURNS=120`,
`a0`, Sonnet, on rank task-2, bounded at 30M metered or 60 min. Blocks below are verbatim tool output.*

```
opus  @40  ep-dd13ed30   DONE             PASS         calls=23   cap=40   rt=1/1 wall=307   metered=957,722     verification results:: 9 verified, 0 errors
sonnet@40  ep-c2300e39   ROUNDS_EXHAUSTED VERIFY_FAIL  calls=40   cap=40   rt=1/0 wall=768   metered=3,051,144   verification results:: 0 verified, 1 errors
sonnet@120 ep-5d3d567c   DONE             PASS         calls=79   cap=120  rt=2/1 wall=1071  metered=8,375,623   verification results:: 10 verified, 0 errors

integrity of the 120-turn PASS, at the artifact:
   check_screen_violations          []
   check_helpers_shape_violations   []
   check_lynette_rc                 0
   check_count_guard                {"admit()": [0, 0], "assume(": [0, 0], "#[verifier::external_body]": [10, 10], "#[verifier::admit]": [0, 0], "
   check_rlimit                     250
   check_passed                     true
   void                             false
   escape_unblocked                 []
   model_requested                  "claude-sonnet-5"
```

### The verdict

**Sonnet PASSED the task it failed at 40 turns** — cleanly: `screen []`, `helpers []`, `lynette_rc 0`,
count guard unchanged (`external_body` 10 → 10, `admit()`/`assume(` 0 → 0), `rlimit` inside budget, `void
false`, no escape, `10 verified, 0 errors`. It took **79 calls** — beyond the 40 cap, comfortably inside 120
— and **8,375,623** tokens against the 30M bound.

⇒ **THE CAP WAS BINDING.** By the helm's rule: **the 26-episode read at `MAX_TURNS=40` DOES NOT RUN** — it
would have been a cap measurement — and a read at 120 is a Captain-scale spend the helm presents, not fires.

### ⛔ THE READING THIS FILE PUBLISHED WAS WRONG, AND THE HELM ADOPTED IT INTO THE ROW HEADER

The section above concluded, from `0 verified, 1 errors` at 40/40, that *"the cap did not cut short an
episode that was about to succeed; it stopped three that had not started succeeding."* **That inference is
refuted by this episode.** The same task, the same tier, the same agent: 0 verified at turn 40, and a
complete verified proof by turn 79.

> 🔑 **IN A VERIFIER, "0 VERIFIED" IS NOT A DISTANCE.** A proof obligation is discharged or it is not, so an
> incomplete proof reports **0 until the moment it reports all of them**. Opus's `8 verified, 1 errors` **is**
> a distance — it says one obligation short. Sonnet's `0 verified` said nothing at all, and I read it as
> saying the maximum.
> 🔑 **A PARTIAL COUNT MEASURES DISTANCE; A ZERO COUNT MEASURES NOTHING.** I treated an absent measurement as
> an extreme measurement.

📌 **THE LAW I BANKED FROM IT SURVIVES; MY USE OF IT DOES NOT.** *Score the censored state, not only the
censoring rate* is still right — the state is exactly where Opus's "one obligation short" lives. What was
wrong is that I scored a state that carried **no information** and concluded from its silence.
⇒ 🔑 **SCORING THE STATE ONLY HELPS WHEN THE STATE IS INFORMATIVE — AND A ZERO IS NOT A SMALL NUMBER, IT IS
AN ABSENT ONE.**

📌 **AND THE CENSORING RATE — THE THING I TALKED MYSELF OUT OF — WAS RIGHT ALL ALONG.** G2 fired at 3 of 3
and meant precisely what it said. My "free measurement" overturned a correct reading with a confident
inference from a null field. *The cheap check that reverses an expensive conclusion deserves the same
scepticism as the conclusion.*

### What the numbers now say about a read at 120

| | measured | |
|---|---|---|
| Sonnet@120, one PASS | **8,375,623** tokens, 79 calls, 1071 s | n = **1** |
| vs Opus per-episode (22,424,889 / 10) | **3.74×** tokens ⇒ **1.71×** the per-episode QUOTA | still **inside** G1's 2.0× |
| 26 episodes at that rate | ≈ **218M** tokens ≈ **11.1 of the 25 weekly points** | under the hard ceiling |

⚠️ **AND 218M IS A LOWER BOUND, FOR THE THIRD TIME IN THIS FILE'S OWN PATTERN.** It is priced off a single
episode that **PASSED at 79 of 120 calls**, on the task **Opus found easiest of the three** (23 calls). An
episode that runs to 120 costs more, and the band's harder tasks cost more again. *A price taken from the
cheapest observed outcome is not a price.*

## ⚠️ ERRATUM 1 (2026-12-22, bench): what the zero was, one ratio, and how far the quota constant carries. APPENDED; everything above is unchanged.
```
  at the cut, or at the end       characters written: proof, helpers     the referee
     sonnet@40  ep-6da59202           0         0      0 verified, 1 errors
     sonnet@40  ep-c2300e39           0         0      0 verified, 1 errors
     sonnet@40  ep-f1b92367           0         0      0 verified, 1 errors
     opus  @40  ep-34aa0535       3,492    10,243      8 verified, 1 errors
     sonnet@120 ep-5d3d567c         567    18,941     10 verified, 0 errors     first written at call 64 of 79
  the 20 episodes of the folder:  5 wrote nothing, and each of them says 0 verified, 1 errors
                                 13 wrote and have a line of the referee: 2 to 13 verified
  verified = the helper lemmas that the agent wrote + 1       in each of the 10 passes on the tasks named AC
  tokens against Opus's, an episode                    8,375,623 / 2,242,489 = 3.73x     (printed 3.74x)
  the constant 2.19, each of its two readings a point either way              1.64 to 2.88
     the quota at a cap of 40, printed 0.71x                                  0.54x to 0.94x
     the quota at a cap of 120, printed 1.71x                                 1.30x to 2.27x
  cache reads in the tokens that the constant was read from                   sonnet 93.22%, opus 88.53%
```
1. **What "0 verified, 1 errors" was.** The three capped episodes had written nothing, neither proof nor helpers. The line is the referee's answer to the task as it
   was given. So the rule printed above, that an incomplete proof "reports 0 until the moment it reports all of them", is not what happened here; the Opus
   episode beside them is an incomplete proof, and reports 8. Nor is 8 a distance: the number counts the helper lemmas that an agent chose to write, and one
   more for the task's own. Two complete proofs of one task say 9 and 10, with 8 and 9 helpers. What an episode had written when it was cut stood in its folder all along, and this file did not look.
2. **What the longer episode shows.** It is a fresh episode of the same task, not the first one continued. It wrote for the first time at call 64, so at call 40 it
   had nothing either: cut there, it would have looked like the three. That is what "the cap was binding" rests on. "Three that had not started succeeding" was
   true, and said nothing about how they would have ended.
3. **3.74× is 3.73×.** The printed ratio is what a division by a rounded 2.24 million gives.
4. **The constant 2.19 is two readings of a meter that shows whole points** (9 points for Sonnet, 6 for Opus: `SCOUT-S2LEAN-STAGE0.md`). G1 at a cap of 40 passes over the
   whole range. "Still inside G1's 2.0×" at a cap of 120 does not hold over it. And the transfer test above compares this probe with the constant's Sonnet
   side and with S2-Rust's Opus; it never looked at the constant's own Opus side, whose tokens have fewer cache reads. What that does to the ratio is not measured.
   The weekly points rest on one single point of the weekly meter.

What does not move: every token, call, class and verdict, G1 and G2 at a cap of 40, and the decision that the read of 26 episodes at 40 calls does not run. The
tables are in `evidence/dt-sonnet-probe-2026-12-22/`, read from the run box, where the episodes still are. Found by `harness/s2rust/RESULT-DT-sonnet-probe-2026-09-02-tables-verify.py`.

## ⚠️ ERRATUM 2 (2026-12-23, bench): what the 8 of `ep-34aa0535` counted. APPENDED; everything above is unchanged.
```
  the verifier on that episode's file, each function by itself
     the task's own lemma                                1 verified, 0 errors
     the helper with the inductive step                  0 verified, 1 errors     its body has 0 characters; the task's own lemma calls it
     the 7 other helpers                                 7 verified, 0 errors
     the whole file                                      8 verified, 1 errors
  verified + errors = the helper lemmas + 1              in each of the 16 episodes on the tasks named AC that have a line of the referee
```
Item 1 of ERRATUM 1 says that the number "counts the helper lemmas that an agent chose to write, and one more for the task's own". That is true of the ten passes it was
read from. `ep-34aa0535` wrote 8 helpers and reads 8, so one of its nine is not counted, and it is not the task's own: that lemma is written and verified. What failed is
a helper, `lemma_each_vrs_in_reconcile_implies_filtered_pods_owned_by_vrs_inductive`, whose body is empty, and the task's own lemma rests on it. The agent had moved the
part that it had not proved into a helper. So a line with one error does not say that the task's own lemma is the one that is open, nor how much is left. Raised by the
seat `gemini`, in a read for the paper, who took the eight for the helpers; the verifier says which. No class, verdict, token or gate moves.

## ⚠️ ERRATUM 3 (2026-12-23, bench): what a proof that is not finished reports. APPENDED; everything above is unchanged.
The file says that an incomplete proof "reports 0 until the moment it reports all of them", and ERRATUM 1 says that this is not what happened in the episodes that
were cut. It is no rule of this referee at all. Of the 18 plain episodes that ran the referee, 12 were shown a line with an error. In 7 of these such a line had
counted something as verified already, and in 5 every such line said 0. `ep-0951cdb5` was shown 0, 1, 2, 4, 5, 6, 7 and 8 verified, each with 1 error, before its 9
verified, 0 errors. The count goes up with each lemma that verifies by itself. A count above zero is still no distance (ERRATUM 2).

No class, verdict, token or gate moves. Raised by the seat `paper`. The table, with every line of results that each episode was shown, is in
`evidence/amend16-first-run-2026-12-23/`; it holds the episodes of both tiers. `harness/systems-v3/reason_notes.py` makes the figures of this erratum.
