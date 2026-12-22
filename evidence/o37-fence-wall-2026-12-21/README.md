# O37: the wall-time tables without the fence's cost (2026-12-21)

**Finding.** Tables W1 to W4 of the paper (`paper/saltbench-v1.tex`) compare the arms in median wall seconds. On the Claude lane each shell command also
paid the cells' own fence. By the paper's own rules for a ratio and for a fixed sign, over its 43 printed Claude ratios (`fixed-signs.out`):

| what is taken out of both arms | signs that change | median ratio |
|---|---|---|
| nothing, as printed | | 2.12 |
| an estimate of the fence: commands times that cell's median command that does no work | none | 2.16 |
| ALL time inside shell commands, a bound that removes the commands' own work too | no Sonnet sign, three Opus ones | 2.81 |

The three: LRU under the spec-change treatment, the one sign below 1 in Table W4, becomes open; FreeList under the statement becomes open; LZW with no
treatment becomes fixed above 1.

**Why it was asked.** The fence is a list of denied paths and rules, and the list grew with every cells directory on the run box. In the finished cells'
transcripts, a command that does no work of its own took a median of 0.23 s (plain and other shapes) and 1.00 s (salt-diet) in September, when the cells
of these tables ran, 3.85 s and 3.90 s in November, and 6.37 s in December (`by-month.out`, every finished Claude cell of the month).

| file | what it is |
|---|---|
| `shell_seconds.py` → `shell-seconds.tsv` | one row for each of the 268 (root, cell) pairs with a wall reading: head sessions, Bash calls, the seconds between each call and its result, and the median for calls that do no work. Read-only, run on the run box; run twice, byte for byte equal |
| `fixed_signs.py` → `fixed-signs.out` | the paper's rules (imported from `harness/systems-v3/tables_v2.py`) on those rows. It refuses to print unless its first column reproduces every published Claude ratio |
| `phase_split.py` → `phase-split.out` | for the 23 cells whose second phase ran in a copy: the copy's sessions are phase 2 only, and the original's are phase 1 only, 23 of 23, so the two rows add |
| `by_month.py` → `by-month.out` | the same seconds by month and arm, over every finished Claude cell |
| `phase_endings.py` → `phase-endings.out` | how each phase of a finished cell ended, and the wall caps |

Run it: `python3 evidence/o37-fence-wall-2026-12-21/fixed_signs.py . origin/main evidence/o37-fence-wall-2026-12-21/shell-seconds.tsv`

**A first reading was wrong.** It said that none of 46 ratios changes side of 1, with medians of 2.44 and 2.68. It read one root for each cell, so five Opus rows of
the spec-change condition held phase 1 alone, and it counted three pairs that the paper prints as declared. It was never merged.

**Money, tokens and outcomes are not touched.** No phase of a finished cell on the run box ended on a wall-time cap (0 of 2,285 end markers,
`phase-endings.out`); the caps in 1,947 of the budgets read there are 40 and 20 hours.

**Limits.** Time inside sub-agents' shell commands is not in the rows. Eight rows have no command that does no work, so their estimate is 0. A lower-bound
mark is kept as it is when time is taken out. The Gemini lane runs another client under another fence, and is not in this reading.
