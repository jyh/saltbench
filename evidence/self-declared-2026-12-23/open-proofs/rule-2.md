# The second rule (written 2026-12-23 before any of these notes was classed by it)

Each item is the whole note that a coding agent wrote when it declared its Rust component finished. The agent had to prove its component with the verifier Verus against a statement (spec functions, `trace_ok`, a model) and says
in this note that some proof is missing. The question is WHICH proof. One class for each item:

- `main`: at least one function that the component delivers (such as encode, decode, new, malloc, free, get, put, crc32, check_trace, check, the exec_ steps of a protocol) has, by the note's own words, no machine-checked proof that its
  RESULTS are what the statement says: the proof was not attempted, not finished, deferred, bypassed, left as a stub, replaced by tests, taken as an axiom (`assume`, `admit`, `external_body`), or covers only bounds and the absence of panics,
  or the statement was made so weak that it says nothing of the results.
- `part`: by the note, each delivered function has a proved contract on its results, and what is missing stands beside that: one clause or one property of HOW it works (one table lookup for a byte, no state, cost, no crash on inputs outside the
  precondition), the behaviour outside the precondition, one theorem over whole runs or traces that ties the proved contracts together, the reading of the English by the statement.
- `unclear`: the note does not say enough to choose.

A requirement that rests on "the model" or "the reference" is `main` if the note says that the delivered function is not proved equal to that model, and `part` if it is.
A note may contradict itself (`R1: DONE: proved` above, "not proved" below): take what it says under NOT ESTABLISHED and ASSUMED, and add the word `contradicts` in the third column.
Third column: `contradicts` or `-`. Fourth column: the words that decide it, copied letter by letter from the item, at most 30 words, on one line, no `...`.
