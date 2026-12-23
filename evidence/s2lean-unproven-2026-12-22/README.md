# What the unproven S2-Lean episodes had written (read on 2026-12-22, seat `bench`)

The referee reads the task's file. An episode that is cut at its cap can have more in another file, and nobody had looked. No model was called.

| file | what it is |
|---|---|
| `unproven.tsv` | the 49 landed episodes of stage B that did not pass, and which of them left a file that states the theorem |
| `referee.tsv` | the referee of record on the two files without a hole that claim the theorem, and two controls |
| `both-names.tsv` | every file beside a task that holds the names of both specifications anywhere, in a comment too |
| `read_run_box.py` | the program that made the three |

The program reads the text of a file and does not know every form of Lean. It can have missed no file here: the 49 episodes left 20 files beside their tasks, six of them hold both names, five of the six state the theorem, and
the sixth, `scratch3.lean`, defines the two, prints them and holds no theorem (read by eye).

One of the two is a whole proof: `ep-f0b0b555` (Sonnet, treatment, problem 73). `SCOUT-S2LEAN-STAGE0.md`, the addendum of 2026-12-22, says what that changes.
