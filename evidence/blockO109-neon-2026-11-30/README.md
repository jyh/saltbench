# O109 Neon arm: the price receipts

Registration: `harness/systems-v3/AMENDMENT-O109-neon-arm-agy-2026-11-30.md`, §N5.

- `neon_price.py` prints the arm's price in cell wall from the argon column of record on the same problem and arm, reading
  `evidence/blockNCA-WCA-result-2026-11-24/cells.tsv` at a named ref with `git show` (never the working tree). No Neon wall has been
  measured; the figure is argon's.
- `neon_price.out` is its output at saltbench `42e731c6f60e`:
  `python3 -I neon_price.py --saltbench <clone> --ref 42e731c6f60e`. A second run at the same ref compared EQUAL with `cmp`.
- `neon_price_selftest.out` is `neon_price.py --selftest`: 5 of 5 arms. Five one-line code mutants were each run against it and each
  failed it: UNREAD read as 0 (arm 2), mean for median (arm 1, whose fixture is asymmetric for that reason), the both-walls guard removed
  (a traceback, not a named arm), the no-argon-row refusal removed (arm 3), the discard count removed (arm 5).
