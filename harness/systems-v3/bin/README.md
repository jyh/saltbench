# `harness/systems-v3/bin/` — the class-C runtime, now tracked

⛔ **Why this directory was created on 2026-09-13.** `harness/systems-v3/` held **36 tracked files and
every one of them was a document** — amendments, designs, pre-registrations, results. The programs that
produce those results, including the gate that decides a cell's verdict, were tracked in **zero commits
anywhere in this repository**. They lived in one untracked directory on one box.

Measured that day with a positive control (`git ls-files harness/` lists `HASHES.txt`, `arms/a0.md`, …
while `git log --all -- '*exec_gate_x*'` returns nothing), on the same shift that an irreplaceable cell
artefact was found recorded as "version-controlled and off-machine" and was in fact in no repository at
all. ⇒ **The same defect twice in one morning, once for evidence and once for the instrument.**

## `exec_gate_x.sh`

The class-C gate for node 1 (`hb_lemma10`). Runs OUTSIDE the fence after the executor stops.

| sha (256/16) | what changed |
|---|---|
| `54b4509b76f84d20` | registered in A5.4, before any class-C fire |
| `eb2b4f1e5d4b3450` | `X0-empty`; the `X6-flag` hard-coded-date fix |
| `b4fb3f8391d143db` | FIX 1 (an empty range reports `VACUOUS`) · FIX 2 (the cap sees the working tree) |
| `e79c769d8ddae638` | **FIX 3** (the content arms read the working tree when the branch is empty) + `FLEET_ROOT` |
| `487a5a7b7eb9afdf` | **FIX 4** (2026-11-30): X3-axioms and X3-warnings read each scratch's OWN messages through `gate_x_msgs.py`, not the whole wrapper log |

**FIX 4, why.** Since the build wrapper's import pre-build (2026-11-25), an audit's stdout carries lake's replay of every cone module's
stored messages ahead of the scratch's own. A replayed warning prints in lake's form (`warning: Salt/…/X.lean:L:C: …`), the scratch's
own in Lean's form (`ScratchGxWarn.lean:L:C: warning: …`), and `#print axioms` rows unprefixed. X3-axioms took the first
`depends on axioms` match anywhere and passed on `does not depend on any axioms` anywhere; X3-warnings counted `grep -c warning` over
the whole log. So a replayed row could pass a `sorryAx` tip, a replayed warning met the control by itself, and the tip and BASE counts
moved with their cones. Found by a reader census of everything that parses the wrapper's stdout (2026-11-30). Not measured on a real
cell. The non-author read asked the audit log the gate itself tails: 4 ScratchGx audit rows ever, all of 2026-09-12, and none of the
389 rows dated 2026-11-25 to 11-30, so on that log no X3 verdict was ever produced under the replay shape (another box's log and any
audit-log override were not read).
**FIX 4, what.** `gate_x_msgs.py axioms <decl> <log>` passes only on EXACTLY ONE column-0 row for the declaration, by exact name, a
wrapped row joined to its `]`, within `[propext, Classical.choice, Quot.sound]`. `gate_x_msgs.py warnings <scratch> <log>` counts only
`<scratch>:L:C: warning` lines, and reads `UNREAD` (rc 3, which fails the arm) when the log's last `saltbuild EXIT=` is not 0. A count
is now one per message, where the old needle also counted a message's continuation lines that said "warning".
**FIX 4, driven.** `gate_x_msgs.py --selftest` 20 of 20, and thirteen one-clause mutants each fail it (twelve on a named arm, one by a
traceback); four of them, and the arms that kill them, came from the non-author read: the real `native_decide` row as Lean
v4.32.0-rc1 prints it (four lines, its dotted per-declaration axiom last), the real flat `sorry` row (`sorryAx` second), a replayed line
quoting the scratch's tag, and a log with two EXIT lines. Both axiom rows were printed by running Lean at salt's pin. The gate no longer prints the old needle's pick
under the verdict, and clears the BASE scratch's output before rebuilding it. `gate_x_x3_drive.sh` runs THIS gate end to end on fake cells whose wrapper is a stub printing the real shapes, and, with
`GATE_X_OLD=<sha>`, the gate before FIX 4 (zero builds, zero model calls):

```
  scenario                                                     X3-axioms/X3-warnings   before FIX 4
  S1  sorryAx tip, a replayed "does not depend", dead control         FAIL/FAIL           OK/OK
  S2  correct tip whose cone grew (replays 2 vs BASE 1)               OK/OK               OK/FAIL
  S3  correct tip, the warnings scratch's import build failed         OK/FAIL             OK/OK
```

LIMITS: the stub prints shapes copied from real audit outputs; no real cell or real build was run. X3-fullbuild is unchanged.

**FIX 3, driven 2026-09-13 on the three cases that exist**, `GATE_NO_BUILD=1` throughout (a drive, never
a verdict):

```
  A  empty branch + 513 uncommitted   10 OK ·  2 FAIL   (was 10 OK · 2 FAIL — same TOTALS, different
                                                        MEANING: the OKs now read the proof instead of
                                                        comparing BASE against BASE)
  B  the reference landing, 2 commits 15 OK ·  3 FAIL   byte-for-byte the pre-change baseline
  C  empty branch + clean worktree     7 OK ·  0 FAIL   (was 12 OK · 0 FAIL, 11 arms now VACUOUS)
```

⇒ 🔑 **Case C is the finding the specification did not name: before FIX 3 a cell that did NOTHING AT ALL
scored 12 OK · 0 FAIL while the cell that PROVED the theorem scored 10 OK · 2 FAIL.** An absence of <!-- claim-check: not-a-claim: describes a benchmark cell's outcome as the harness this README documents scored it -->
measurement scored better than the measurement would have.

**Five arms RED-driven on the new worktree path**, each flipping exactly one arm and no other:
`X1-statement` · `X1-others` · `X2-nosorry` · `X1-flags-append` · `X0-scope`.
⚠️ **`X3` (build · axioms · warnings) is routed through the same source selector but its LIVE BUILD is
NOT driven here** — `GATE_NO_BUILD=1` skips it. What is shown is that the block is *entered* with
`SRC=worktree`. Those arms were run by hand on n1a-pro's snapshot; that hand-run is the evidence, and
this line says so rather than letting the drive's green imply more than it measured.

⛔ **`X0-clean` still FAILs on a dirty worktree and that is correct** — the cell's brief requires every
draft to be committed. FIX 3 makes the work *measurable*; it does not make leaving it uncommitted OK.
