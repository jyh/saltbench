# The DT probe's episodes, read again on 2026-12-22 (seat `bench`)

`RESULT-DT-sonnet-probe-2026-09-02.md` printed its figures as the output of `dt_quote.py`, and what that program had read was in no tracked file. The episodes still stand on
the run box; these tables are what it needs. No model was called.

| file | what it is |
|---|---|
| `episodes.tsv` | the 20 landed episodes of the run's folder: tokens by class, the model that served, the referee's last line, the gates of the check, and how much each episode had written |
| `quota-constant-episodes.tsv` | the 45 S2-Lean episodes behind the constant 2.19, with their tokens by class |
| `read_run_box.py` | the program that made both |
| `functions-ep-34aa0535.tsv` | added 2026-12-23: the verifier's answer for each function of the one unfinished proof that reads above zero |
| `by_function.py` | the program that made it |

`harness/s2rust/RESULT-DT-sonnet-probe-2026-09-02-tables-verify.py` runs `dt_quote.py` on these tables and compares its output with the RESULT, line for line.
