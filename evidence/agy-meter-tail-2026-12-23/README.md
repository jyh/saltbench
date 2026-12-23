# What the Gemini meter missed, request by request, and the first phases of level 8 (2026-12-23, seat `gemini`)

The cells of the Gemini lane were read again on the run box, for the ADDENDUM of 2026-12-23 in `harness/systems-v3/RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md`, which has the findings. No model was
called, and nothing was written to a cell.

| file | what it is |
|---|---|
| `requests.tsv` | one row for each of the 332 phases of record (272 cells): the meter, the requests in the main conversation's own record, how many of the first ones make the meter's sum to the token, what is left, and the sub-agents with their tokens |
| `read_requests.py` | the program that made it, on the run box; its header says what each column is. `--selftest` reads three made-up phases anywhere, and shows that O57's way of looking finds none of their records |
| `second_reading.py`, `second.tsv` | the same phases read by another seat (`evidence`) with its own program, from the table `steps` and not from `gen_metadata`; the table is a summary of that program's two, one row for each phase |
| `addT.tsv` | the list for `tables_v2.py --add-T`, made from `requests.tsv`: each cell's sub-agent tokens over all its phases, and 10 floors (`METER-MISSED-TAIL`). **Use this one, and not the list of the same name in `evidence/o57-agy-subagent-unmetered-2026-10-13/`,** which stays because the printed tables were made with it |
| `recut.py` | the instrument of record, `tables_v2.py`, run with both lists; `--check` asks that the files here and every figure of the ADDENDUM come out again |
| `descriptive-v2-O57-tail-moved.txt`, `descriptive-v2-O57-tail-moved-ruled.txt` | the rows of the tables that differ, over all cells of record, and without the WEB-SERVED and the CONTENT cells |
| `cells-moved.tsv` | the 64 rows that differ in the section with one row for each cell: the figure and its mark, before and now |

**Which program did not see the records.** `unmetered2.py` of O57, in the line that looks into a phase that had been set aside: `glob(aside + '/**/conversations/*.db', recursive=True)`. In Python `**` does not enter a
folder whose name begins with a dot, and the client keeps its records in `.agyhome`. The program found nothing and we wrote that the phases had left nothing.

**How it was found.** By accident. A question about ten other phases needed every request of every phase, and the new program asked by the whole path. It returned records for phases that O57's list calls lost.

**What can be asked without the run box.** Four things, and `recut.py --check` asks them. The second reading has the same tokens in every phase. O57's own output has the sub-agents of each phase that it did see, and the same tokens. Its two sums for the main
conversations, which were lower than the meter's, are the meter less these first phases and with the ten tails, to the token. The list of steps in the client's stream, `evidence/v3-cost-tables-2026-09-28/agy-steps-raw.tsv`,
agrees in 329 of the 332 phases with the record of the main conversation, and marks the others as short itself.

**What this does not show.** The client is the only source of the sub-agents' tokens. It writes them twice, which is a second place and not a second witness. A request that was cut off in flight leaves no entry there that we know of. The dollars were not priced again. The later Gemini blocks
are not in this table.
