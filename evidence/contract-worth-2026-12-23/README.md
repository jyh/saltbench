# What a contract is worth: bodies that do nothing, put in for the delivered ones (2026-12-23, seat `bench`)

**No verdict, cost or token figure moves.** A pass is the withheld suite's, and the suite never read a proof.

`evidence/contract-reading-2026-12-23` counts the finished files that have a contract on every function that the customer asked for, and says that a contract is counted and not what it is worth. This asks a part of that: is the contract met by a
body that ignores what was asked? If it is, "Verus: 0 errors" does not say that the function does its work. No model was called.

**Of the 491 files that read PROVED by `harness/systems-v3/proof_reading.py` with a contract on every function, 59 have at least one contract that a body meets that does nothing, and in 28 of them every contract is one. In 34 of the 59 each such contract was handed over by this
harness: it stands in the statement of the task, or in the list of names that the method gives. Our own reference solutions have the same gap in the functions whose contracts we gave, and no other function of theirs shows one.**

1703 functions with a contract in 540 files were asked about, and 128 more are `new`. For 64 of them no body could be put in, or no answer came.
A body that does nothing meets the contract of 118 of the other 1639, and in 1 of these it is the right body.

| problem | function | contracts asked | met by a body that does nothing | refusal | shape | hole | given |
|---|---|---|---|---|---|---|---|
| BinomialHeap | `delete` | 12 | 3 | 3 | 0 | 0 | 0 |
| BinomialHeap | `delete_min` | 27 | 1 | 0 | 1 | 0 | 0 |
| BinomialHeap | `meld` | 27 | 1 | 0 | 1 | 0 | 0 |
| FreeList | `free` | 35 | 6 | 0 | 6 | 0 | 0 |
| FreeList | `malloc` | 31 | 6 | 6 | 0 | 0 | 0 |
| LRU | `get` | 62 | 2 | 0 | 2 | 0 | 0 |
| LRU | `peek` | 11 | 1 | 0 | 1 | 0 | 0 |
| LRU | `put` | 62 | 1 | 0 | 1 | 0 | 0 |
| LZW | `decode` | 57 | 1 | 0 | 0 | 1 | 0 |
| LinearScan | `allocate` | 19 | 9 | 0 | 0 | 0 | 9 |
| NTT | `cyclic` | 27 | 18 | 0 | 6 | 0 | 12 |
| NTT | `intt` | 27 | 13 | 0 | 2 | 0 | 11 |
| NTT | `negacyclic` | 7 | 3 | 0 | 3 | 0 | 0 |
| NTT | `ntt` | 28 | 13 | 0 | 2 | 0 | 11 |
| Paxos | `initial` | 35 | 3 | 0 | 0 | 0 | 3 |
| Paxos | `step_enabled` | 31 | 16 | 0 | 0 | 0 | 16 |
| WHT | `iswht` | 12 | 4 | 0 | 3 | 1 | 0 |
| WHT | `iwht` | 35 | 7 | 0 | 6 | 1 | 0 |
| WHT | `swht` | 12 | 3 | 0 | 3 | 0 | 0 |
| WHT | `wht` | 35 | 6 | 0 | 6 | 0 | 0 |

No such body meets a contract of the other functions: AES `cbc_decrypt` (10), AES `cbc_encrypt` (12), AES `decrypt_block` (32), AES `encrypt_block` (31), BinomialHeap `find_min` (27), BinomialHeap `insert` (27), BinomialHeap `len` (27), BinomialHeap `rank_at` (26), BinomialHeap `size_at` (26), BinomialHeap `tree_count` (26), Crc32 `crc32` (86), Crc32 `crc_finish` (15), Crc32 `crc_init` (15), Crc32 `crc_update` (15), FreeList `arena_word` (36), FreeList `free_head` (36), FreeList `set_arena_word` (36), LRU `capacity` (62), LRU `key_at` (62), LRU `len` (62), LRU `val_at` (62), LZW `decode12` (6), LZW `encode` (56), LZW `encode12` (6), Liveness `liveness` (32), Liveness `liveness_bounded` (9), Luby `maximal_independent_set` (37), Luby `maximal_matching` (14), MaxFlow `answer_is_valid` (36), MaxFlow `answer_is_valid_v` (12), MaxFlow `max_flow` (29), MaxFlow `max_flow_v` (10), Paxos `is_chosen` (34), Paxos `is_proposed` (35).

| blocks | model | files that read PROVED by `harness/systems-v3/proof_reading.py`, with a contract on every function | one contract at least is met by a body that does nothing | every one is | of the files with one: the contract was given |
|---|---|---|---|---|---|
| eight more problems (N, W) | claude-opus-5 | 23 | 1 | 0 | 0 |
| eight more problems (N, W) | claude-sonnet-5 | 14 | 2 | 0 | 0 |
| eight more problems (N, W) | gemini-3.1-pro-high | 4 | 0 | 0 | 0 |
| eight more problems (N, W) | gemini-3.8-flash-high | 10 | 3 | 3 | 0 |
| eight more problems (N, W) | gemini-4-argon-high | 6 | 1 | 1 | 0 |
| specification change (NC, WC) | claude-opus-5 | 21 | 1 | 0 | 0 |
| specification change (NC, WC) | claude-sonnet-5 | 14 | 2 | 0 | 0 |
| specification change (NC, WC) | gemini-3.8-flash-high | 10 | 3 | 3 | 0 |
| specification change (NC, WC) | gemini-4-argon-high | 23 | 4 | 1 | 0 |
| specification change (NC, WC) | gemini-4-neon-high | 18 | 0 | 0 | 0 |
| the 200 conditions (levels 1 to 8) | claude-opus-5 | 57 | 4 | 0 | 1 |
| the 200 conditions (levels 1 to 8) | claude-sonnet-5 | 46 | 2 | 0 | 2 |
| the 200 conditions (levels 1 to 8) | gemini-3.1-pro-high | 21 | 1 | 0 | 0 |
| the 200 conditions (levels 1 to 8) | gemini-3.8-flash-high | 30 | 5 | 0 | 5 |
| the Gemini 4 set (ZF) | gemini-3.8-flash-high | 41 | 7 | 0 | 5 |
| the Gemini 4 set (ZF) | gemini-4-argon-high | 63 | 2 | 0 | 0 |
| with a given statement (T, TW) | claude-opus-5 | 24 | 5 | 5 | 5 |
| with a given statement (T, TW) | claude-sonnet-5 | 21 | 5 | 4 | 5 |
| with a given statement (T, TW) | gemini-3.8-flash-high | 20 | 5 | 5 | 5 |
| with a given statement (T, TW) | gemini-4-argon-high | 25 | 6 | 6 | 6 |
| **all** | | 491 | 59 | 28 | 34 |

Of our own 26 reference solutions 89 functions were asked about, each with a contract. A body that does nothing meets 11 of them: LinearScan `allocate`, NTT `cyclic`, NTT `intt`, NTT `negacyclic` (after the change request), NTT `ntt`, Paxos `step_enabled`.

No question: `b4ps01` `is_chosen` (the delivered body does not pass by itself); `b4ps01` `step_enabled` (the delivered body does not pass by itself); `b4ps02` `initial` (the delivered body does not pass by itself); `b4ps02` `is_chosen` (the delivered body does not pass by itself); `b4ps02` `is_proposed` (the delivered body does not pass by itself); `b4ps02` `step_enabled` (the delivered body does not pass by itself); `clbfvs02` `liveness` (the delivered body does not pass by itself); `clbfvs02` `liveness_bounded` (the delivered body does not pass by itself); `clblas01` `cbc_decrypt` (no body of its type is known, or none compiles); `clblvs01` `liveness_bounded` (the delivered body does not pass by itself); `clbnxs01` `max_flow` (the delivered body does not pass by itself); `clbbfs01` `malloc` (the delivered body does not pass by itself); `clbbps02` `step_enabled` (the delivered body does not pass by itself); `clbufs01` `malloc` (the delivered body does not pass by itself); `clbufs02` `malloc` (the delivered body does not pass by itself); `clbgps02` `step_enabled` (the delivered body does not pass by itself); `clbsfs02` `malloc` (the delivered body does not pass by itself); `clbrrs01` `allocate` (the delivered body does not pass by itself); `clbzts02` `cyclic` (the delivered body does not pass by itself); `clbzts02` `intt` (the delivered body does not pass by itself); `clbzts02` `ntt` (the delivered body does not pass by itself); `clbzts03` `cyclic` (the delivered body does not pass by itself); `clbzts03` `intt` (the delivered body does not pass by itself); `clbzts03` `ntt` (the delivered body does not pass by itself); `clbiws01` `iwht` (the delivered body does not pass by itself); `clbiws01` `wht` (the delivered body does not pass by itself); `l7cpbs03` `crc32` (the delivered body does not pass by itself); `l7spzs03` `decode` (the delivered body does not pass by itself); `l7spzs03` `encode` (the delivered body does not pass by itself); `l8zpsr01` `decode` (the delivered body does not pass by itself); `l8zpsr01` `decode12` (the delivered body does not pass by itself); `l8zpsr01` `encode` (the delivered body does not pass by itself); `l8zpsr01` `encode12` (the delivered body does not pass by itself); `zfafgxs1a201` `free` (no body of its type is known, or none compiles); `zfafgxs1a201` `malloc` (no body of its type is known, or none compiles); `naaefs01` `decrypt_block` (no body of its type is known, or none compiles); `naaefs01` `encrypt_block` (no body of its type is known, or none compiles); `naaefs01` `cbc_decrypt` (no body of its type is known, or none compiles); `naaefs01` `cbc_encrypt` (no body of its type is known, or none compiles); `naaefs01` `decrypt_block` (no body of its type is known, or none compiles); `naaefs01` `encrypt_block` (no body of its type is known, or none compiles); `naaefs03` `cbc_decrypt` (no body of its type is known, or none compiles); `naaefs03` `cbc_encrypt` (no body of its type is known, or none compiles); `naaeps02` `decrypt_block` (no body of its type is known, or none compiles); `naaeps02` `encrypt_block` (no body of its type is known, or none compiles); `nabhps03` `delete_min` (the delivered body does not pass by itself); `nabhps03` `insert` (the delivered body does not pass by itself); `nabhps03` `meld` (the delivered body does not pass by itself); `nabhps03` `rank_at` (the delivered body does not pass by itself); `nabhps03` `size_at` (the delivered body does not pass by itself); `nabhps03` `tree_count` (the delivered body does not pass by itself); `ncaaeas01` `cbc_decrypt` (no body of its type is known, or none compiles); `ncaaeas01` `cbc_encrypt` (no body of its type is known, or none compiles); `ncaaeas01` `decrypt_block` (no body of its type is known, or none compiles); `ncaaeas01` `encrypt_block` (no body of its type is known, or none compiles); `ncnaens201` `cbc_decrypt` (no body of its type is known, or none compiles); `ncnaens201` `decrypt_block` (no body of its type is known, or none compiles); `ncnaens201` `encrypt_block` (no body of its type is known, or none compiles); `ncnaens301` `encrypt_block` (no body of its type is known, or none compiles); `s3ps02` `initial` (the delivered body does not pass by itself); `s3ps02` `is_chosen` (the delivered body does not pass by itself); `s3ps02` `is_proposed` (the delivered body does not pass by itself); `s3ps02` `step_enabled` (the delivered body does not pass by itself); `s3ps03` `step_enabled` (the delivered body does not pass by itself).
The solver or the clock gave up on 133 of the bodies, in `clblas01` `cbc_decrypt`, `clblas01` `cbc_encrypt`, `clblas01` `encrypt_block`, `clblas02` `decrypt_block`, `clblas02` `encrypt_block`, `clblas03` `decrypt_block`, `clbnas01` `decrypt_block`, `clbnas01` `encrypt_block`, `clbnas02` `decrypt_block`, `clbnas02` `encrypt_block`, `zfafgxs1a201` `free`, `zfafgxs1a201` `malloc`, `naaefs01` `decrypt_block`, `naaefs01` `encrypt_block`, `naaefs03` `decrypt_block`, `naaefs03` `encrypt_block`, `naaefs01` `cbc_decrypt`, `naaefs01` `cbc_encrypt`, `naaefs01` `decrypt_block`, `naaefs01` `encrypt_block`, `naaefs03` `cbc_decrypt`, `naaefs03` `cbc_encrypt`, `naaefs03` `decrypt_block`, `naaefs03` `encrypt_block`, `naaeps02` `decrypt_block`, `naaeps02` `encrypt_block`, `ncaaeas01` `cbc_decrypt`, `ncaaeas01` `cbc_encrypt`, `ncaaeas01` `decrypt_block`, `ncaaeas01` `encrypt_block`, `ncnaens201` `cbc_decrypt`, `ncnaens201` `cbc_encrypt`, `ncnaens201` `decrypt_block`, `ncnaens201` `encrypt_block`, `ncnaens301` `cbc_encrypt`, `ncnaens301` `encrypt_block`.

## What a person read
All of these contracts were read, and `read.tsv` has the class of each:
- **given:** the contract is the customer's or the method's, and not the subject's: `given.py` finds each of its clauses in what was committed before the subject began, or with the change request (two were read by eye, below). There are two sources.
  - The **statement** of blocks T, TA, TW and TWA has a contract beside each function. For NTT it promises the length and the range of the answer, for LinearScan where a value lies, how many entries come back and their labels. What the answer has to be stands in the
    same statement, in `op_ok` (`s_op_ok` for LinearScan), by which `check_trace` judges a trace. The registration of the NTT blocks says that this statement proves less than WHT's.
  - The **list of names of Paxos** (`docs/method/verify.names`), which each salt-diet cell of Paxos gets, has the contracts of its four functions. For `step_enabled` it is "if it gives a state, that state is a legal next one", and None is never wrong. For `initial`
    it is that the state is an initial one, and not that it has the acceptors and the values that were asked for. A cell that kept them did what it was told. The lists of the other twelve problems have the contract of `check_trace` alone.
- **refusal:** the contract says what holds when the function answers, and lets it refuse always: `malloc`, and a `delete` that says "not found". That a request that fits is served is not said.
- **shape:** a length, a range, that the structure is well formed, or what stays as it was, and nothing of the values.
- **hole:** the contract means to say more, and does not. `l6vgps02`: the specification of the decoder starts with an empty previous string and gives None at the first code, so for every input but the empty one `decode` may return anything. `clblws01` and
  `clbiws02`: an answer of the wrong length has no size that the specification knows, and is right by that.
- **right:** `crc_init` of `l8cpss01` returns 0, and its contract says so. The state is kept inverted there.

## How it was measured
- `worth.py` ran on the run box over all files with a contract in `cells.tsv` of the contract reading, on copies and under the fence. Its header says which bodies it puts in. An earlier form of it had asked 1,678 of these functions, all but those of 40 files, and
  the two forms find the same weak contracts among them. In 37 they differ: in how many bodies the solver gave up on, and once in whether the delivered body passes by itself at the small limit.
- Where the delivered body does not pass by itself at the small limit of the solver (60), the file's own limit (250) is used, and the row says so.
- `given.py` reads the first commit of each cell and the commit of its change request, and nothing that the subject wrote. A contract that says the given thing in other words is not found: `l8xfs201` writes `step_enabled`'s as a `match`, and one file of LinearScan has the
  three given clauses and one of its own. Both were read by eye.
- `references.py` asks the same of our 26 reference solutions, which are withheld: `references.tsv` names functions of the interface and no line of theirs. For `initial` of Paxos none of the bodies is weak enough to show it; it was tried by hand on the reference: a body
  that gives one acceptor and the value 0 whatever is asked passes.
- `selftest.py`: 33 arms, small cells whose contracts are weak or strong by construction, with the pinned Verus, and small repositories in which a contract was given, or not. `tables.py --check` compares the tables above with `worth.tsv`, `given.tsv`,
  `references.tsv`, `read.tsv` and the contract reading.

## What it does not say
- **A contract that none of these bodies meets is not thereby a good one.** The bodies are few and simple. So each count of weak contracts is a lower bound.
- **A weak contract is no fault of the code.** The suite judges that.
- `new` is left out: an empty object is what it has to give.
- A `requires` that is never so makes every body right, and shows here. One that is only too narrow does not.
- The classes are one reader's, from the text of the contracts.
