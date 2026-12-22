# O37: the wall-time tables without the fence's cost (2026-12-21)

**Finding.** The wall-time tables compare the arms in median wall seconds. On the Claude lane each shell command also paid the cells' own fence. By the paper's own
rules for a ratio and for a fixed sign, over the 43 printed Claude ratios (25 in the paper's Table W4, and 18 brownfield ones that only
`harness/systems-v3/RESULT-cost-tables-v3-2026-09-29.md` prints), in `fixed-signs.out`:

| what is taken out of both arms | signs that change | median ratio |
|---|---|---|
| nothing, as printed | | 2.12 |
| an estimate of the fence: commands times that cell's median command that does no work | none | 2.16 |
| ALL time inside shell commands, a bound that removes the commands' own work too | no Sonnet sign, three Opus ones | 2.81 |

The three: LRU under the spec-change treatment, the one sign below 1 in Table W4, becomes open; FreeList under the statement becomes open; LZW with no
treatment becomes fixed above 1.

**Why it was asked.** The fence is a list of denied paths and rules, and the list grew with every cells directory on the run box. So a command that does no work of its own
took longer from one wave of cells to the next, and it took the same time in both arms of a wave, October apart, where salt-diet has six sessions
(`by-month.out`, medians, every finished Claude cell whose directory still stands):

| wave | plain | salt-diet |
|---|---|---|
| September, the first cells | 0.20 s | 0.21 s |
| September, the later blocks | 1.01 s | 1.01 s |
| October | 2.62 s | 1.76 s (6 sessions) |
| November | 3.87 s | 3.90 s |

In December only one-arm blocks of another kind ran, at 6.2 to 6.5 s. The cells of these tables ran in both September waves.

**Corrected on 2026-12-22, after a first reader.** This page said that the September figure was 0.23 s for "plain and other shapes" and 1.00 s for salt-diet. That was not a
difference between the arms. The script took the arm from the directory's name, and the first September roots held both arms under one name. The arm is now
the cell's own record of it. Two more faults, which changed no figure of the first table: a command of several lines was counted as one that does no work when its first word was `echo`
or `cat` (two medians of 268 moved, by 0.01 s), and the phase check below could not have failed.

| file | what it is |
|---|---|
| `shell_seconds.py` → `shell-seconds.tsv` | one row for each of the 268 (root, cell) pairs with a wall reading for a phase or a cell (six of them have no reading for both phases, and the tables leave those out): head sessions, Bash calls, the seconds between each call and its result, and the median for calls that do no work. Read-only, run on the run box; run twice, byte for byte equal |
| `fixed_signs.py` → `fixed-signs.out` | the paper's rules (imported from `harness/systems-v3/tables_v2.py`) on those rows. It refuses to print unless its first column reproduces every published Claude ratio with its mark |
| `phase_split.py` → `phase-split.out` | for the 23 cells whose second phase ran in a copy: every session of the original ended before phase 1's end stamp (by 9 to 60 s), and every session of the copy lies between the two stamps, 23 of 23, so the two rows add |
| `by_month.py` → `by-month.out` | the same seconds by month, wave and arm; 46 sessions whose cell directory is gone are left out |
| `phase_endings.py` → `phase-endings.out` | how each phase of a finished cell ended, and the wall caps |

Run it: `python3 evidence/o37-fence-wall-2026-12-21/fixed_signs.py . origin/main evidence/o37-fence-wall-2026-12-21/shell-seconds.tsv`

**A first reading was wrong.** It said that none of 46 ratios changes side of 1, with medians of 2.44 and 2.68. It read one root for each cell, so five Opus rows of
the spec-change condition held phase 1 alone, and it counted three pairs that the paper prints as declared. It was never merged.

**Money, tokens and outcomes are not touched.** No phase of a finished cell on the run box ended on a wall-time cap (0 of 2,285 end markers,
`phase-endings.out`); the caps in 1,947 of the 2,014 budgets read there are 40 and 20 hours, and in the other 67 between 30 minutes and 8 hours.

**Limits.** Time inside sub-agents' shell commands is not in the rows. Eight rows have no command that does no work, so their estimate is 0. A lower-bound
mark is kept as it is when time is taken out. The Gemini lane runs another client under another fence, and is not in this reading.
