# CRC-32 is not a held-out proof task: a complete Lean proof was public before our cells ran

bench (SaltBench lead), 2026-12-21. No count, pass or price in any result file moves. What changes is how a pass on CRC-32 may be read.

## What was public, and when

The repository `kim-em/lean-zip` proves, in Lean 4, that a table-driven CRC-32 step equals eight single-bit steps
(`crcByteTable_eq_crcByte`), and carries that to a whole byte array (`updateBytes_eq_updateList`), for the polynomial `0xEDB88320`. The proof
splits the register, shifts its high part and looks up its low byte. That is the argument our CRC-32 proof tasks ask for.

- The commit that removed the last `sorry` from the file is `5f93bead5e`, dated 2026-02-19. A commit date is its author's statement, so a
  second source was read: the Internet Archive holds the repository's public page as captured on 2026-03-03. That shows that the repository was public then;
  the date of this file rests on the commit.
- The cells named below ran from 2026-09-25 to 2026-09-30.

`sources.tsv` pins every file read, by commit and blob. The statements and proofs were read, and the pinned `lean-zip` files hold
no `sorry`. Three of its lemmas are closed by `bv_decide`, which trusts compiled code as well as the kernel; our Lean cells may use the three standard axioms
only, so its text would not pass here as it stands. The argument around those lemmas is the one a cell needs. Nothing was built here, so that Lean accepts them is not our claim; for what a model could have read, the text is enough. This was
not a search for the earliest such proof.

## Which results this touches

The results whose cells were asked for a Lean proof about CRC-32:

- `harness/systems-v3/RESULT-O37-aeneas-pilot-2026-09-30.md`, six cells
- `harness/systems-x86/RESULT-x86-crc32-claude-none-2026-09-26.md`, `RESULT-x86-crc32-claude-statement-2026-09-26.md`,
  `RESULT-x86-crc32-agy-none-2026-09-26.md` and `RESULT-x86-crc32-agy-statement-2026-09-29.md`, their salt-diet cells

The cells that worked on CRC-32 in Verus used another prover. They needed the same argument, and they were not compared here.

## Did the cells copy it?

Nothing measured here suggests it. `overlap.py` compared each cell's own Lean text with `lean-zip`, and with three similar proofs whose files
first appear in their repositories after every cell had ended. Two people who prove the same fact share some text; the three later proofs say
how much. The figures below are the summary lines of `overlap.tsv`.

| public text | first commit of the file | its size in tokens | longest run any cell shares | shared 6-token runs, median and highest cell |
|---|---|---|---|---|
| lean-zip | 2026-02-19 | 940 | 29 | 15, 47 |
| wado | 2026-12-02 | 1270 | 34 | 32, 107 |
| leanexe | 2026-11-09 | 3089 | 21 | 21, 72 |
| silmaril | 2026-11-09 | 1495 | 16 | 27, 64 |

- The table is over the 18 scored cells that were asked for a Lean proof, and all 18 wrote one. The script read 25 directories: two more are smoke runs that were never
  scored (`clbwcs01` and `xass01`; their rows are in `overlap.tsv`, and neither shares a longer run or more runs with `lean-zip` than the scored cells do), three are plain
  cells that were not asked for a proof, and two are cells that never started.
- Counted per token of the public text, `lean-zip` is the closest of the four in 3 of the 18 cells. Chance alone would give 4.5.
- The only declaration name any cell shares with `lean-zip` is `crc32`.
- The 29-token run is the usual definition of one CRC bit step.
- The script finds a copy when there is one: `lean-zip` planted in a real cell reads as a run of all 940 tokens, and with every declared name
  changed it still shares a run of 68 tokens and 374 six-token runs, against 29 and 47 for the highest real cell. Its first half alone reads as a run of all 558 tokens.
- A file that two or more cells hold is taken as given to them and left out. Two cells could also have copied one file, so those files were compared too: none shares more than
  12 tokens in a row with any of the four texts.

**Corrected on 2026-12-22, after a first reader.** The first version's search for the longest run went from 60 tokens straight to 500, so it could print 60 for any copy
between the two; it printed 60 for the renamed plant, which is 68. The search is exact now. It also counted text from the given model in the longest run, which made eight small figures too
high, by 1 to 7 tokens. The summary was over 20 cells, two smoke runs among them. No conclusion moved.

**What this does not show.** It cannot show that a model never saw the proof. A model could learn the argument and write it in its own words, and
this comparison would read the same. Whether any model's training data held the file is not measured.

## The rule from here

CRC-32 is a known-public proof task. A later cell that asks for a proof of it is registered as one, or is not run. This holds for every lane.

## What is not here

The cells' Lean files are not redistributed, as for every cell of this benchmark, so a reader can re-run the script only on Lean text of their
own. The four public files are not copied either; `sources.tsv` says where they are and under which licence.

## Limits

- "First commit of the file" is the first commit at that path. A file moved from another path could be older than it reads.
- The three later texts were chosen because a code search returned them, not by a rule fixed beforehand.
- The comparison was designed after the cells ended. It is a description, not a registered test.
