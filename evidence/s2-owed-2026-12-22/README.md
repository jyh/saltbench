# What an S2 run owes before its first episode, asked by one script (2026-12-22)

`harness/s2_owed.py REGIME PLACE` asks, in order, for everything that the four amendments of this day name for "before the next run", and stops at the first step that is not green.
No model, no credential, no episode. **It authorises no run and changes no measurement.** The launchers keep their own refusals. `hashes.sh` names it when a table is made.

| file | what it is |
|---|---|
| `selftest.out` | `harness/selftest_s2_owed.py`: 88 arms on a stand-in harness. The names of the steps are written in it by hand, so a step that is lost is seen |
| `mutants.py`, `mutants.out` | 59 planted defects, each caught at the arm it is aimed at; 22 of them take one step out |
| `today-seat.out` | the script on this tree: it stops at step 1, because `HASHES.txt` is the table of the last run. That is as the amendments say |
| `s2lean-box-config-as-it-is.out` | S2-Lean's steps on the run box, on a copy whose table names the files as they stand: **the box has no settings in the config folder that the launchers take by default** |
| `s2lean-box.out` | the same with a config folder made for the test: green to step 9, then no record of the controls for this checker |
| `s2rust-box-as-pinned.out` | S2-Rust's: it stops at the toolchain. **The run box's `rustup` is no longer the pinned one** (1.29.4 of 2026-12-15; it replaced itself on 2026-12-21) |
| `s2rust-box-rustup-repinned.out` | the same with that one row naming the `rustup` that is there: all fourteen steps green, the run-shaped dry among them |

The copies are for this test. No table for a run is made here.

## What it found
1. **The pinned `rustup` is gone from the run box.** An S2-Rust run needs that row decided first: the old one put back, or a dated new pin. `rust-channel`, Verus, z3 and lynette are the pinned ones.
2. **An arm of `s2rust/selftest_fence_verus.py` (A15a) had been red since the fence took `*`.** It looked for a rule that ends in `/**`; a name that ends in `*` has none and needs none, as the client itself showed
   (`evidence/agent-fence-2026-12-22/`). The fence was right and the arm was old. Mended here. The change that made it red had not run this kit.
3. **S2-Rust has no record of its controls.** `s2rust/controls_gate_verus.py` reads one; nothing in this harness writes it, and no launcher asks. The kit of finished bodies, at the seat, stands for it. The script says so each time.
4. **The agent's settings are put into its config folder by hand.** Both launchers refuse other settings than the pinned ones, both files changed on this day, and no sync script puts them there. On the run box the folder has none.

## What its first read found (by a reader that did not write it: 3 MEDIUM, 3 LOW, 3 NOTE; none could make a result wrong)
All taken, red first: 22 of the 87 arms of the new self-test failed on the script as it was read.
- It did not ask for the agent's settings (finding 4 came from that), nor say that S2-Lean's plan has no run-shaped dry.
- Its self-test took its steps from the script's own plan, so 12 of 15 steps could be taken out and it stayed green.
- `--bench` left out meant `~/bench`, also for a harness that stands in another folder, and the receipt of that other run was written over. The default is the folder that holds the harness now, and the first line names it.
- A stray file of any kind beside a launcher is refused by the launcher and was green here. A stopped script left its step running. A leak check of a folder that is not there says clean, so the folders are asked for first.

## Limits
- It asks what the amendments and the launchers name. A duty that nobody wrote down is not in it.
- Step 1 compares files with their rows and wants a row for every file in the harness's own folder, `arms/`, `s2lean/` and `s2rust/`. Files in the folders below them, and the rows of three fields (the views of S2-Lean), are not looked at; the launcher asks for the views itself. It does not make the renderings of the arms again; the launchers and the dry do.
- The smoke (five episodes with a model) and the making of the controls are not in it, and it says so.
