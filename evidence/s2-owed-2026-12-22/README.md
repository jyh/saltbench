# What an S2 run owes before its first episode, asked by one script (2026-12-22)

`harness/s2_owed.py REGIME PLACE` asks, in order, for everything that the four amendments of this day name for "before the next run", and stops at the first step that is not green.
No model, no credential, no episode. **It authorises no run and changes no measurement.** The launchers keep their own refusals. `hashes.sh` names it when a table is made.

| file | what it is |
|---|---|
| `selftest.out` | `harness/selftest_s2_owed.py`: 65 arms on a stand-in harness whose steps are asked of the script's own `--plan` |
| `mutants.py`, `mutants.out` | 24 planted defects, each caught at the arm it is aimed at |
| `today-seat.out` | the script on this tree: it stops at step 1, because `HASHES.txt` is the table of the last run. That is as the amendments say |
| `s2lean-box.out` | S2-Lean's steps on the run box, on a copy whose table names the files as they stand: green to step 7, then no record of the controls for this checker |
| `s2rust-box-as-pinned.out` | S2-Rust's: it stops at the toolchain. **The run box's `rustup` is no longer the pinned one** (1.29.4 of 2026-12-15; it replaced itself on 2026-12-21) |
| `s2rust-box-rustup-repinned.out` | the same with that one row naming the `rustup` that is there: all twelve steps green, the run-shaped dry among them |

The copies are for this test. No table for a run is made here.

## What it found
1. **The pinned `rustup` is gone from the run box.** An S2-Rust run needs that row decided first: the old one put back, or a dated new pin. `rust-channel`, Verus, z3 and lynette are the pinned ones.
2. **An arm of `s2rust/selftest_fence_verus.py` (A15a) had been red since the fence took `*`.** It looked for a rule that ends in `/**`; a name that ends in `*` has none and needs none, as the client itself showed
   (`evidence/agent-fence-2026-12-22/`). The fence was right and the arm was old. Mended here. The change that made it red had not run this kit.
3. **S2-Rust has no record of its controls.** `s2rust/controls_gate_verus.py` reads one; nothing in this harness writes it, and no launcher asks. The kit of finished bodies, at the seat, stands for it. The script says so each time.

## Limits
- It asks what the amendments and the launchers name. A duty that nobody wrote down is not in it.
- Step 1 compares files with their rows and wants a row for every file of the harness. It does not make the renderings of the arms again; the launchers and the dry do.
- The smoke (five episodes with a model) and the making of the controls are not in it, and it says so.
