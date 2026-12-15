# paper/ — SaltBench v1

`saltbench-v1.tex` is the arXiv source (cs.LO, cross-list cs.SE and cs.AI). Every number in it
carries a `\src{...}` comment naming the file in this repository it was copied from; the macro
expands to nothing in the PDF, so the sources travel with the text and never print.

Build:

```
cd paper && tectonic saltbench-v1.tex
```

(any pdflatex with booktabs, enumitem, microtype and hyperref also works: `pdflatex saltbench-v1.tex` twice).

Version 2 of the report adds the complete pilot matrix. Its table is derived, not typed:
`matrix_census_table.py` reads the matrix census's live row, checks the twenty rows against it, and
with `--check` refuses if the rows in the tex differ from what it derives.

Its four descriptive tables (Section 5.2) are copied, not typed: `descriptive_tables.py` parses them
from `harness/systems-v3/RESULT-descriptive-tables-v2-2026-09-27.md`, prints the LaTeX rows, and with
`--check` refuses if the rows in the tex differ from the result file (`--self-test` perturbs one digit and
requires the refusal).

Version 3 adds the same matrix in modelled list-price dollars and in wall time (Section 5.3), and the
Opus head-versus-subagent split (Table S1, in the appendix on where an Opus cell's tokens and dollars go). Those eleven blocks are copied the same way:
`cost_tables.py` parses them from `harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md`, and
`--check` refuses on any difference (`--self-test` perturbs one dollar, one wall and one share digit).

Version 3 also reads the matrix for correctness (Section 5.4, Tables P1–P4, declared post hoc). Those six
blocks are copied the same way: `correctness_tables.py` parses them from
`harness/systems-v3/RESULT-correctness-tables-v3-2026-10-01.md`, `--check` refuses on any difference, and
`--self-test` perturbs one pass count and one sign.

Version 4 corrects Tables T1–T4 (O57): the Gemini lane's meter had read each cell's parent conversation and none of its
sub-agent conversations. `descriptive_tables.py` now copies from
`harness/systems-v3/RESULT-descriptive-tables-v2-O57-remeter-2026-10-13.md`, printed by the same `tables_v2.py` with
`--add-T`; `harness/systems-v3/DIFF-O57-remeter-2026-10-13.md` lists every changed row against version 3's file, which
stays as printed. No Claude row changes and no fixed sign flips. The dollar and wall tables are not re-computed; the
Gemini dollars carry the declared O57 limit.

Version 5 adds three dated sections (Sections 6 to 8: a second model run on the matrix, and two reads of the explanation
arms' Lean) and corrects one sentence. The abstract's isolation clause is narrowed to the Claude lane: on the Gemini lane
the client served web search results to 3 matrix cells of record and 2 of Section 6's
(`evidence/o37-agy-web-served-2026-11-20/`, census ADDENDUM 47). Those cells keep their verdicts and leave every
comparison. The tables stay the tables of record, still copied by the three scripts above. The re-cut without the five
cells (`evidence/o37-agy-web-served-2026-11-20/recut/`) is stated in prose beside them in Section 5.1, entry by entry.
Version 5 also carries the two temp-directory limits of census ADDENDA 41 and 42, which move no count.

Version 6 adds three sentences to the related work (Section 1, on a research post of 2026-10-22) and corrects sentences
that said more than their records, among them: two of the abstract, the fence's read denials and its account of how
ground truth was kept from each arm (Section 3.2), the systems population's own limits (Section 4), the S2-Lean runs'
order and caps and the triage's population, inputs and witnesses, no longer called kernel-checked (Sections 10.3 and
10.4), the statement that the repository redistributes no SWE-bench task text (Section 10.1: the public history still
holds the 30 problem statements), what the hard band's count of 9 bounds (Appendix C), and what is not yet public
(Section 12). The task-form table of Section 2.1 drops a row that no record carries. It changes one test result that
version 5 printed, the S2-Rust cap example of Sections 9 and 10.5: that prose reported one episode that read zero at a
40-call cap and passed 39 calls later, while version 5's table in Section 11 printed both of the record's two episodes,
the second a fresh run that passed at call 79 under a cap of 120. It changes no other count, price or test result, and the tables the
scripts above copy are unchanged.
