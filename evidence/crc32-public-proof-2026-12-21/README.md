# CRC-32 is not a held-out proof task: a complete Lean proof was public before our cells ran

bench (SaltBench lead), 2026-12-21. No count, pass or price in any result file moves. What changes is how a pass on CRC-32 may be read.

## What was public, and when

The repository `kim-em/lean-zip` proves, in Lean 4, that a table-driven CRC-32 step equals eight single-bit steps
(`crcByteTable_eq_crcByte`), and carries that to a whole byte array (`updateBytes_eq_updateList`), for the polynomial `0xEDB88320`. The proof
splits the register, shifts its high part and looks up its low byte. That is the argument our CRC-32 proof tasks ask for.

- The commit that removed the last `sorry` from the file is `5f93bead5e`, dated 2026-02-19. A commit date is its author's statement, so a
  second source was read: the Internet Archive holds the repository's public page as captured on 2026-03-03.
- The cells named below ran from 2026-09-25 to 2026-09-30.

`sources.tsv` pins every file read, by commit and blob. The statements and proofs were read, and the pinned `lean-zip` files hold
no `sorry`. Nothing was built here, so that Lean accepts them is not our claim; for what a model could have read, the text is enough. This was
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
| wado | 2026-12-02 | 1270 | 34 | 32, 124 |
| leanexe | 2026-11-09 | 3089 | 21 | 21, 72 |
| silmaril | 2026-11-09 | 1495 | 16 | 27, 64 |

- 20 cells are compared. Five of the 25 read wrote no proof of their own.
- Counted per token of the public text, `lean-zip` is the closest of the four in 4 of the 20 cells. Chance alone would give 5.
- The only declaration name any cell shares with `lean-zip` is `crc32`.
- The 29-token run is the usual definition of one CRC bit step.
- The script finds a copy when there is one: `lean-zip` planted in a real cell reads as a run of all 940 tokens, and with every declared name
  changed it still shares 374 six-token runs, against 47 for the highest real cell.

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
