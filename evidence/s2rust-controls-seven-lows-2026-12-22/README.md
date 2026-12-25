# S2-Rust's controls record: the seven LOWs of its reader, and their cure (2026-12-22)

What changes for a run: the second note at the end of `AMENDMENT-S2RUST-assumed-facts-2026-12-22.md`. The change that was read: pull request 583 and
`evidence/s2rust-controls-record-2026-12-22/`. No model, no credential, no episode.

| | what the reader found | what is there now |
|---|---|---|
| 1 | a stub run takes any `CLAUDE_BIN`, the real client's name too, and skips the checks | the file has to say `CLAUDE_BIN_STUB` in its first 4,000 bytes; all three launchers ask |
| 2 | for 14 of the 49 arms the gate takes the record's `ok` alone | the kit's table holds what each of them has to give; kit and gate compare it |
| 3 | a record of any age passes | the record names its `HASHES.txt` by digest, and one that ran with another table is refused; its date is shown, and has to be there |
| 4 | the half of the kit that writes the record has no arm | the gate's self-test runs the kit whole with a stand-in toolchain, and asks the record what each arm gave; the last act is a function with arms of its own |
| 5 | no arm for a last word that is not `--dry`, and none for an empty `CLAUDE_BIN_STUB` | another word is refused at all three launchers (it used to start the episode); arms for both |
| 6 | `retable.py` and the script of `two-faults.out` were not filed | both are here |
| 7 | a sentence said too much about what a stub run had skipped | corrected in that folder's README, with the date |

| file | what it is |
|---|---|
| `kit.out` | the kit on the pinned toolchain, 49 arms, none fails, and the gate on its record: PASS. On a test copy whose `HASHES.txt` names the files as they stand |
| `gate-selftest.out` | `s2rust/controls_gate_verus.py --selftest`: 63 arms (55 before), after the second reader |
| `launch-fence.out` | `selftest_launch_fence.py`: 83 arms (51 before, 70 at the first form of this change) |
| `two-faults.sh`, `two-faults.out` | with the real Verus: a checker's file changes while the kit runs, and no record is left; a checker whose layer 4b counts nothing, and its record is refused |
| `mutants.py`, `retable.py`, `mutants.out` | 113 planted defects, each caught by the suite that answers for its file: the 66 of before, 35 of the first form of this change (five of the reader's six among them), and 12 of the second reader's findings |
| `dry.out` | the run-shaped dry on the run box with the harness's own stub, 7 arms, on a test copy whose table names the `rustup` that the box has now |

Also run, not filed: `selftest_s2_owed.py`, 102 arms, and `s2lean/selftest_gt_refusal.sh`, 62 arms; none fails.

## A second reader (the same day): two gaps in rows 1 and 5, and four small ones
| | what was found | what is there now |
|---|---|---|
| MED 1 | an empty last word passed for none, and the episode started | no further word, or `--dry`; two arms at each launcher |
| MED 2 | a bare `CLAUDE_BIN` was read in the current folder and run from the `PATH`: a file `claude` there that says it is a stub let the real client through | the stub's absolute path, and a file that can be run; arms for the bare word, a relative path, and a file that nobody can run |
| LOW 1 | the gate took a date in the future when no limit in hours was set | refused with or without one |
| LOW 2 | the stand-in kit broke in a folder with an apostrophe in its name | quoted, and the self-test runs in such a folder |
| LOW 3 | the five stand-in binaries were the same bytes, so a digest under a wrong name could not be seen | each has bytes of its own, and the self-test compares the five digests |
| LOW 4 | the comment on a stub in `s2lean/episode_s2.sh` left out the fence's receipt | it names it |

The twelve new arms were red on the launchers as they were, and the other 71 green. `kit.out`, `two-faults.out` and `dry.out` are from before this second change: the real Verus and the run box were not asked again.

## What it found
- **The reader's sixth mutant cannot be told from the launcher any more.** It asked for the record unless there was any last word at all. There is `--dry` now or there is none, so both forms
  say the same.
- **The stand-in run needed `rustup` at first.** It passed on the box where it was written and failed on the run box, whose bare login has none on its PATH. It brings its own now, and takes
  nothing of the caller's environment.

## Limits
- A record can be written by hand, and a file that starts the real client can say that it is a stub. Both are guards against forgetting, not against intent.
- The digest of the table says that nothing changed which the table names. It does not say that the kit asks enough.
- The five binaries are digested once, after the last arm, as before.
- The run box was asked with a stand-in for the client alone. No episode has run under this change.
