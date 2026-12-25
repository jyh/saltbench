# The receipts of the pair p2b001 / p2b002 (Crc32, Opus, 2026-09-13)
For `harness/systems-v3/RESULT-p2-specchange-pair-2026-09-13.md` and its checker.

| file | what it is |
|---|---|
| `cells.tsv` | what the receipts of the two cells say, one field on a line, printed by `read_pair.py` on the run box on 2026-12-23. The receipts name accounts, so they are not copied; whether the builder's and the run's are the same is a field |
| `scores/` | the scorer's own output of 2026-09-13: `ROWS.tsv` and one log for each cell. One change: the names of the four clause tests are withheld, and stand here as `clause-1` to `clause-4`, in the order in which they ran |
| `controls.out` | five inputs through the same suite on 2026-12-23, printed by `drive_controls.sh`: the stub, the interface before the change, the reference and the suite's two planted defects of the stream. Its first line names the blobs of the suite, which are those of the scorer's export `ecd3924`. The four names are left out here too, and so is what a FAIL line says of its input |

Both readings were made twice on 2026-12-23, by the seat `paper` and again by the seat `bench`, with the suite taken from the commit `ecd3924` itself: the same bytes and the same lines. The control rows of the RESULT's §3 had no receipt; `controls.out` gives the same figures. Not kept anywhere: the transcripts of the two cells, so the sentence of §6 on the folder in which they were found has no source but the RESULT.
