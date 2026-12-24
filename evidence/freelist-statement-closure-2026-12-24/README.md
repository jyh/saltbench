# FreeList's statement section was not closed: what was missing, and what the 48 cells did about it (2026-12-24, seat `bench`)

The source of ADDENDUM 5 of `harness/systems-v3/AMENDMENT-statement-arm-pilot-2026-09-09.md`. Read-only over the task cards and the finished cells; no model was called and no cell was changed.

| file | what it is |
|---|---|
| `closure.tsv` | the 13 cards that have a statement section: is the section closed over itself and the interface, and which names are missing. For Paxos the names are counted, not listed; no cell was ever given its section |
| `closure.py` | the program that made it, on the systems tree at `6d7f398f`. At the pilot's own tree, `311b208a`, the five sections of that day read the same. It asks more than the extractor's own `--check`, which knows no types |
| `cells.tsv` | the 48 finished cells that were given FreeList's section: four models, both fields, both arms, three each. What each wrote for the missing constant that matters, and where |
| `cells.py` | the program that made it. Its header says what each column and each class means |

- **No value of the withheld reference is here.** The class `other>=` says only that a cell's value is not below the reference's.
- **What a clone can check:** the counts of the addendum against the two tables. It can not make the tables again: the cards, the reference and the cells are not public.
- **Controls, 2026-12-24.** With a made reference whose constant is very large, 5 cells read `BELOW`, a class no cell has in `cells.tsv`. With one byte of the section changed, all 48 read `NOT-EQUAL`. Without the constant in the reference, `cells.py` refuses (exit 1), and so does `closure.py` at a commit without cards.
- **What the tables can not say:** a check that a cell wrote under other names reads as `-`, or as `own` in the salt-diet arm. `refuses` sees a comparison of the alignment in an `if`, and no other form of refusal.
