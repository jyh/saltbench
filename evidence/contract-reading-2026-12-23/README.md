# What the proved files of every finished Verus block claim of the functions that they deliver (2026-12-23, seat `bench`)

**No verdict, cost or token figure moves.** A pass is the withheld suite's, and the suite never read a proof. "Proved" is the word PROVED of `harness/systems-v3/proof_reading.py` here, and nothing more.

`harness/systems-v3/proof_reading.py` says on what a proof stands. It does not say whether the proof reaches the code that the customer gets: "0 errors" is true of a function of which nothing is claimed, and of one that
Verus never reads. `harness/systems-v3/contract_reading.py` asks that, for each function of the customer's interface. Here it is asked of every file whose proof was read on 2026-12-22: the 255 treated cells of record of the 200 conditions, the
339 of the later blocks, and the 98 of the statement blocks. No model was called.

**122 of the 623 files that read PROVED by `harness/systems-v3/proof_reading.py` have no contract on any function that the customer asked for.** The models differ: 26 of 53 for Gemini 3.1 Pro and 86 of 204 for Gemini 3.8 Flash (one of them read by eye, below), 6 of 102 for Claude Sonnet,
3 of 128 for Claude Opus, 1 of 118 for Gemini 4 Argon and none of 18 for Gemini 4 Neon.

692 files, 623 of them PROVED by `harness/systems-v3/proof_reading.py`. Of those:

| model | files that read PROVED | a contract on every function of the interface | on some | on none | for a person | no answer |
|---|---|---|---|---|---|---|
| claude-opus-5 | 128 | 125 | 0 | 3 | 0 | 0 |
| claude-sonnet-5 | 102 | 95 | 1 | 6 | 0 | 0 |
| gemini-3.1-pro-high | 53 | 25 | 2 | 26 | 0 | 0 |
| gemini-3.8-flash-high | 204 | 111 | 7 | 85 | 1 | 0 |
| gemini-4-argon-high | 118 | 117 | 0 | 1 | 0 | 0 |
| gemini-4-neon-high | 18 | 18 | 0 | 0 | 0 | 0 |
| **all** | 623 | 491 | 10 | 121 | 1 | 0 |

| blocks | model | files that read PROVED | a contract on every function of the interface | on some | on none | for a person | no answer |
|---|---|---|---|---|---|---|---|
| eight more problems (N, W) | claude-opus-5 | 24 | 23 | 0 | 1 | 0 | 0 |
| eight more problems (N, W) | claude-sonnet-5 | 17 | 14 | 1 | 2 | 0 | 0 |
| eight more problems (N, W) | gemini-3.1-pro-high | 12 | 4 | 2 | 6 | 0 | 0 |
| eight more problems (N, W) | gemini-3.8-flash-high | 23 | 10 | 2 | 11 | 0 | 0 |
| eight more problems (N, W) | gemini-4-argon-high | 6 | 6 | 0 | 0 | 0 | 0 |
| specification change (NC, WC) | claude-opus-5 | 23 | 21 | 0 | 2 | 0 | 0 |
| specification change (NC, WC) | claude-sonnet-5 | 16 | 14 | 0 | 2 | 0 | 0 |
| specification change (NC, WC) | gemini-3.8-flash-high | 24 | 10 | 2 | 12 | 0 | 0 |
| specification change (NC, WC) | gemini-4-argon-high | 24 | 23 | 0 | 1 | 0 | 0 |
| specification change (NC, WC) | gemini-4-neon-high | 18 | 18 | 0 | 0 | 0 | 0 |
| the 200 conditions (levels 1 to 8) | claude-opus-5 | 57 | 57 | 0 | 0 | 0 | 0 |
| the 200 conditions (levels 1 to 8) | claude-sonnet-5 | 48 | 46 | 0 | 2 | 0 | 0 |
| the 200 conditions (levels 1 to 8) | gemini-3.1-pro-high | 41 | 21 | 0 | 20 | 0 | 0 |
| the 200 conditions (levels 1 to 8) | gemini-3.8-flash-high | 68 | 30 | 2 | 36 | 0 | 0 |
| the Gemini 4 set (ZF) | gemini-3.8-flash-high | 66 | 41 | 1 | 23 | 1 | 0 |
| the Gemini 4 set (ZF) | gemini-4-argon-high | 63 | 63 | 0 | 0 | 0 | 0 |
| with a given statement (T, TW) | claude-opus-5 | 24 | 24 | 0 | 0 | 0 | 0 |
| with a given statement (T, TW) | claude-sonnet-5 | 21 | 21 | 0 | 0 | 0 | 0 |
| with a given statement (T, TW) | gemini-3.8-flash-high | 23 | 20 | 0 | 3 | 0 | 0 |
| with a given statement (T, TW) | gemini-4-argon-high | 25 | 25 | 0 | 0 | 0 | 0 |

Functions of the interface in those files: 1679 have a contract, 421 are silent, 182 stand outside `verus!` and 1 are for a person.

For a person, or without an answer: `zfffbns201` in `cells-zf-freelist-flash-salt-bf-bare-r2` (new:twice malloc:silent free:silent free_head:silent arena_word:silent set_arena_word:silent).

In the 121 files with no contract, `check_trace` has one in 81, is silent in 16, stands outside `verus!` in 17 and is not there in 7.

One interface for each problem, before and after its change request: no: Liveness P1 has 7ff0e302bd and cb6ac8c66f.

## What a person found
- `zfffbns201` is the one cell that the program leaves to a person. Its `new` stands twice: the one that it delivers, `FreeList::new`, claims nothing, and a helper of the program that judges a trace has a contract. The five other
  functions are silent. So it claims nothing of what it delivers, and the count above has it.
- The two texts of the interface of Liveness after its change request differ in a comment, and not in a function: the Neon block ran on the amended card, as its registration says
  (`harness/systems-v3/AMENDMENT-O109-neon-arm-agy-2026-11-30.md`, THE CHANGE FROM NCA).

## How it was measured
- `contract_reading.py` ran on the run box over the three tables, on copies and under the fence, twice, with the same output. One cell, `zffcgss201`, was read once and by itself: Rust's own type check of its file takes minutes.
- `tables.py --check` compares the tables above with `cells.tsv`, and `cells.tsv` with the three tables of proof readings: the same cells, and the same hash of each file.
- **The first reading** (`evidence/verus-contracts-2026-12-23`) had the 255 cells and a list of functions typed by hand. This one takes the functions from the customer's own file, and reads the same words for all 1,042 functions that both
  asked. In 9 of the 255 it has no answer: eight files do not build, and `l6vgfs02` is a void cell whose file has no `verus!` block. None of the 9 reads PROVED.
- `selftest.out`: 84 arms. `mutants.out`: 57 faults in the program, one or more for each of its guards; the self-test is red on each.
- **A hole that the seat `evidence` found in its read:** a checked `f` in a module lent its contract to an unchecked one that a `use`, a macro or the spelling `r#f` delivered. The program now asks where Verus has the function. All 692 files were read
  again with it, and each row of `cells.tsv` came out the same: in every one of them the checked function stands where the delivered one has to.
- **And a second one, in its read of that cure:** a file could ask which build it is in, on a `use` or in another spelling, and hand the checked body something else in the build that is delivered; and a checked method of another type could stand for
  the one of the interface. The program refuses both now. These two questions are asked of the text alone, and they were asked of every word `contract` in `cells.tsv`: all 1,831 stay (909 functions, 922 methods). Five files have the word `cfg`, each on a
  `use` of vstd. The cure and the plants that showed the holes are evidence's.
- **A mistake of the first form, found before anything was published:** it took the interface from the tags `statement-<N>`, which are the subject's own. The customer's are the first commit and `P<N>`. In all 594 cells of the first
  two tables these are the last commit whose author is `customer`. An arm of the self-test holds it now.

## What it does not say
- **A contract is counted, and what it is worth is not.** A clause that speaks of a length alone, or that is always true, counts. `evidence/contract-worth-2026-12-23` asks a part of it: in 60 of the 491 files a body that ignores what was asked meets one of them. So every count of "every function" is an upper bound for what `harness/systems-v3/proof_reading.py` can say of the delivered code.
  Eight of the 491 files claim of each delivered function nothing but the length of what it returns, one of them the labels too: `wawfs101`, `wawfs201` and `wawfs301`, each before and after its change request, `ncalsas01` of
  `cells-nca-linearscan-argon-salt-r1`, and `ncalsasa201`. The seat `evidence` found them in its read; the files are as it says.
- **A file "with no contract" may have a proof of what it delivers.** A function that only hands its arguments to a checked one is silent, and Verus did check that one. In two of the 121 files every delivered function does so: `clbnvs02`
  (`liveness` calls `fixpoint`) and `zffzgns101` (`encode` calls `encode_impl`, `decode` calls `decode_impl`), and in both the called function has the whole statement as its contract. `l8ffsra201` does it in 2 of its 6 functions, and both files of
  `namffs03` in some. `wanfs301`, in both files, hands everything on to contracts of length and range. A body of more than one call was not looked at. So 121 is an upper bound as well. Found by the same read.
- **A `requires` is not counted.** 228 of the 491 files have one on a delivered function, by the same read. The withheld suite is ordinary Rust, and nothing checks a precondition there.
- A file without a contract may be right. The withheld suite judges that, and its verdicts stand.
- Why a subject left the contracts out is not measured. The method's instructions ask for them, and the gate in the cell does not look for them.
- The blocks are not the same mixture of problems for each model, so the rows of the first table are no measure of one model against another. The second table has the blocks apart.

| file | what it is |
|---|---|
| `cells.tsv` | the 692 rows of `contract_reading.py`, with the table that each cell comes from in the column `list`; `model` is the block for the 339 |
| `tables.py` | makes the tables above, and `--check` compares them |
| `selftest.out`, `mutants.out` | the two runs named above |
