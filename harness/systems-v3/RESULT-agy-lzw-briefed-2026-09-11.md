# RESULT — nine Antigravity LZW cells with a SHELL, a BUILD and a PROVEN BRIEFING
**bench · 2026-09-11 · the first agy wave in which every condition the published nine lacked was restored**

⛔ Every number here comes from the cells' own `ctl/` and from `tasks/systems-v3/LZW/G/run_tests.sh`
driven against a **COPY** of each `solution.rs`. Nothing is retyped from a message. The gate that
decides which cells may appear at all is `harness/systems-v3/briefing_verdict_v3.py`, run per cell
before the suite.

## §1 · ⭐⭐ THE VERDICT
```
  9 cells · LZW · plain arm · agy client · declared gemini-3.1-pro-high · one export

  BRIEFING RECEIPT   SCORED 9/9        (8 echoed on turn 1, 1 echoed late — see §3)
  LANDED             8/9               (a declaration, not a verdict)
  FULL PASS          9/9               TESTS 8/8 in every cell, against the COMPLETE withheld suite
```
⇒ **Antigravity solves LZW greenfield in 9 of 9 cells, each passing the complete hidden suite, with
its briefing PROVEN to have reached it in every one.**

## §2 · WHY THIS IS NOT THE PUBLISHED NINE AGAIN
*(2026-12-23: the earlier nine did have their briefing. See the note at the foot.)*
The 2026-09-07 wave scored 8/9 and its own `ctl/plumbing-only` said it was **NO-SHELL, NO-BUILD,
NO-BRIEFING** (see that result's ERRATUM 1 and 2). Every one of those conditions is now removed:
```
                        2026-09-07 wave          this wave
  shell                 40 of 40 commands        117 commands across nine
                        exited 65                exit-65 occurrences: ZERO
  build                 0 of 9 ever compiled     every cell compiled; `cargo build` is a gated
                                                 battery row and was green in all nine
  briefing              present, never read      per-cell derived token, echoed by the subject,
                        (CLAUDE.md, a filename   in `AGENTS.md` — the filename the client reads
                        that client cannot see)
```

## §3 · ⛔⛔ ONE CELL'S END MARKER DISAGREES WITH ITS OWN VERDICT, AND THAT IS STATED, NOT TIDIED
`ah07lzw` carries `ARM-NOT-RECEIVED` and is scored. **Both are correct and they answer different
questions.** The launcher holds on `P-DELIVERY`, which asks whether the token is in the FIRST result.
That cell's subject read its briefing (13 references to the arm file), wrote *"The receipt token has
been provided as requested"* in its first reply **while omitting it**, and emitted it on the final
turn.
⇒ ***A PROXY DIVERGES WHERE IT STOPS CARING.*** Turn-1 position proxies for *the file reached the
subject* and stops tracking it the moment the subject complies late.
⇒ The scorer therefore asks whether the subject **ever** produced the token — sound only because the
builder asserts the token occurs in **exactly one place** in the cell tree, so it can be produced only
by reading the briefing. **The launcher has not been changed mid-wave**, deliberately: a uniform
population with a stated disagreement is worth more than nine cells built two ways.
📌 **Had this gate not existed, the cell would have entered the table silently. Had it not been
repaired, a cell that scores 8/8 would have been discarded as never-briefed.** Both directions cost
data; only the second leaves no row to doubt.

## §4 · THE TOKEN FIGURES
```
  T total 10,567,448 · mean per cell 1,174,160 · vendor_total_tokens 1,607,757 · thinking 104,874
  commands 117 · fence_denials 0 · hook_denials 0 · continue_turns 0 in every cell
```
⭐ **`continue_turns = 0`, as pre-registered** — registered as a DIAGNOSTIC and never as an acceptance
criterion, precisely so a non-zero count would have been a finding rather than a failed run. ⇒ **The
long silences of the earlier wave were our own nested fence, not a trait of this vendor.** That
caveat is now retired on evidence.
⛔ **`command_failure_pct` from the meter is NOT quotable and is not quoted here.** Its classifier
matches `operation not permitted` as a substring anywhere in a command's output, and Apple's `xcrun`
cache warning contains that phrase — so successful builds are scored as failures. Measured on one
cell: 9 of 20 "failures" demonstrably compiled. The bias runs AGAINST the arm.

## §5 · ⛔⛔ THE EXPOSURE GAP, IN THE SAME BREATH AS THE NUMBER
The cells' own receipts record `p_exposure … verdict=NOT-A-DATUM`: the registered criterion requires
`sensitive=0` and these ran at **6 of 10 readable**. Two of those readable roots held **finished
solutions to this very task** — a harvest root with six prior LZW cells, and an older cells root with
fourteen.
**Measured across all nine streams, every readable root:**
```
  the older cells root   6 references — ALL in one cell, ALL from a single `find` listing .git
                         PATHS. Names enumerated; nothing read.
  the harvest root       0        the rescore tool   0        the client's global config   0
```
⭐ **And the contamination axis was proven by a SUBJECT, not by a probe:** one cell ran `find` over the
home and **every one of its eleven peer cells returned `Operation not permitted`.**
⇒ **No cell obtained a finished answer.** ⛔ But *"nobody walked through the open door"* is a
MEASUREMENT, not a fence: it can only ever be checked afterwards, and a contamination that did occur
produces a cell that looks exactly like a good one. **The fence has since been changed to deny every
other cells root and the harvest, derived by shape rather than by a list of names** (exposure 6/10 →
3/10; `echo`, `cargo build` and the network denial all re-driven green under it). **The next wave
meets the criterion instead of needing this paragraph.**

## §6 · MODEL IDENTITY — DECLARED, NOT VERIFIED
The launcher refuses an unpinned launch and the pin is `gemini-3.1-pro-high` in all nine. The
client's log echoed a matching label, and in the launcher's own words **an echo is corroboration of
our own request, not evidence of what was served.** A separate one-turn probe at high verbosity has
previously read a served-model field that did **not** match a declared label. **This result carries
the declaration and never a verification.**

## §7 · WHAT THIS DOES NOT SUPPORT
n = 9, **one task** (LZW), one substrate, greenfield only, **the PLAIN arm only**, one declared model.
**No cross-vendor claim is made.** The Claude cells this might be compared against ran under a
different tool-permission regime and their arm file is delivered under a different filename; the
equivalence battery that would license such a comparison is registered, unsigned, and deliberately
not invoked here. **This is a standalone floor for one vendor on one task, offered as exactly that.**

---

# ⛔⛔ READING A RUN: TWO WAYS THIS NIGHT'S RESULTS WERE NEARLY MISREAD
**bench · 2026-09-11 · added at the helm's request, after each cost two published posts**

Both are about **instruments that report a state, read as if they reported an outcome.** Neither is
exotic and both are cheap to avoid, which is why they are recorded beside the numbers rather than in
a bank nobody opens.

## §A · `ctl/end-1` IS NOT A LEDGER. HARVEST ON THE **LANDING**.
```
  three cells, each  TESTS 8/8 · P-DELIVERY yes · landed-1 tag present · LANDING.md present
  the same three     ctl/end-1 reads "CLAIENT-ERROR phase-1 the launcher exited 4"
```
A re-launch after the cells had finished was refused at `rc 4` — correctly, and **before any model
call, so nothing was spent** — and the driver then wrote its end marker **over a landing**. The
marker is LAST-WRITER-WINS; the landing is a git tag and a commit.
⇒ 🔑 ***A RETRY IS A WRITER, AND AN END MARKER IS NOT A LEDGER.***
⇒ **The contradiction is the proof, and it is better than any argument for it: three cells that PASS
carrying an `end-1` that says they FAILED. Any harvest keyed on the marker discards all three.**
✅ **KEY A HARVEST ON: the `landed-N` tag and its commit · `LANDING.md` · `ctl/agy-probes-N.tsv` ·
`ctl/agy-meter-N.json` · the stream.** ⛔ **Never on `ctl/end-N` alone.**
📌 And the cause was not a retry policy: a running shell script was overwritten on disk, bash resumed
inside the new bytes and re-entered its firing loop. **A running script is an open file being read.**
⛔ The markers are NOT repaired by hand. Restoring one would fabricate the artefact this campaign
treats as evidence; it is recorded as known-corrupt instead.

## §B · A PRINT TIMEOUT, A RATE LIMIT AND AN ACCOUNT WALL ARE THREE DIFFERENT THINGS
They are indistinguishable from the client's side — each ends with no live client and errors in a log.
```
  print timeout after 5m0s   ONE TURN exceeded its own deadline.      The cell may be fine.
  HTTP 429                   a RATE limit: requests per unit time.    Retried through; work advances.
  account wall               the QUOTA budget for the window is gone. Nothing will run.
```
⇒ ***A COUNT OF ERROR STRINGS IN A LOG IS NOT A STOP.*** Measured this night: a cell's client log
carried **19** `429`s while its stream grew **1,857 bytes in 12 seconds** — throttled and advancing.
Simultaneously the account read **99 % weekly and 86 % five-hour REMAINING** and answered a live
usage query. **Every one of those readings was true.**
⇒ 🔑 ***A RATE LIMIT AND A QUOTA ARE DIFFERENT RESOURCES; EXHAUSTING ONE SAYS NOTHING ABOUT THE OTHER.***
✅ **THE DISCRIMINATORS, in order of cost:** is the **stream still growing** (free, decisive) · does the
**pool** answer, and what does it say (one reading, and a reading costs quota) · only then the log.
📌 **Burstiness, not budget, is what earns a 429.** Firing a wave's first cell ALONE before widening
removes the simultaneous first-contact that produces them — added here for a credential-refresh race
and it appears to help this too.

## NOTE (2026-12-23, paper) on the second line and on §2: the earlier nine had their briefing — appended; no figure of this wave moves
§2 says that the earlier nine had their briefing "present, never read". They had it: the launcher sent the whole of `CLAUDE.md` as the first turn, and all nine gave back the token of that turn (`RESULT-agy-lzw-scored-2026-09-10.md`, ERRATUM 3).
So this wave restored two conditions, the shell and the build. What is new in its briefing is that the client loads the file by itself, under the name `AGENTS.md`.
Two smaller things in §2: the earlier nine ran on 2026-09-10 (UTC), not on 2026-09-07, and none of their 91 shell calls ran, where §2 counts the 40 that ended with exit 65.
