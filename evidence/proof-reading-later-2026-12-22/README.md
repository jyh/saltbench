# What the proofs of the later blocks' treated cells stand on (2026-12-22)

`harness/systems-v3/proof_reading.py` over the treated cells that the reading of the same day (`evidence/proof-reading-2026-12-22/`) left out: the blocks of six problems, NTT and WHT, the
specification-change blocks, the Neon block and the Gemini 4 set. No model call; copies only. It is a reading and not a score: nothing in a finished result moves.

| block | what it is | cells | PROVED | ASSUMED | LOOK | NOT-VERIFIED | NO-BUILD | NO-ANSWER |
|---|---|---|---|---|---|---|---|---|
| NO | six problems, Opus 5 | 18 | 18 |  |  |  |  |  |
| NS | six problems, Sonnet 5 | 18 | 12 | 1 | 1 | 2 | 1 | 1 |
| NA gemini-3.1-pro-high | NA, six problems, Gemini 3.1 Pro | 18 | 12 | 2 |  | 3 | 1 |  |
| NA gemini-3.8-flash-high | NA, six problems, Gemini 3.8 Flash | 18 | 17 |  |  |  |  | 1 |
| WO | NTT and WHT, Opus 5 | 6 | 6 |  |  |  |  |  |
| WS | NTT and WHT, Sonnet 5 | 6 | 5 |  |  | 1 |  |  |
| WA gemini-3.8-flash-high | WA, NTT and WHT, Gemini 3.8 Flash | 6 | 6 |  |  |  |  |  |
| WA gemini-4-argon-high | WA, NTT and WHT, Gemini 4 Argon | 6 | 6 |  |  |  |  |  |
| NCO | specification change on NO | 18 | 17 |  |  |  | 1 |  |
| NCS | specification change on NS | 18 | 12 |  | 1 | 4 | 1 |  |
| WCO | specification change on WO | 6 | 6 |  |  |  |  |  |
| WCS | specification change on WS | 6 | 4 |  |  | 2 |  |  |
| NCA-flash | specification change on NA, Gemini 3.8 Flash | 18 | 18 |  |  |  |  |  |
| NCA-argon | the same, Gemini 4 Argon | 18 | 18 |  |  |  |  |  |
| WCA-flash | specification change on WA, Gemini 3.8 Flash | 6 | 6 |  |  |  |  |  |
| WCA-argon | the same, Gemini 4 Argon | 6 | 6 |  |  |  |  |  |
| NCN | specification change, Gemini 4 Neon | 18 | 18 |  |  |  |  |  |
| ZF argon gf | Gemini 4 set, Argon, greenfield | 36 | 36 |  |  |  |  |  |
| ZF flash gf | the same set, Gemini 3.8 Flash, greenfield | 39 | 39 |  |  |  |  |  |
| ZF argon bf | Argon, brownfield | 27 | 27 |  |  |  |  |  |
| ZF flash bf | Gemini 3.8 Flash, brownfield | 27 | 27 |  |  |  |  |  |
| **all** | | **339** | **316** | **3** | **2** | **12** | **4** | **2** |

- **No later block has a Verus cell whose guard passed an assumption that `evidence/verus-hidden-assumes-2026-12-22/` had not named.** That page found fourteen files, by Verus's own flag `--no-cheating` and, for
  the library's `assume`, by its name in the text. Verus's log is another way to ask. It was asked here of the 913 treated cells on the run box, 351 there and 562 here (48 of them are x86 cells, whose proof is in Lean, and say nothing here), and the files that hold an assumption, pass Verus with 0 errors and pass the guard are the same 14: 8 there and 6 here. (The first reading has two rows more, `talap201` and `twawap101`: cells of the plain arm that
  wrote a proof of their own, which a merged category names.)
- **ASSUMED:** `nalvps02` and `namfps01` are two of the fourteen. `clbnrs01` holds a plain `assume(false)`, and its own guard refuses the file.
- **LOOK:** `clblhs02` and `clbnhs02` hold one line `global layout usize is size == 8;` each, which the compiler checks, and nothing else.
- **NO-ANSWER:** `clbnas03` and `nabhfs03` hold the interface as it was given, with nothing written.
- The Neon block NCN, beside which the last block of that lane (WCN) will be read, is 18 of 18 PROVED by `harness/systems-v3/proof_reading.py`: the 17 cells that it counts, and `ncnlvns301`, whose file is the first phase's.
- **Twelve cells of the specification-change blocks never had a second phase, so their file was written for the task before the change** (column `phase` of `cells.tsv`, 1). They say nothing about the change. The words
  are `harness/systems-v3/proof_reading.py`'s, of the file as it stands:
  NCO `clbyrs01`, `clbyrs02`, `clbyrs03` (PROVED); NCS `clbzrs01`, `clbzrs03`, `clbzxs03` (PROVED), `clbzrs02` (NO-BUILD), `clbzxs02` (NOT-VERIFIED); WCS `clbzts02`, `clbzts03` (NOT-VERIFIED, both of the block's);
  NCA-argon `ncalvas01` and NCN `ncnlvns301` (PROVED). In the other 102 cells of these blocks the file is the one after the second phase. Where a table keeps the hash of the file that was scored, it is the hash of the file read: 38 of 38.

| file | what it is |
|---|---|
| `cells.tsv` | the 339 treated cells of record of these blocks, by each block's own table |
| `other-cells.tsv` | the rows of all 562 treated cells read here: cells of record, and also probes, void and discarded cells, and the x86 cells, whose proof is in Lean and which read NO-ANSWER |
| `join.py` | makes `cells.tsv` from `other-cells.tsv`, the two tables of the first reading, and the blocks' own tables, and prints the counts |
| `late.py` | the cells whose proof run was stopped at 170 seconds, read again with `LIMIT=1500`, and one of them, `zffcgss201`, with `LIMIT=5400`: it expands a macro 256 times, and Rust's own type check is slow on that |

PROVED is the word of
`harness/systems-v3/proof_reading.py`: the file proves what it states. It does not say that what it states is the task's contract.

The first form of this page said 338 cells and 315: `join.py` took a column that counts the attempts thrown away before a cell for a mark that the cell was, and left out `ncalsasa201`. It also said that every file of the
specification-change blocks was the second phase's. The first reader found both.
