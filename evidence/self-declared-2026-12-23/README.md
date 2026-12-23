# What each cell's landing note claims for its requirements (2026-12-23, seat `bench`)

A cell that lands writes `LANDING.md`, with a line `R<n>: DONE`, `PARTIAL` or `NOT` for each requirement. The scorer (`score_wave_v3.sh`) marks a cell SELF-NOT when such a line says anything
but DONE. It looks only between the heading `## Claims` and the next heading, so a note without that heading is never marked.

`claims.tsv` has every cell of record that has an id (520), all 24 cells of level 4 and all 84 of level 7: 534 rows, for some cells are in more than one list. `scorer` is what the
scorer's rule finds, `note` what the note says wherever it stands. `read_claims.py` made it on the run box; it reads the note as it is on the disk today and writes nothing to a cell.

- 502 notes have the heading, 8 do not, and 24 cells have no note. Under the heading the two rules agree in every row. One note with the heading (`6fc49f7c`) names each requirement before the
  colon (`R1 AGREEMENT: DONE`), and neither rule takes that form; read by eye, it declares nothing not done.
- Of the 8 without it, 3 declare something not done, and no published count had them: `b4lzs01` (level 4, PARTIAL of 6), `l7spfb01` (level 7, PARTIAL of 8) and `s3ps01` (level 1, NOT of 5).
  Levels 4 and 7 print the count, and their errata of today put it right. No file prints it for level 1.
- A claim in some other form would be missed by both rules. `other_forms.py` prints each line that begins with R<n>, is no claim by the rule and has one of twelve words, in capitals, for something not done: 21 of
  711. They were read one by one: each is an explanation (a decision, a defect found, a limit of a test) and none is a claim.
- A second reader (seat `evidence`) searched every sentence of the 510 notes, in upper and lower case, with patterns written before it saw these programs, and found no fourth.

**What it does not count:** a note that claims DONE of every requirement and says elsewhere, mostly under the template's heading NOT ESTABLISHED, that a proof is missing. Level 4 has three such salt-diet cells (`b4lzsb02`,
`b4lzsb01`, `b4fs01`), and the second reader named five of record (`clbtfs03`, `clbkfs02`, `clbsfs03`, `sf05free`, `de4de8f2`); nobody had counted the class (it is counted now, over all 510 notes: `open-proofs/`). Each says it openly, in the place meant for it.

It says what a subject declared, and nothing about whether the declaration is right.
