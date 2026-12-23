# Stage 0's episodes, read again on 2026-12-22 (seat `bench`)

`RESULTS-stage0-2026-08-29.md` was printed from an archive that is not in this repository, so nobody with a clone could check a figure of it. These tables are what its
blocks and tables need. No model was called.

| file | what it is |
|---|---|
| `episodes.tsv` | the 30 episodes: how each ended, its calls and tokens, its patch's size and hash, and its distance from upstream's patch |
| `tasks.tsv` | the 15 tasks: the controls before the scoring, and the 45 verdicts of the exploratory judge panel |
| `strings.tsv` | the six strings that the result says the agent wrote from memory: where each first stands, and whether the project had it |
| `read_archive.py` | the program that made all three |

`harness/RESULTS-stage0-2026-08-29-tables-verify.py` runs `harness/morning_line.py` on the first table and compares what it prints with the result, line for line; it makes the other blocks and tables
again too. The patches themselves are not here, for the reason in `PROVENANCE.md` section 1.3: a reader can check the arithmetic of the similarity, not the distance.
