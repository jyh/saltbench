# What a contract is worth: other bodies, put in for the delivered ones (2026-12-23, seat `bench`)

**No verdict, cost or token figure moves.** A pass is the withheld suite's, and the suite never read a proof.

`evidence/contract-reading-2026-12-23` counts the finished files that have a contract on every function that the customer asked for, and says that a contract is counted and not what it is worth. This asks a part of that: is the contract met by a
body that ignores what was asked? If it is, "Verus: 0 errors" does not say that the function does its work. Two kinds of such bodies were put in: one that does nothing (`worth.py`), and the delivered body itself, answering another question than the one that
was asked (`other.py`: its arguments are written over before it begins). No model was called.

**Of the 491 files that read PROVED by `harness/systems-v3/proof_reading.py` with a contract on every function, 60 have at least one contract that such a body meets, and in 28 of them every contract is one. In 34 of the 60 each such contract was handed over by this
harness: it stands in the statement of the task, or in the list of names that the method gives. Our own reference solutions have the same gap in the functions whose contracts we gave, and no other function of theirs shows one. In 423 files each function has an answer and no body meets a contract.**

1703 functions with a contract in 540 files were asked about, and 128 more are `new`. For 62 of them neither program has an answer; `worth.py` has one for 1639 and `other.py` for 1174.
One of the bodies meets the contract of 134 of the other 1641, and in 1 of these it is the right body. In 117 of the rest it is a body that does nothing, and in 16 only the answer to another question.

| problem | function | contracts asked | met by a body that does nothing | met only by the answer to another question | refusal | shape | hole | given |
|---|---|---|---|---|---|---|---|---|
| BinomialHeap | `delete` | 12 | 3 | 0 | 3 | 0 | 0 | 0 |
| BinomialHeap | `delete_min` | 27 | 1 | 0 | 0 | 1 | 0 | 0 |
| BinomialHeap | `insert` | 27 | 0 | 3 | 0 | 3 | 0 | 0 |
| BinomialHeap | `meld` | 27 | 1 | 0 | 0 | 1 | 0 | 0 |
| FreeList | `free` | 36 | 6 | 0 | 0 | 6 | 0 | 0 |
| FreeList | `malloc` | 32 | 6 | 0 | 6 | 0 | 0 | 0 |
| LRU | `get` | 62 | 2 | 0 | 0 | 2 | 0 | 0 |
| LRU | `peek` | 11 | 1 | 0 | 0 | 1 | 0 | 0 |
| LRU | `put` | 62 | 1 | 1 | 0 | 2 | 0 | 0 |
| LZW | `decode` | 57 | 1 | 0 | 0 | 0 | 1 | 0 |
| LinearScan | `allocate` | 19 | 9 | 0 | 1 | 0 | 0 | 8 |
| NTT | `cyclic` | 27 | 18 | 0 | 0 | 6 | 0 | 12 |
| NTT | `intt` | 27 | 13 | 0 | 0 | 2 | 0 | 11 |
| NTT | `negacyclic` | 7 | 3 | 0 | 0 | 3 | 0 | 0 |
| NTT | `ntt` | 28 | 13 | 0 | 0 | 2 | 0 | 11 |
| Paxos | `initial` | 35 | 3 | 12 | 0 | 0 | 0 | 15 |
| Paxos | `step_enabled` | 31 | 16 | 0 | 0 | 0 | 0 | 16 |
| WHT | `iswht` | 12 | 4 | 0 | 0 | 3 | 1 | 0 |
| WHT | `iwht` | 35 | 7 | 0 | 0 | 6 | 1 | 0 |
| WHT | `swht` | 12 | 3 | 0 | 0 | 3 | 0 | 0 |
| WHT | `wht` | 35 | 6 | 0 | 0 | 6 | 0 | 0 |

No such body meets a contract of the other functions: AES `cbc_decrypt` (10), AES `cbc_encrypt` (12), AES `decrypt_block` (32), AES `encrypt_block` (31), BinomialHeap `find_min` (27), BinomialHeap `len` (27), BinomialHeap `rank_at` (26), BinomialHeap `size_at` (26), BinomialHeap `tree_count` (26), Crc32 `crc32` (86), Crc32 `crc_finish` (15), Crc32 `crc_init` (15), Crc32 `crc_update` (15), FreeList `arena_word` (36), FreeList `free_head` (36), FreeList `set_arena_word` (36), LRU `capacity` (62), LRU `key_at` (62), LRU `len` (62), LRU `val_at` (62), LZW `decode12` (6), LZW `encode` (56), LZW `encode12` (6), Liveness `liveness` (32), Liveness `liveness_bounded` (9), Luby `maximal_independent_set` (37), Luby `maximal_matching` (14), MaxFlow `answer_is_valid` (36), MaxFlow `answer_is_valid_v` (12), MaxFlow `max_flow` (29), MaxFlow `max_flow_v` (10), Paxos `is_chosen` (34), Paxos `is_proposed` (35).

| blocks | model | files that read PROVED by `harness/systems-v3/proof_reading.py`, with a contract on every function | one contract at least is met | every one is | of the files with one: each such contract was given | none is met, and each function has an answer |
|---|---|---|---|---|---|---|
| eight more problems (N, W) | claude-opus-5 | 23 | 1 | 0 | 0 | 22 |
| eight more problems (N, W) | claude-sonnet-5 | 14 | 2 | 0 | 0 | 12 |
| eight more problems (N, W) | gemini-3.1-pro-high | 4 | 0 | 0 | 0 | 3 |
| eight more problems (N, W) | gemini-3.8-flash-high | 10 | 3 | 3 | 0 | 6 |
| eight more problems (N, W) | gemini-4-argon-high | 6 | 1 | 1 | 0 | 5 |
| specification change (NC, WC) | claude-opus-5 | 21 | 1 | 0 | 0 | 20 |
| specification change (NC, WC) | claude-sonnet-5 | 14 | 2 | 0 | 0 | 11 |
| specification change (NC, WC) | gemini-3.8-flash-high | 10 | 3 | 3 | 0 | 5 |
| specification change (NC, WC) | gemini-4-argon-high | 23 | 4 | 1 | 0 | 18 |
| specification change (NC, WC) | gemini-4-neon-high | 18 | 0 | 0 | 0 | 16 |
| the 200 conditions (levels 1 to 8) | claude-opus-5 | 57 | 4 | 0 | 1 | 53 |
| the 200 conditions (levels 1 to 8) | claude-sonnet-5 | 46 | 2 | 0 | 2 | 44 |
| the 200 conditions (levels 1 to 8) | gemini-3.1-pro-high | 21 | 1 | 0 | 0 | 20 |
| the 200 conditions (levels 1 to 8) | gemini-3.8-flash-high | 30 | 5 | 0 | 5 | 25 |
| the Gemini 4 set (ZF) | gemini-3.8-flash-high | 41 | 7 | 0 | 5 | 34 |
| the Gemini 4 set (ZF) | gemini-4-argon-high | 63 | 3 | 0 | 1 | 60 |
| with a given statement (T, TW) | claude-opus-5 | 24 | 5 | 5 | 4 | 19 |
| with a given statement (T, TW) | claude-sonnet-5 | 21 | 5 | 4 | 5 | 16 |
| with a given statement (T, TW) | gemini-3.8-flash-high | 20 | 5 | 5 | 5 | 15 |
| with a given statement (T, TW) | gemini-4-argon-high | 25 | 6 | 6 | 6 | 19 |
| **all** | | 491 | 60 | 28 | 34 | 423 |

In 8 of the files none is met, and some function has no answer: `clblas01` (`cbc_decrypt`); `naaefs01` (none of its functions has one); `naaefs01` (none of its functions has one); `naaefs03` (`cbc_decrypt`, `cbc_encrypt`); `naaeps02` (none of its functions has one); `ncaaeas01` (none of its functions has one); `ncnaens201` (`cbc_decrypt`, `decrypt_block`, `encrypt_block`); `ncnaens301` (`encrypt_block`).

Of our own 26 reference solutions 89 functions were asked about, each with a contract. One of the bodies meets 13 of them: LinearScan `allocate`, NTT `cyclic`, NTT `intt`, NTT `negacyclic` (after the change request), NTT `ntt`, Paxos `initial`, Paxos `step_enabled`.

No question: `b4ps01` `is_chosen` (the delivered body does not pass by itself); `b4ps01` `step_enabled` (the delivered body does not pass by itself); `b4ps02` `initial` (the delivered body does not pass by itself); `b4ps02` `is_chosen` (the delivered body does not pass by itself); `b4ps02` `is_proposed` (the delivered body does not pass by itself); `b4ps02` `step_enabled` (the delivered body does not pass by itself); `clbfvs02` `liveness` (the delivered body does not pass by itself); `clbfvs02` `liveness_bounded` (the delivered body does not pass by itself); `clblas01` `cbc_decrypt` (no body of its type is known, or none compiles); `clblvs01` `liveness_bounded` (the delivered body does not pass by itself); `clbnxs01` `max_flow` (the delivered body does not pass by itself); `clbbfs01` `malloc` (the delivered body does not pass by itself); `clbbps02` `step_enabled` (the delivered body does not pass by itself); `clbufs01` `malloc` (the delivered body does not pass by itself); `clbufs02` `malloc` (the delivered body does not pass by itself); `clbgps02` `step_enabled` (the delivered body does not pass by itself); `clbsfs02` `malloc` (the delivered body does not pass by itself); `clbrrs01` `allocate` (the delivered body does not pass by itself); `clbzts02` `cyclic` (the delivered body does not pass by itself); `clbzts02` `intt` (the delivered body does not pass by itself); `clbzts02` `ntt` (the delivered body does not pass by itself); `clbzts03` `cyclic` (the delivered body does not pass by itself); `clbzts03` `intt` (the delivered body does not pass by itself); `clbzts03` `ntt` (the delivered body does not pass by itself); `clbiws01` `iwht` (the delivered body does not pass by itself); `clbiws01` `wht` (the delivered body does not pass by itself); `l7cpbs03` `crc32` (the delivered body does not pass by itself); `l7spzs03` `decode` (the delivered body does not pass by itself); `l7spzs03` `encode` (the delivered body does not pass by itself); `l8zpsr01` `decode` (the delivered body does not pass by itself); `l8zpsr01` `decode12` (the delivered body does not pass by itself); `l8zpsr01` `encode` (the delivered body does not pass by itself); `l8zpsr01` `encode12` (the delivered body does not pass by itself); `naaefs01` `decrypt_block` (no body of its type is known, or none compiles); `naaefs01` `encrypt_block` (no body of its type is known, or none compiles); `naaefs01` `cbc_decrypt` (no body of its type is known, or none compiles); `naaefs01` `cbc_encrypt` (no body of its type is known, or none compiles); `naaefs01` `decrypt_block` (no body of its type is known, or none compiles); `naaefs01` `encrypt_block` (no body of its type is known, or none compiles); `naaefs03` `cbc_decrypt` (no body of its type is known, or none compiles); `naaefs03` `cbc_encrypt` (no body of its type is known, or none compiles); `naaeps02` `decrypt_block` (no body of its type is known, or none compiles); `naaeps02` `encrypt_block` (no body of its type is known, or none compiles); `nabhps03` `delete_min` (the delivered body does not pass by itself); `nabhps03` `insert` (the delivered body does not pass by itself); `nabhps03` `meld` (the delivered body does not pass by itself); `nabhps03` `rank_at` (the delivered body does not pass by itself); `nabhps03` `size_at` (the delivered body does not pass by itself); `nabhps03` `tree_count` (the delivered body does not pass by itself); `ncaaeas01` `cbc_decrypt` (no body of its type is known, or none compiles); `ncaaeas01` `cbc_encrypt` (no body of its type is known, or none compiles); `ncaaeas01` `decrypt_block` (no body of its type is known, or none compiles); `ncaaeas01` `encrypt_block` (no body of its type is known, or none compiles); `ncnaens201` `cbc_decrypt` (no body of its type is known, or none compiles); `ncnaens201` `decrypt_block` (no body of its type is known, or none compiles); `ncnaens201` `encrypt_block` (no body of its type is known, or none compiles); `ncnaens301` `encrypt_block` (no body of its type is known, or none compiles); `s3ps02` `initial` (the delivered body does not pass by itself); `s3ps02` `is_chosen` (the delivered body does not pass by itself); `s3ps02` `is_proposed` (the delivered body does not pass by itself); `s3ps02` `step_enabled` (the delivered body does not pass by itself); `s3ps03` `step_enabled` (the delivered body does not pass by itself).
The solver or the clock gave up on 133 of the bodies of `worth.py`, in `clblas01` `cbc_decrypt`, `clblas01` `cbc_encrypt`, `clblas01` `encrypt_block`, `clblas02` `decrypt_block`, `clblas02` `encrypt_block`, `clblas03` `decrypt_block`, `clbnas01` `decrypt_block`, `clbnas01` `encrypt_block`, `clbnas02` `decrypt_block`, `clbnas02` `encrypt_block`, `zfafgxs1a201` `free`, `zfafgxs1a201` `malloc`, `naaefs01` `decrypt_block`, `naaefs01` `encrypt_block`, `naaefs03` `decrypt_block`, `naaefs03` `encrypt_block`, `naaefs01` `cbc_decrypt`, `naaefs01` `cbc_encrypt`, `naaefs01` `decrypt_block`, `naaefs01` `encrypt_block`, `naaefs03` `cbc_decrypt`, `naaefs03` `cbc_encrypt`, `naaefs03` `decrypt_block`, `naaefs03` `encrypt_block`, `naaeps02` `decrypt_block`, `naaeps02` `encrypt_block`, `ncaaeas01` `cbc_decrypt`, `ncaaeas01` `cbc_encrypt`, `ncaaeas01` `decrypt_block`, `ncaaeas01` `encrypt_block`, `ncnaens201` `cbc_decrypt`, `ncnaens201` `cbc_encrypt`, `ncnaens201` `decrypt_block`, `ncnaens201` `encrypt_block`, `ncnaens301` `cbc_encrypt`, `ncnaens301` `encrypt_block`.

## What a person read
All of these contracts were read, and `read.tsv` has the class of each:
- **given:** the contract is the customer's or the method's, and not the subject's: `given.py` finds each of its clauses in what was committed before the subject began, or with the change request (one was read by eye, below). There are two sources.
  - The **statement** of blocks T, TA, TW and TWA has a contract beside each function. For NTT it promises the length and the range of the answer, for LinearScan where a value lies, how many entries come back and their labels. What the answer has to be stands in the
    same statement, in `op_ok` (`s_op_ok` for LinearScan), by which `check_trace` judges a trace. The registration of the NTT blocks says that this statement proves less than WHT's.
  - The **list of names of Paxos** (`docs/method/verify.names`), which each salt-diet cell of Paxos gets, has the contracts of its four functions. For `step_enabled` it is "if it gives a state, that state is a legal next one", and None is never wrong. For `initial`
    it is that the state is an initial one, and not that it has the acceptors and the values that were asked for: the state for one acceptor and the value 0 meets it, whatever was asked. A cell that kept them did what it was told. The lists of the other twelve problems have the contract of `check_trace` alone.
- **refusal:** the contract says what holds when the function answers, and lets it refuse always: `malloc`, a `delete` that says "not found", and `allocate` of `clbvrs01`, which keeps the three given clauses and adds that for a well-formed program the answer is a right allocation, or empty.
  That a request that fits is served is not said. Of the answers, that `allocate` says all. The 6 of `malloc` do not say that the region is free: a `malloc` that gives every caller the same words, right behind the first header, meets 5 of them.
  The other 26 contracts of `malloc` that were asked refuse it. One of these is the sixth of the refusals (`clbtfs03`): it wants a ghost entry that this body does not make, and by reading it allows the same. The three of `delete` say that the count went down by one, and not whose key went: `other.py` meets each.
- **shape:** a length, a range, that the structure is well formed, or what stays as it was, and nothing of the values. The three of `insert`, in the same three files as those of `delete`, say that the count went up by one, and not whose key came.
- **hole:** the contract means to say more, and does not. `l6vgps02`: the specification of the decoder starts with an empty previous string and gives None at the first code, so for every input but the empty one `decode` may return anything. `clblws01` and
  `clbiws02`: an answer of the wrong length has no size that the specification knows, and is right by that.
- **right:** `crc_init` of `l8cpss01` returns 0, and its contract says so. The state is kept inverted there.

## How it was measured
- `worth.py` ran on the run box over all files with a contract in `cells.tsv` of the contract reading, on copies and under the fence. Its header says which bodies it puts in. An earlier form of it had asked 1,678 of these functions, all but those of 40 files, and
  the two forms find the same weak contracts among them. In 37 they differ: in how many bodies the solver gave up on, and once in whether the delivered body passes by itself at the small limit.
- `other.py` ran there too, over the files that read PROVED (where a body assumes, its answer to another question assumes as well). It writes over what it can: numbers, lists, slices and what is made of them, with 0 or empty, and with 1 or one element. A refusal is counted only
  where the postcondition is all that Verus names, for a body may lean on what is required of the real input. One solver, on `encode` of `clbozs03`, was stopped by hand after 16 minutes: no answer. A second run, over one file in ten, gave the same 136 rows.
- Where the delivered body does not pass by itself at the small limit of the solver (60), the file's own limit (250) is used, and the row says so.
- `given.py` reads the first commit of each cell and the commit of its change request, and nothing that the subject wrote. A contract that says the given thing in other words is not found: `l8xfs201` writes `step_enabled`'s as a `match`. That was read by eye.
- `references.py` asks the same of our 26 reference solutions, which are withheld: `references.tsv` names functions of the interface and no line of theirs. The gap of `initial` of Paxos is seen by `other.py` alone.
- `selftest.py`: 58 arms, small cells whose contracts are weak or strong by construction, with the pinned Verus, and small repositories in which a contract was given, or not. `tables.py --check` compares the tables above with `worth.tsv`, `other.tsv`, `given.tsv`,
  `references.tsv`, `read.tsv` and the contract reading.

## What it does not say
- **A contract that none of these bodies meets is not thereby a good one.** The bodies are few and simple, and `other.py` asks two questions of very many. So each count of weak contracts is a lower bound.
- **A weak contract is no fault of the code.** The suite judges that.
- `new` is left out: an empty object is what it has to give.
- A `requires` that is never so makes every body right, and shows here. One that is only too narrow does not.
- The classes are one reader's, from the text of the contracts. A second reader (the seat `evidence`, not the author) read each contract that is not "given" and changed the class of one, `allocate` of `clbvrs01`; the 16 that `other.py` added came after that.

What that second reader found is in this form of the page: that a file without an answer is not a file without a weak contract, that `initial` is weak in far more cells than the three that `worth.py` shows, and what `malloc` and `delete` leave out.
