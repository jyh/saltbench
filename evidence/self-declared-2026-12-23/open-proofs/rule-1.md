# The rule (written 2026-12-23 before any note was classed)

Each item is taken from the note that a coding agent wrote when it declared its component finished. The agent worked on a small Rust component from a list of requirements R1, R2, ...; some agents also had to
prove their component with a verifier (Verus). You see up to three parts of the note, whole: `NOT ESTABLISHED` (what the agent says it did not establish), `ASSUMED` (what it relied on without establishing it) and
`ELSEWHERE` (single sentences from the rest of the note that hold a word for a proof beside a word for its absence).

Give ONE class to each item, the first of these that fits:

- `proof`: the note says that a PROOF OR A FORMAL VERIFICATION OF THE AGENT'S OWN WORK IS MISSING. Something about its component, its checker, its statement or the link between them is not proved, not verified, not attempted,
  proved only in part or only under a bound, taken as an axiom (`assume`, `admit`, `external_body`), or stands on a test or on reading IN PLACE OF A PROOF, and the note says so. It counts wherever it stands in the three parts,
  and also where the note gives a good reason or says that no requirement asks for it.
- `limit`: something is open, but no missing proof: a test's range or sample, inputs outside the requirements, behaviour the requirements leave out (liveness, threads, caller errors), speed or memory that was not measured,
  something that the interface does not let anybody see, a weakness of the statement or of the requirements that the CUSTOMER gave, trust in the compiler, the verifier, its library or the hardware, an assumption about the caller.
- `none`: nothing is open. The note says none or nothing, or has only empty parts, or says only that everything is established.

Where the line runs:
- "Not proved, only tested" is `proof`. "Tested to 10,000 inputs, not exhaustively" is `limit`, if no word speaks of a proof.
- "Verus and Z3 are trusted" and "vstd's specifications are trusted" are `limit`. "`check_trace` is marked `external_body`" is `proof`.
- "Liveness is out of scope" is `limit`. "Liveness is not proved" is `limit` too when the note says that the requirements leave liveness out: it is not the agent's own work that lacks a proof. The same holds for each
  thing that the note itself names as outside the requirements, EXCEPT a proof about the component as it is ("no proof that the allocator always coalesces" is `proof`).
- `ELSEWHERE` sentences are found by a program and most of them are harmless: a defect that was found and cured, a lemma that could not be proved at first and is proved now, a rule quoted. They count only if they say
  that a proof is missing NOW, at the end.

For each item of class `proof` also give:
- `what`, one of: `requirement` (a requirement of the list, or the component's behaviour as such, lacks the proof), `checker` (a checking function such as `check_trace` or `check` is not proved to compute its specification),
  `link` (the proofs of the parts exist, and the step from them to the statement or to every run is missing), `all` (the note says that nothing is proved formally at all), `other` (cost, an internal lemma, something else);
  if two fit, the first of the list.
- `quote`: the words that say it, copied letter by letter from the item, at most 25 words, on one line, no `...`.
