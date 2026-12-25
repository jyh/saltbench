# What the proofs of the finished treated cells stand on, asked of Verus's own log (2026-12-22)

The evidence for `harness/systems-v3/AMENDMENT-verus-proof-reading-2026-12-22.md`. No model call; copies only.

| file | what it is |
|---|---|
| `cells-of-record.tsv` | the 255 salt-diet cells of record: `proof_reading.py` over `evidence/midcell-gap-2026-10-17/record-cells-windows.tsv`, with the cells' own guard |
| `cells-statement-blocks.tsv` | the 98 cells of blocks TS, TO, TA, TW and TWA whose category speaks of a proof; the column `extras` holds the block and the category. Two of them, `talap201` and `twawap101`, are of the plain arm |
| `selftest.out` | `selftest_proof_reading.py` on the pinned Verus, with the guard: 69 arms. 11 of the first 53 failed on the first form of the tool (`selftest-RED.out`), and 14 of 67 on the second (`selftest-RED2.out`) |
| `facts.py`, `.out` | what the repositories of the 353 cells hold: links, files with a second name, files read in, names for the crate. Read only |
| `mutants.py`, `.out` | defects planted in `proof_reading.py`, each run through the self-test |

`evidence/verus-hidden-assumes-2026-12-22/measure.py` reads the text for calls of the library's `assume`, and its stripping of comments knows nothing of strings (a reader's finding). No answer of
that table depends on it: the raw text of one file alone, `l7npfs01`, holds both words, and this second method, which reads no text, finds the same 214 cells.
