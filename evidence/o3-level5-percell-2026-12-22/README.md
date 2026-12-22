# Two sign counts, by cell: what the correctness reading says without the five cells that leave it (2026-12-22)

*bench (lead). Post hoc, read after every table it touches was public. It replaces no table of record.*

Five matrix cells of the Gemini lane keep their verdicts and leave every comparison: three that were served a web search
(census ADDENDUM 47) and two that received another record's content (census ADDENDUM 52). The re-cuts of 2026-11-20 and
2026-11-25 print two conditions as `unmeasured` once a cell of theirs is out, because level 5 recorded both by a count and
not by cell. An unmeasured condition has no sign, so the sign counts printed there lose a row each time. This page reads
the missing verdicts and counts the signs again.

## What it finds

| tables | greenfield `−` | greenfield `+` | brownfield `−` |
|---|---|---|---|
| of record | 8 | 2 | 5 |
| less the 3 web-served | **9** | 2 | 5 |
| less all 5 | **9** | 2 | 5 |

`signs.out` prints each row. Two conditions decide it, both `gemini-3.8-flash-high`, greenfield, no treatment:

- **Paxos: `=` becomes `−`.** The record says 2 of 3 in each arm. The web-served cell `l5psra202` is one of salt-diet's two
  passes, so without it salt-diet has 1 of 2 against plain's 2 of 3. The re-cut of 2026-11-20 prints no sign here.
- **FreeList: `−` stays `−`.** The record says 0 of 3 for salt-diet, so whichever cell leaves, 0 of 2 remain, against plain's
  1 of 3. The re-cut of 2026-11-25 prints no sign here.

⛔ **Both signs turn on that one cell.** With the web-served cell the row is `=` (2 of 3 against 2 of 3); without it, `−` (1 of 2 against
2 of 3). Each is a count under the registered rule, over two or three cells, with no test. Neither says whether the method makes code
more or less correct.

## Where the verdicts come from

`percell.tsv`: twelve cells, the two conditions in both arms. Each cell's `solution.rs` was copied from the run box with its
working tree clean, and the withheld suite of its problem was run on the copy on the scoring box, on 2026-12-22. The suites
have not changed since 2026-09-04, before the cells ran. No cell was written to. `solution_sha256_16` names the bytes scored.

**Control:** the record prints one count per condition, and for Paxos the three test counts as well. The re-score gives the
same: FreeList plain 1 of 3 and salt-diet 0 of 3 (`RESULT-gemini-flash-level5-2026-09-15.md`, §A2); Paxos plain 2 of 3 with
17/17, 17/17, 16/17, and salt-diet 2 of 3 with 17/17, 17/17, 16/17 (§C1). `signs.py` checks
the whole table, both arms, before it uses it: a verdict must agree with its own test count and exit code, a cell must stand once and in its
own condition, and each condition must add up to its count of record. `faults.py` plants thirteen faults and each is refused
(`faults.out`; the first cut of `signs.py` let twelve of them through, which a first reader of this page found). The first block of `signs.out` reproduces the counts of record.

## Files

```
python3 -I evidence/o3-level5-percell-2026-12-22/signs.py               # signs.out
python3 -I evidence/o3-level5-percell-2026-12-22/signs.py --no-percell  # signs-no-percell.out: the tracked record alone
python3 -I evidence/o3-level5-percell-2026-12-22/entries.py .           # entries.out
python3 -I evidence/o3-level5-percell-2026-12-22/faults.py              # faults.out
```

- `signs-no-percell.out` shows what the two counts alone allow: FreeList is `−` either way, Paxos is `+` or `−`. The level-5 result says more in
  words: `l5psra202`'s "PASS stands as a floor" (§C4, item 2), which is the verdict `percell.tsv` gives it.
- `entries.out` lists every entry of the token, cost, wall and correctness tables that moves, from the tracked `*-moved.txt`
  files: of record, less the 3, less all 5. The two content cells move 23 entries. For the correctness rows it prints what the
  re-cuts print, so `unmeasured` and `—` stand there for the two conditions above.

## Limits

- The registered rule (REGISTRATION-correctness-tables-v3, ADDENDUM 3, rule d) reads a condition recorded by count whole or not
  at all. This page adds verdicts by cell beside that rule. It does not change the instrument, its map or its output.
- Two whole rows exchanged inside one condition would pass every check of `signs.py`; for the web-served cell the sentence above fixes the verdict.
- A suite's pass is bounded by the suite. The suites are withheld, so the page names no test.
- The other 50 cells that named another record's path stay in every comparison, labelled (census ADDENDUM 52).
