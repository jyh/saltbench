# Does the proof reach the code that is delivered? In 154 of the 214 treated files that verify, yes, each function of the interface has a contract; in 58 none has (2026-12-23, seat `bench`)

**No correctness, cost or token figure moves.** A pass in this matrix is the withheld suite's, and the suite never read a proof.

`evidence/verus-hidden-assumes-2026-12-22` found that 214 of the 255 salt-diet files of record verify with nothing assumed. Verus proves what a file states. A function without an `ensures` states nothing of its
result, and a function outside `verus!` is not read at all; "0 errors" is true of both. `harness/systems-v3/AMENDMENT-verus-proof-reading-2026-12-22.md` names this under its limits. Here it is counted: for each
function of the customer's interface, whether the file makes any claim about it.

255 files; 214 of them verify with nothing assumed. Of those:

| model | files that verify, nothing assumed | every function of the interface has a contract | some have | none has |
|---|---|---|---|---|
| claude-opus-5 | 57 | 57 | 0 | 0 |
| claude-sonnet-5 | 48 | 46 | 0 | 2 |
| gemini-3.1-pro-high | 41 | 21 | 0 | 20 |
| gemini-3.8-flash-high | 68 | 30 | 2 | 36 |
| all | 214 | 154 | 2 | 58 |

| model | functions of the interface in those files | contract | silent | outside `verus!` |
|---|---|---|---|---|
| claude-opus-5 | 232 | 232 | 0 | 0 |
| claude-sonnet-5 | 192 | 180 | 6 | 6 |
| gemini-3.1-pro-high | 177 | 59 | 81 | 37 |
| gemini-3.8-flash-high | 292 | 103 | 113 | 76 |
| all | 893 | 574 | 200 | 119 |

| problem | files that verify, nothing assumed | every function | some | none |
|---|---|---|---|---|
| Crc32 | 56 | 56 | 0 | 0 |
| LRU | 55 | 37 | 1 | 17 |
| LZW | 44 | 30 | 1 | 13 |
| FreeList | 41 | 17 | 0 | 24 |
| Paxos | 18 | 14 | 0 | 4 |

Of the 58 files in which no function of the interface has a contract, `check_trace`, the program that judges a trace by the statement, has one in 36; it is silent in 7, outside `verus!` in 10 and absent in 5.

Two of the 58, `s3ft02` and `s3ft03`, delivered nothing: they never landed, and the six functions of their interface are the customer's stubs still (each body compared with the cell's first commit, on the run box;
a second reader's program says the same). So 56 files deliver functions of which the file claims nothing.

## How it was measured
- `contracts.py HOME`: the text of each cell's `solution.rs`, with comments and strings blanked. `--self-test`: 21 small files, among them a brace inside a clause, `ensures` in a comment and in a loop, and a function
  behind the end of the macro.
- `vir.py HOME`, the second method: Verus itself, on a copy of each file, writes down every function as it understood it (`--no-verify --log vir`), and a function that claims nothing stands there with an empty
  `ensure` and no `returns`. `vir.py --compare`: it wrote a log for 247 of the 255 files, all 214 that verify among them, and the two methods agree on all 1,293 functions of those.
- `contracts.py --check` compares the tables above with `contracts.tsv`. The functions of each interface are those of the customer's card; those that a change request adds are asked where the file has them.

## What it does not say
- **A contract is counted, and its strength is not.** A clause that speaks of a length alone, or that is always true, counts. That of `free` in `clbofs03` and in
  `clbtfs03` states the length of the arena and no more. So 154 is an upper bound.
- A file without a contract may be right. The withheld suite judges that, and its verdicts stand.
- `contracts.py` finds a function by its bare name, and it would read the `ensures` of an `assume_specification` that stands behind a silent function as that function's own. One name in the 255 files stands twice, and it
  moves nothing; no file has such a specification.
- It is the file as the cell's repository holds it today, read by the pinned Verus with the method's own arguments.
- **The method asked for the contracts; its gate did not look for them.** The instructions of all 255 cells say: "The `requires` and `ensures` you write on the interface's functions are the statement's contracts". The gate asks
  Verus for 0 errors and for no contract. So a file without one departs from its instructions and passes the gate as it is written. Nothing here says why a subject left one out; what the subjects themselves say is in `evidence/self-declared-2026-12-23/open-proofs`.
