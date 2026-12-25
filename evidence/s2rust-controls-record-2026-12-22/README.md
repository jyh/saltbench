# S2-Rust: the checker's controls leave a record, and the launcher asks for it (2026-12-22)

Why, and what it changes: the note at the end of `AMENDMENT-S2RUST-assumed-facts-2026-12-22.md`. No model, no credential, no episode.

| file | what it is |
|---|---|
| `kit.out` | the fixture kit on the pinned toolchain, 49 arms, none fails, and the gate on the record that it wrote: PASS. Made on a test copy of the harness whose `HASHES.txt` names the files as they stand |
| `record-of-the-test.json` | that record: names, classes, digests. **It is of the test. A run wants one made with its own table** |
| `gate-selftest.out` | `s2rust/controls_gate_verus.py --selftest`: 55 arms. Each refused record has one defect and is refused in the words of that defect; the last arms ask the real harness |
| `launch-fence.out` | `selftest_launch_fence.py`: 51 arms. New: no record, a record of another checker, a dry run and a stub, which need none; and, for each of the three launchers, a stub that is named and two calls that only look like a stub |
| `owed.out` | `selftest_s2_owed.py`: 102 arms |
| `two-faults.out` | with the real Verus: a file of the checker changes while the kit runs, and no record is left; a checker whose count of assumptions is always zero, and its record is refused |
| `mutants.py`, `mutants.out` | 66 planted defects in the gate, the kit, the three launchers and `s2_owed.py`, each caught by the suite that answers for its file. No Verus runs there |
| `dry.out` | the run-shaped dry on the run box, on `main` and on this change side by side. Both ran on test copies whose table names the files as they stand and the `rustup` that the box has now |

## What it found
- The gate had never met a real record. It looked for `HASHES.txt` in `s2rust/`; its own self-test had made the table there.
- Three arms of the kit expect "any class but SCREEN". A checker that gives no answer passed them. The gate and the kit ask the same function now. It names the three classes in which Verus
  judged the body, `PASS`, `VERIFY_FAIL` and `COMPILE`; its first form named two that it did not want, and `HARNESS`, no result line, passed (found by a reader).
- `CLAUDE_BIN_STUB=0`, or a stub run without `CLAUDE_BIN`, started the real client past the checks that a stub skips: the fence's receipt and the pinned version in the two S2 launchers,
  the version alone in `episode.sh`. (Corrected on 2026-12-22: this line named the controls too, and no launcher had asked for those before this change.) `episode_s2rust.sh`,
  `s2lean/episode_s2.sh` and `episode.sh` refuse both now. No filed run is touched: the drivers unset both variables.
- The rule that a kit which is not whole writes no record stood in the kit alone, where no suite without Verus reaches it (found by a reader). `make_record` holds it now, and the gate's
  self-test asks for it.
- The launchers' own suite took any later refusal for the one that it had planted: a launcher that only printed the words and went on passed, for the fence's
  receipt and for a blind agent too. It asks now that the later refusal was not reached. Both launchers did refuse; no arm changed its colour.

## Limits
- The gate proves that the kit ran green with these files and these binaries. It does not prove that the kit asks enough.
- The digests are taken when the kit ends, and the kit writes no record when a file of the checker changed while it ran. The five binaries are
  digested once, after the last arm: a binary that was another one while the arms ran is not seen.
- A record can be written by hand, and `CLAUDE_BIN` can name the real client in a stub run. Both are guards against forgetting, not against intent.
- `smoke_toolchain_verus.sh` checks `rustup` on the run box; the record holds no pin of it.
- Added on 2026-12-22: `mutants.py` wants a `retable.py`, and `two-faults.out` came from a script; neither was filed here. Both are in `evidence/s2rust-controls-seven-lows-2026-12-22/`, with what a
  reader found in this change and its cure. The pull request also spoke of a first set of 43 faults that left four alive; no record of that set is filed.
