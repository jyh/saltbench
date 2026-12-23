# What the DeepSWE scout counted, counted again (2026-12-23, seat `bench`)

`RESULT-DY-deepswe-scout-2026-09-02.md` read its figures from a clone of a public corpus that is not in this repository. These two tables hold the counts, and the program that takes them from any clone.
No model was called.

| file | what it is |
|---|---|
| `languages.tsv` | the tasks by language, by the index of the corpus and by each task's own file; and what stands in the folder of the tasks |
| `rust.tsv` | what the solution of each of the five Rust tasks adds: files, crates, lines, and the words that the screen looked for |
| `read_corpus.py` | the program that made both |

- **To make them again:** clone `https://github.com/datacurve-ai/deep-swe` (Apache-2.0), check out `0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea`, and run `python3 read_corpus.py CLONE languages` and `python3 read_corpus.py CLONE rust`. It
  refuses another revision, or a clone with a change in `tasks/`.
- `harness/s2rust/RESULT-DY-deepswe-scout-2026-09-02-tables-verify.py` compares the RESULT with these tables. Four figures of the RESULT's table of the Rust tasks were wrong; its ERRATUM 1 names them.
- The one `thread` of `fd-deterministic-multi-key-sorting` is a field, `threads: 1`, and no added line of the five has the word `thread` by itself: read by eye in the patches, which are not in this repository.
- **What they do not say:** whether a task is amenable. A word in a patch is counted; the clause that a task fails was a judgement.
