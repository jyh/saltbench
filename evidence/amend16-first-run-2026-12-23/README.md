# When the plain S2-Rust episodes first ran the referee, and what it told them (2026-12-23, bench)

`episodes.tsv`: the 18 plain episodes on the run box that ran the referee, of both tiers, one row each. `first_run.py` made it there from each episode's own files (its manifest, its transcript, the log of
the referee's wrapper, the checker's verdict). It reads only; no model was called and no proof was checked again.

| column | what it is |
|---|---|
| `metered_sum`, `model_calls` | the tokens and the calls of the episode; the program stops if the transcript does not add up to the manifest's sum |
| `runs`, `first_run_rc`, `clean_run` | the runs in the wrapper's log, the exit code of the first one, and which one was the first with exit code 0 |
| `first_run_tokens`, `clean_run_tokens` | what the episode had spent when that run started, by the clock of the log against the clock of the transcript |
| `first_line_tokens`, `clean_line_tokens` | what it had spent when the first line of results came back, and the first one with 0 errors, by the text of the transcript |
| `trust_inputs_before_clean`, `trust_inputs`, `trust_text` | how many of its commands wrote `assume(` or `admit(` before that clean run, how many in all, and a piece of the last one before it |
| `delivered_bytes`, `assumes_at_the_end` | the size of the file that it left, and how many `assume(` the checker found in it |
| `lines` | every line of results that it was shown, in order: `3/1` stands for `3 verified, 1 errors` |

The two ways of finding the first clean run, the clock and the text, agree in each episode that had one. They do not agree on the first run: a run that stops at a compile error prints no line of results.
What it does not say: whether the tokens before a run went into searching, reading or repair.

Used by ERRATUM 3 of `RESULT-amend16-driver-2026-09-02.md` and ERRATUM 3 of `RESULT-DT-sonnet-probe-2026-09-02.md`, through `harness/systems-v3/reason_notes.py`.
