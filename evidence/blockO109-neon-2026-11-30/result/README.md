# Block NCN (Neon): the per-cell table of record and how it is made (bench, 2026-12-03)

The RESULT is `harness/systems-v3/RESULT-gemini-blockNCN-neon-2026-12-03.md`. Every figure line in it is printed by
`neon_cells_gen.py --summary` in this directory, and `ncn_result_check.py` asserts the RESULT carries every NCN line verbatim and that the
population line reads `rows N · ENDED N · IN-FLIGHT 0 · NOT-RUN 0`.

## Reproduce
```
cd evidence/blockO109-neon-2026-11-30/result
NEON_RUNS=receipts python3 -I neon_cells_gen.py            > cells.tsv      # the table of record (48 rows: NCN's 36, WCN's 12)
NEON_RUNS=receipts python3 -I neon_cells_gen.py --summary  > summary.txt
NEON_RUNS=receipts python3 -I neon_cells_gen.py --summary | python3 -I ncn_result_check.py ../../../harness/systems-v3/RESULT-gemini-blockNCN-neon-2026-12-03.md
```
`cells.rc` and `summary.rc` hold the two exit codes (0, 0). WCN holds only T-WCN (block cell 21) at this date; WCN gets its own RESULT
after its other 11 cells.

## Inputs (each copied, never retyped; `SHA256-16.txt` lists every file)
- `manifests/` (NCN-all.tsv 36 rows, WCN-all.tsv 12): the hand's manifests, byte copies. The population is the manifests, never the receipts.
- `cell_facts.json` (`nca_facts.py`, the NCA tool of record, blob 650d0b59270d) and `extras.json` (`neon_extras.py` fe4e22ec58af), each run
  on the run box over `rows48-ncafacts.tsv` / `rows48.tsv`, read-only, at 2026-12-03T09:59:27Z: after the chain's last cell ended
  (09:23:28Z) AND after the hand's CHAIN-END harvest ended (09:55:33Z), which wrote the G readings these files carry. An earlier read at
  09:47:54Z, while that harvest was writing, differed in 39 G fields of 13 cells; it is not used.
- `ctl_census.tsv`: "by the tracked ctl_census.py --join, as NCA did". `ctl/neon_ctl.py` runs NCA's OWN functions (join_input, fetch_ctl,
  derive_ctl), loaded from main's `evidence/blockNCA-WCA-result-2026-11-24/nca_cells_gen.py` (blob b0b8f846236c) with HERE and population()
  re-bound to NCN's 36 rows; the census tool is main's `evidence/o37-agy-ctl-read-census-2026-11-25/ctl_census.py` (3c9cb8366f7e). On the
  run box: `SELFTEST 27/27 | rows=36 NONE-NAMED=36`. `ctl/` holds the join input, the join and the hits (one PARENT hit, ncnlsns201, a
  `python3 -c` command, within NONE-NAMED). The join's haystack: 196 transcripts, 7,185 calls, no row with 0 of either. LIMIT, NCA's,
  carried: it reads the brain LEFT in the cell, which is phase 2's (the aside moves phase 1's).
- `receipts/`: the hand's receipts the generator DISCOVERS, in its own layout: every `*.p2.score.txt` under a dir its regex names (T-NCN's,
  Luby's, and the six CHAIN-END harvests) and every `ncn-o109-2026-11-30/*harvest*.out` (the G receipts). 49 files, 45 of them passed
  ONCE through the seven-rule substitution stated in words in `../README.md`; `SUBSTITUTED.tsv` lists each one's sha256/16 as written
  beside the tracked copy's. The generator on the AS-WRITTEN receipts and on `receipts/` prints byte-equal tables and summaries (checked when
  this directory was assembled).
- `chains/`: the second chain's final log and its CHAIN-END (`ncnblkb-*`), through the same substitution. The first chain's log and the
  Luby chain's are `../pause/ncnblk-chain.log` and `../luby/chain.log`.

## The generator's mutants (`gen_mutants.py` 9a3f33011846)
`gen_mutants.out`: STAGE == REAL (the staged real run is byte-equal to the generator in place), then KILLED 26 of 26.
It was not so on the first run on these inputs (`gen_mutants-BEFORE-FIX-a7a90f26f60a.out`: 25 of 26, G9 SURVIVED). Two causes: the stage
copied two receipt dirs BY NAME, all that existed when it was written, so after the CHAIN-END harvest its "real" run was not the real
run; and on this population no cell is counted without reach, so G9 bound no real cell. The stage now discovers by the generator's own
regex and G glob and refuses (BROKEN-STAGE, rc 3) unless its real run equals the generator in place; G9 takes G7's plant (a phase 1 that
did not land, its phase 2 scored). Backward red: the old named list put back → BROKEN-STAGE rc 3 (`gen_mutants-MUT-typed-list.out`).

## LIMITS
TESTS / REGRESSIONS / CLAUSE are the score receipt's words. The table prints arm beside arm and claims no difference between them; nothing
here compares Neon with any other model (AMENDMENT-O109 §N8).
