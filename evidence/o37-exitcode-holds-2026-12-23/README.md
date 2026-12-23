# O37: which RESULT files rest on a cell with the `Exit code 1` limit (2026-12-23)

Census ADDENDUM 55 (2026-12-15) says that each RESULT file that names or holds an affected cell carries its limit. The map it was made from
(`evidence/o37-claude-exitcode-2026-12-15/result-files-map.tsv`) looks at the cells that a file NAMES, and for a block of the Claude lane at its root.
A file whose figures rest on cells that it does not name was left out, or its count was too low. Census ADDENDUM 62 is the correction; `holds.tsv` has
the count of every file.

- `populations.tsv`: for every file of `harness/RESULT-CHECKERS.tsv`, whose cells it rests on (a table and a pattern, a root, or a word that says why none).
- `holds.py`: derives the counts, prints what a file owes (`--text`), and checks both ways: each file that owes the paragraph has it once and to the
  letter, no other file has it, and the 39 paragraphs of 2026-12-15 say the number of the map. `--selftest`: the tree has to be clean, and each planted fault is refused for its own reason.
- `holds.tsv`: its table. `own` = the file's own cells, `own_in_census` = those with a transcript in the census, `affected` = with those named above the paragraph.

**Limits.** Whether a row of kind `names`, `mention`, `agy`, `none` or `other` is right was read by hand; the program only refuses such a file when it
names an affected cell (`mention` may). A cell with no transcript in the census is counted as not known, never as unaffected. Whether an outcome or a
cost moved is not measured. The agy addendum on `/tmp/claude` (2026-11-15) speaks of the cells that a file NAMES, so it is right as it stands, and
narrower than this.
