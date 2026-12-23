# The models under which the sub-agents of the later Gemini blocks ran (2026-12-23, seat `gemini`)

For ADDENDUM 60 of `harness/systems-v3/CENSUS-full-matrix-2026-09-14.md`, which has the findings and the rule, and for a note in the result of each of eight blocks. It goes on from `../agy-subagent-models-2026-12-23/`, which has the matrix. No model was called, and nothing was written to a cell.

| file | what it is |
|---|---|
| `models.tsv`, `calls.tsv` | as in the folder of the matrix, for the cells of record of the blocks NA, WA, TA, NCA, WCA, TWA, ZF and O109's neon: one row for each conversation with the name of the model beside its requests, and one for each sub-agent that a call of `invoke_subagent` started. Made on the run box by `../agy-subagent-models-2026-12-23/read_models.py` |
| `places.tsv` | each cell with a sub-agent under another name than the cell, by block: the names, the phases, the conversations, the tokens, the word that was asked for; `flag` is `MODEL-SEAM` where the helper was another model |
| `moved.txt` | the lines of each block's own generator that compare the arms and differ without the flagged cells, old line beside new |
| `predictions.txt` | the registered predictions, counted on all cells and without the flagged ones |
| `later.py`, `words.py` | make the three files, the addendum and the notes from the tables; `--check` asks that all of it comes out again and stands in its file word for word; `--selftest` changes a label, a cell, a verdict, a file or a figure, and each has to be red |

**How the lines without the cells are made.** The block's generator of record runs unchanged over a folder of links in which one input says that the cell leaves: TA's list of swarm cells, the census of reads of the control in NCA, WCA and O109, the mark of a truncated turn in TWA, and the row itself in NA. The count of control reads in a line is kept as it is printed, because it is only the lever here. The control is the same run with the input as it is: each line has to stand in the block's result.

**What this does not show.** The names are the client's own word, and no answer of the server was read. Whether a helper on another model changed a result was not measured. A cell of NA or WA that ran on in NCA or WCA stands in both blocks. The runs that a block set aside are not here.
