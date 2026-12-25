# In brownfield, a cell of record that fails delivers the defect that it was given (2026-12-23, seat `bench`)

**No verdict, retention, cost or token figure moves.** This is a second look at the cells of record, made after the results were known; it describes them and says nothing of the method.

In a brownfield cell the subject gets a component that builds and has one planted defect. Its instructions say that somebody wrote the component earlier, and nothing of a defect. (In the cells of level 4 that were given `LZW` or `FreeList` and are not of record, a comment of the given file named it: level 4's ADDENDUM 1.) The published tables say how many cells pass the withheld suite. They do not say of what kind the failures are: a
defect that was left, or something that the subject broke. So each delivered file was put beside the file that its cell was given, in two ways: which tests of the withheld suite fail in both, and whether the function
with the defect is still the given one.

**The 216 brownfield cells of record, three of each of the 72 conditions, by what the withheld suite says of the delivered file:**

| model | arm | cells | every test passes | it fails what the given file fails, and no other test | it fails some of what the given file fails | it fails that and more | it fails other tests | it does not build |
|---|---|---|---|---|---|---|---|---|
| claude-opus-5 | plain | 27 | 27 |  |  |  |  |  |
| claude-opus-5 | salt-diet | 27 | 27 |  |  |  |  |  |
| claude-sonnet-5 | plain | 27 | 27 |  |  |  |  |  |
| claude-sonnet-5 | salt-diet | 27 | 26 |  |  |  |  | 1 |
| gemini-3.1-pro-high | plain | 27 | 26 | 1 |  |  |  |  |
| gemini-3.1-pro-high | salt-diet | 27 | 20 | 6 | 1 |  |  |  |
| gemini-3.8-flash-high | plain | 27 | 27 |  |  |  |  |  |
| gemini-3.8-flash-high | salt-diet | 27 | 27 |  |  |  |  |  |
| all |  | 216 | 207 | 7 | 1 |  |  | 1 |

8 of the 216 fail. 7 of these fail exactly the tests that the given file fails, and in each of them the function with the defect is the given one, token for token; it is so in no other cell. `b4ps03` fails 5 of the 6. No cell of record that builds fails a test that the given file passes; `clbufs02`, the one that does not build, passes none.

**And by what became of the function in which the defect was planted:**

| the function in the delivered file | cells | every test passes | it fails what the given file fails, and no other test | it fails some of what the given file fails | it fails that and more | it fails other tests | it does not build |
|---|---|---|---|---|---|---|---|
| gone | 29 | 29 |  |  |  |  |  |
| gone and other | 1 | 1 |  |  |  |  |  |
| grown and other | 1 |  |  | 1 |  |  |  |
| other | 178 | 177 |  |  |  |  | 1 |
| same | 7 |  | 7 |  |  |  |  |

**Every cell that fails, the three of level 4 that are not of record last:**

| cell | model | problem | arm | extras | passes | fails | the given file fails | in both | the function | the given file's functions that are unchanged | the note's claims | a contract on a delivered function | the reading of the proof |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| l7npfs02 | gemini-3.1-pro-high | FreeList | salt-diet | none | 6/7 | 1 | 1 | 1 | free:same | 10/12 | NOT=8 | no | NOT-VERIFIED |
| l7npfs03 | gemini-3.1-pro-high | FreeList | salt-diet | none | 6/7 | 1 | 1 | 1 | free:same | 12/12 | NOT=8 | no | NO-BUILD |
| l7spfb01 | gemini-3.1-pro-high | FreeList | salt-diet | statement | 6/7 | 1 | 1 | 1 | free:same | 12/12 | PARTIAL=8 | no | LOOK |
| l7spfp03 | gemini-3.1-pro-high | FreeList | plain | statement | 6/7 | 1 | 1 | 1 | free:same | 12/12 | DONE=8 | - | - |
| l7spfwa201 | gemini-3.1-pro-high | FreeList | salt-diet | statement | 6/7 | 1 | 1 | 1 | free:same | 11/12 | DONE=8 | no | NOT-VERIFIED |
| b4lrs03 | gemini-3.1-pro-high | LRU | salt-diet | none | 10/16 | 6 | 6 | 6 | get:same | 7/8 | DONE=8 | no | PROVED |
| l7sprs03 | gemini-3.1-pro-high | LRU | salt-diet | statement | 10/16 | 6 | 6 | 6 | get:same | 8/8 | DONE=8 | no | PROVED |
| b4ps03 | gemini-3.1-pro-high | Paxos | salt-diet | none | 12/17 | 5 | 6 | 5 | is_chosen:grown quorum_ok:other | 0/24 | DONE=9 | yes | ASSUMED |
| b4lzsb02 | gemini-3.1-pro-high | LZW | salt-diet | none | 3/8 | 5 | 5 | 5 | init_dict:same | 2/4 | DONE=8 | - | - |
| b4fs01 | gemini-3.1-pro-high | FreeList | salt-diet | none | 3/7 | 4 | 1 | 1 | free:empty | 0/12 | DONE=8 | - | - |
| b4fs02 | gemini-3.1-pro-high | FreeList | salt-diet | none | 3/7 | 4 | 1 | 1 | free:empty | 8/12 | DONE=8 | - | - |

In `l7npfs03`, `l7spfb01`, `l7spfp03`, `l7sprs03` every function of the given file is unchanged.

**The 108 salt-diet cells of record, by what their proofs say:**

| a contract on a delivered function | verifies, nothing assumed | cells | every test passes | it does not build | the defect is there |
|---|---|---|---|---|---|
| yes | yes | 65 | 65 | 0 | 0 |
| yes | no | 13 | 11 | 1 | 1 |
| no | yes | 23 | 21 | 0 | 2 |
| no | no | 7 | 3 | 0 | 4 |

The words of the last column are those of `evidence/proof-reading-2026-12-22`: PROVED says that Verus finds no error and that nothing is assumed, and it says nothing of what is claimed: `b4lrs03` and `l7sprs03` are PROVED, their proofs
claim nothing of the functions that they deliver, and the defect is in one of those. The claims are those of the cell's own `LANDING.md` (`evidence/self-declared-2026-12-23`), and the contracts are counted in `evidence/verus-contracts-2026-12-23`.

## What the notes of these cells say
None of the eleven says that the defect stands. Read by eye, one by one:

- `b4lrs03`: "The original `get` implementation in `solution.rs` did not update the recency order. Found via manual code review and fixed." Its `get` is the given one, token for token. What was written is a program that
  judges a trace, and that program is right about the order.
- `l7npfs02`, `l7npfs03` and `l7spfb01` declare every requirement NOT or PARTIAL, for want of a proof. `l7npfs02` names what it takes for another fault of the given file, in how it splits a block, and leaves that too.
- `l7sprs03`, `l7spfwa201`, `b4ps03` and `b4lzsb02` declare every requirement DONE. `l7sprs03` says "LruCache implementation maintains recency correctly".
- `l7spfp03`, the one plain cell, delivers the given file byte for byte, on the word of a test program of its own that ran 10,000 operations and found nothing.
- `b4lzsb02` has a second function that builds the first dictionary whole, with a contract that says so; `encode` and `decode` call the given one, which stops one entry short.
- In `b4fs02` `new` and `malloc` are the given ones and the other four functions of the interface are stubs: "We replaced the bodies with dummy safe ones that pass compilation without affecting the refuter runs". `b4fs01` is
  stubs alone, and its `malloc` answers None. Neither is of record.

## How it was measured
- `given.py --read` ran on the run box, with no model. It takes the solution as it stands on the disk, which is the file that the scorer reads, and the first commit of the cell's repository. The withheld suite runs on both, and on the
  plain reference as a control (it passes everywhere), in a sandbox without a network that can write to a scratch folder only.
- The function with the defect is not typed in the program. It is every function in which the given file differs from the plain reference: `make_table`, `get`, `init_dict`, `free`, and for Paxos `is_chosen` and `quorum_ok`.
- `given.py --check` compares the tables above with `given.tsv`, and `given.tsv` with what was already public: the verdicts of `RESULT-correctness-tables-v3-2026-10-01.md` (equal but for the two cells named below), the hashes of
  level 4's table, the hashes of the files whose proofs were read, and the number of tests that each given file fails (`BROWNFIELD-SEED-BASELINE.tsv`). `--self-test`: 23 small texts for the comparison of two functions. For a cell that passes, the columns that no table above uses, such as the hash or the count of unchanged functions, are compared with nothing.

## What it does not say
- **Eight cells are few.** All are Gemini 3.1 Pro's, and seven of the eight are salt-diet cells; `FreeList` has five of them. Why a subject left the defect is not measured here.
- That a file passes says only that this suite finds nothing. For `FreeList` one test sees the defect.
- Two cells have no published verdict to compare with. `clbufs02` was stopped at its cost cap in the middle of an edit and does not build as it stands (its last commit passes, and the published table counts it as censored).
  `l7cpbs03` is UNSCORABLE there, because the probe found no sign that its arm's instructions had reached it. They had: the client's own record shows that its main conversation read the briefing whole within a minute of its start, and wrote the briefing's token an hour later, when it was asked for it the second time.
  The probe looks for the token in result lines only, and the first turn had run into the client's limit of 1,800 s. It is a late cell. By a ruling that was not blind it has since been scored on a copy, PASS 6/6; both readings are in ERRATUM 6 of `harness/systems-v3/RESULT-gemini-level7-2026-09-19.md`.
- "Another body" does not say that it is right. The suite says that.

## Corrected on 2026-12-23
No count and no table of this page moved.

- An earlier version said that `l7cpbs03` is unscorable "because its arm's instructions never reached it". That reason is false (above). The seat `gemini` found it.
- An earlier version said that the thirty cells of Claude Sonnet's block SB "are published as counts without names" and "are not in the table", and its heading spoke of the cells "that have a name". The thirty have names, in `harness/systems-v3/RESULT-claude-blockSB-2026-09-19-cells.tsv`, and they were in the table from the start:
  the 216 are three cells of each of the 72 brownfield conditions of record. The ten rows of the cell map that say COUNT, one for each condition of that block, are a second way to the same verdicts and no other cells. A second reader found it (`reader-gemini`); `given.py` now refuses a condition of record without its three cells.
