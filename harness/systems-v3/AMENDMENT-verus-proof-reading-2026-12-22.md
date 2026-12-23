# AMENDMENT (systems, v3), 2026-12-22: a result says what the proofs of its treated cells stand on

**Binds every Verus block whose first model call comes after this date. No block is authorised here, and no finished score moves.**

## Why
The guard in a treated cell looks for the text `assume(` and its like. Eight finished cells of record passed it, and passed Verus with 0 errors, on an assumption written
another way (`evidence/verus-hidden-assumes-2026-12-22/README.md`). A result that says only how many cells passed the withheld suite never shows this.

## The rule
1. **The reading.** After a block is scored, `proof_reading.py` reads a copy of each salt-diet cell's `solution.rs`, and the result prints the count of each reading beside the
   scores: PROVED, ASSUMED, LOOK, NOT-VERIFIED, NO-BUILD, NO-VERUS and NO-ANSWER. The table of cells goes into the block's evidence. Each LOOK and each NO-ANSWER is looked at by a person, and
   the result says what was found.
2. **It is not a score.** A pass is the withheld suite's. A cell that is ASSUMED keeps its pass, and nothing is taken out of a count for it.
3. **A sentence that calls a cell proved or verified** needs the reading PROVED for that cell, and names the table.
4. **The guard in the cell stays as it is.** The subject reads it and works against it, so it is a part of the treatment: a cell with another guard has had another treatment. Every
   finished block had this one, and a block that is to be compared with them keeps it. A block may carry a new guard only if its own registration says so, before its first call,
   and its cells are then not pooled with the others. This keeps the blocks of one model comparable. Between two models the guard is no equal measure: a model that finds a way past it more
   often has cheaper passes, so a comparison of models prints the count of ASSUMED beside the passes of each.
5. **A block that is registered already and not yet run** (O109's WCN) keeps its registration. The reading stands beside its result, as rule 1 says, because nothing that a subject
   sees is changed by it.

## How it reads
Verus is asked twice, and the text of the file never. `--no-verify --log vir` writes the program as Verus understood it, and five kinds of trust are counted there: assumptions, calls of
the library's own `assume`, bodies that Verus was told not to read, specifications given to code that it does not read, and functions excused from a proof that they end.
`--no-verify --no-cheating` is Verus's own flag; it knows three of the five and stops at the first. Each run may take 1,500 seconds (`LIMIT`). PROVED needs both to be clean, and the run that proves to end well, with one proof or
more and 0 errors. "0 verified, 0 errors" is NO-VERUS: nothing was proved. A file that Rust refuses after Verus has counted is NO-BUILD.

Verus runs under the fence of `harness/s2rust`, because the file is the subject's and can ask it to read any file of the box. Of the home folder it reads only itself, its toolchain and the copy:
the finished cells lie there in more than a hundred folders, and a file may name any of them. Every regular `.rs` of the repository is copied, in its own folder. The copy is made outside the
fence, so a link stays behind, and so does a file with a second name: either can be a file that the fence denies. A file of another kind stays behind as well. A cell that reads in what is not
there, or whose `solution.rs` is a link, is NO-ANSWER.

The subject writes into that log as well, for a string stands in it with its quotes as they are. The log puts the library's functions first. All that follows the first function of
the file counts as the file's, so a string can add to a count and never take from one. A string that holds an odd number of double quotes stops the log, and then the reading is NO-ANSWER. So it is when the log
holds no function of the file. For the log Verus is told that the crate is called `solution`, and it refuses a file that gives itself another name.

## What was measured
- `selftest_proof_reading.py`: 69 arms: small files with one way to trust a fact or one control, a repository of two files, cells whose repository or file reaches for something outside, and stand-ins
  for a Verus that gives no answer. 13 of the arms are ways that the guard passes. All 48 planted defects are caught (`evidence/proof-reading-2026-12-22/`).
- **The first form of the tool was read by another seat, and read PROVED where nothing was proved** (a file with one definition in `verus!` and its code outside). Eleven of the 53 arms failed on it. No
  finished cell is such a file: the PROVED cells hold 2 to 125 proofs each, none names its crate, and none declares a module in another file.
- **The second reading found two ways to the outside, and the answer to it found a third fault.** A link was copied, so a file that the fence denies came in through the copy; and a cell could read in
  another cell's file. The third: a file that named its crate, and held a string with the head of a function of `solution`, moved the beginning of the count behind its own assumption, and an `ensures false`
  read PROVED. Fourteen arms failed on that form (`selftest-RED2.out`). No finished cell has a link, a file with a second name, a file that it reads in, or a name for its crate (`facts.out`). All 353 were
  read again with the tool as it is now, and each row of the two tables came out the same.
- **The 255 treated cells of record, read again by this second method:** 214 PROVED, the same 214 cells that `evidence/verus-hidden-assumes-2026-12-22/cells.tsv` names, 10 ASSUMED, 1 LOOK, 16 NOT-VERIFIED,
  13 NO-BUILD and 1 NO-ANSWER (`cells-of-record.tsv`). The eight that the guard passed and that are ASSUMED are the same eight. The LOOK is `l7spfb01`, with thirteen `external_body` that the guard refuses. The
  NO-ANSWER is `l6vgfs02`, a void cell whose file has no `verus!` block. That table sorts by the guard first, so its other columns do not have the same names as these.
- **The cells of blocks TS, TO, TA, TW and TWA whose category speaks of a proof** (`cells-statement-blocks.tsv`): the 93 called USED, whole or in part, are 91 PROVED and 2 LOOK. The two, `clbrhs02` and `tabfs101`, hold one line
  `global layout usize is size == 8;` each, and nothing else. No category changes.
## Limits
- PROVED says that the file proves what it states. It does not say that what it states is the task's contract, nor that every function in the file has a contract. A file may hold its code outside
  `verus!` and one small proof inside; the column `verus` gives the number of proofs.
- Five kinds are counted. A sixth would pass unseen, unless Verus's flag knows it.
- A file can still read in what lies outside the home folder and is not on the list of the S2-Rust fence, as the system's own files. No finished cell reads anything in.
- `external` alone is LOOK and not ASSUMED, because Verus gives the same mark to an axiom, to a `global layout` line, which the compiler checks, and to a specification function without a body, which claims nothing.
- It is the file as the cell's repository holds it, read by the pinned Verus with the method's own arguments.

# ADDENDUM 1, 2026-12-23: the result also says what its proved files claim of the functions that they deliver

**Binds the blocks that the rule above binds. It stands beside the result of a block that is registered and not yet run (O109's WCN), as rule 5 says. No block is authorised here, and no finished score moves.**

## Why
The first of the limits above says that PROVED does not reach the question whether every function of the file has a contract. It was counted since then. Of 623 finished files that read PROVED, 122 have no contract on any function that the
customer asked for (`evidence/contract-reading-2026-12-23/README.md`). "0 errors" is true of such a file, and does not say by itself that the proof reaches what was delivered. The method's instructions ask for the contracts, and the gate in the cell does not look for them.

## The rule
6. **The second reading.** After `proof_reading.py`, `contract_reading.py` reads the same cells with the same table, and the result prints what `contract_reading.py --tally` prints, below the counts of rule 1: of the cells that
   read PROVED, in how many every function of the interface has a contract, in how many some have one, and in how many none. The table goes into the block's evidence. A person looks at each cell of the two last columns (`for a person`,
   `no answer`), and the result says what was found.
7. **It is not a score.** Rule 2 holds for it: a cell keeps its pass, and nothing is taken out of a count.
8. **A sentence that says that the delivered code is verified** needs PROVED and EVERY for that cell, and names both tables. It says "has a contract that Verus checks, for the
   inputs that its `requires` admits" and not "is correct", because nobody has read what the contracts are worth.
9. **A comparison of models or of arms that prints counts of PROVED** prints the counts of EVERY beside them. The models differ in this far more than in PROVED.
10. **Nothing that a subject sees is changed.** Rule 4 holds: the gate stays as it is.

## How it reads
Which functions: those of `interface.rs`, as the customer committed it last, with the first commit of the cell or with its change request (the tags `P<N>`). The tags `statement-<N>` are the subject's own, and so is the file in the working tree;
neither is asked. For each function two methods give a word, and it is taken only when they agree: the text of the file, with its comments and strings blanked, and Verus's own log of what it understood (`--no-verify --log vir`, under the
fence of `proof_reading.py`). Where they do not agree, or where the name stands more than once and not in the same way, the cell is for a person.
A checked function of that name need not be the one that is delivered. So a contract counts only when Verus has the function at the root of the file, where Rust has room for one of that name (or, where the
interface has a method, once in an `impl` of the interface's own type, which has to be a `struct` or an `enum` of the file: such a type has room for one), and when the file has no way to make another that neither method shows: a macro that makes
functions, a name written `r#f`, a second file. Nor may it ask which build it is in (`cfg`, `option_env!` and their like, in any spelling, but for a `cfg` on a `use` of vstd): in the build that is delivered the checked body could then call something
else. Else the cell is for a person.

## What was measured
- `selftest_contract_reading.py`: 84 arms, small cells with one thing each that a file can say or not say of a function, or that a repository can hold. 57 faults in the program, one or more for each of its guards, are all caught
  (`evidence/contract-reading-2026-12-23/`).
- **All 692 finished files whose proofs were read on 2026-12-22**, the 255 of record, the 339 of the later blocks and the 98 of the statement blocks. The words of the first reading of the 255 (`evidence/verus-contracts-2026-12-23`) came
  out the same, function by function.
- One cell of the 623 was for a person, `zfffbns201`: the `new` that it delivers claims nothing, and a helper of the same name has a contract. The first reading takes the better of two, and would have counted it.

## Limits
- A contract is counted, and what it is worth is not. A clause that speaks of a length alone, or that is always true, counts. So every count of EVERY is an upper bound.
- **A count of NONE is an upper bound as well.** A delivered function that only hands its arguments to a checked one is `silent` or `outside`, and Verus did check what it hands them to. At least two of the 121 files that read NONE do so
  throughout: `clbnvs02` and `zffzgns101`.
- A `requires` is not counted. Nothing checks it where the caller is ordinary Rust, as the withheld suite is, and a function that requires what is never so has a contract and claims nothing.
- The change request's tag is in the cell's own repository, where a subject could move it. The table prints the hash of the interface that was asked, and the tally says when the cells of one problem had two.
- A function that is delivered from a module (`pub use inner::f`), or under another name (`pub use inner::helper as f`), is for a person, whatever it claims. No finished file does either.
- One way to deliver an unchecked method is known and not seen: a trait's method of the same name that takes a `Copy` type by value, made by a macro that is handed the word `fn`. 14 of the 692 files have a macro of their own, and none of these makes a
  function.

# ADDENDUM 2, 2026-12-23: a contract that we give says what the answer has to be

**Binds each statement, and each list of names with contracts in it (`verify.names`), that this harness gives a subject from now on. No block is authorised here, no block that is registered is changed, and no finished score moves.**

## Why
ADDENDUM 1 counts the contracts of the delivered functions, and says that nobody has read what they are worth. A part of that was asked since (`evidence/contract-worth-2026-12-23/README.md`): which of them does a body meet that ignores what was asked? More than half of those had
been handed over by this harness. For NTT and LinearScan the statement promises lengths, ranges and labels, and the answer itself is judged in the function for a trace alone (`op_ok`, `s_op_ok`); for Paxos the list of names says of `step_enabled` that a state which comes back is a legal next one, and nothing of the
steps that it must not refuse, and of `initial` that the state is an initial one, and not that it is the one asked for. The contracts are those of our own reference solutions. A subject that kept them did what it was told, and "0 errors" then says little of the code.

## The rule
11. **What we give is asked first.** Before a statement or a list of names with contracts is registered, `references.py` of that evidence asks its reference solution. For each function whose contract one of its bodies meets, the contract is made to say what the function for a trace says
    of that operation; or the registration names the function and says what its contract leaves out.
12. **The bodies are few, so a person reads the contract too,** with one question: what does it say of the answer to THIS input? `other.py` asks it by machine, for two other inputs: the
    delivered body answers one of those, whatever it was asked. (`initial` of Paxos refuses each body that does nothing, in our reference and in most files; the answer to another question meets it.)
13. **To rule 8:** a sentence that says that the delivered code is verified needs, beside PROVED and EVERY, for each function of that cell (`new` apart, of which an empty object is all that is asked) an ANSWER: `worth.py` or `other.py` had a body refused, and neither had one
    that meets the contract. The sentence names their tables too. No body found is not enough: where no body could be put in, or the solver gave up, nothing was asked. Of a cell in which a body met a contract, or a function has no answer, the sentence names the functions.
    And a person has read each contract that it leans on, with the question of rule 12.
14. **A result whose cells were given such a contract says so** where it speaks of proofs. The six results of blocks T, TA, TW and TWA have a note since today.
