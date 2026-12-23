# The model names under which the sub-agents of the Gemini cells ran (2026-12-23, seat `gemini`)

For ADDENDUM 59 of `harness/systems-v3/CENSUS-full-matrix-2026-09-14.md`, which has the findings and the rule. No model was called, and nothing was written to a cell.

| file | what it is |
|---|---|
| `models.tsv` | one row for each conversation of the 332 phases of record of the matrix, with the name of the model that the client wrote beside its requests, and their tokens |
| `calls.tsv` | one row for each sub-agent that a call of `invoke_subagent` started, with the model that the call asked for |
| `read_models.py` | the program that made both, on the run box; its header says what each column is. `--selftest` reads a made-up cell anywhere |
| `stream-models.tsv`, `read_stream_models.py` | for each phase the model that the launch asked for, by the client's stream, the results in it, how many of them name a model themselves, and how often the client's log has the server's own word for it: none does, and none has. Made on the run box; `--selftest` reads made-up streams anywhere |
| `settings.tsv`, `read_settings.py` | for each conversation of the 332 phases the client's own number of the model, which is another one for each setting, the full id where the client wrote it, and the requests. Made on the run box; `--selftest` reads made-up lines anywhere |
| `later-stream-models.tsv` | the same as `stream-models.tsv`, by the same program, for every other Gemini phase on the run box: the later blocks, copies and runs that were set aside. It is not joined to the cells of record of those blocks |
| `cells.tsv` | the 50 cells with a sub-agent under another name than the cell, each name with its conversations and tokens; `flag` is `MODEL-SEAM` for the eight on the other model of the pair |
| `seam.py` | makes `cells.tsv`, the six lists of moved rows, the addendum and the notes from the tables, by the three instruments of record; `--check` asks that all of it comes out again and stands in its file word for word |
| `*-moved.txt` | the rows of the tables of record that differ without the eight |
| `*-moved-vs-ruled.txt` | the same from the state that ADDENDUM 52 ruled, without the WEB-SERVED and the CONTENT cells |

**What this does not show.** The name, the number and the id are the client's own word: they show what was sent, and no answer of the server. A request that was cut off in flight has no name and no tokens; those stand in rows of their own with the label `-`, and every sub-agent has at least one request with a name. One call in `calls.tsv` has no answer that names a conversation, so it is compared with nothing. For 40 sub-agents the transcript shows more than one
call that can have started them, and for 22 of those the calls ask for different models. Whether a helper on another model or setting changed a result was not measured. Of the later Gemini blocks only the streams were read (`later-stream-models.tsv`), not the sub-agents.
