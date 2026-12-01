#!/bin/bash
# The §N5 (f) re-cut as run by the lead at the Luby pause (2026-12-01), from the repo root, on the committed inputs:
#   bash evidence/blockO109-neon-2026-11-30/luby/recut.sh  ->  stdout equal to neon_recut.out, byte for byte.
# The ledgers sit in ledgers/<chain>-c<N>/, because neon_recut.py keys each chain by its ledger's directory name (minus -c<N>):
#   one chain for T-NCN (tncn), one for Luby's five (ncnluby), so the gap between the two chains is never counted.
# --pool is c5's clean pair: the weekly pool reset mid-chain (ADDENDUM 3). --now is the instant the lead ran it.
set -eu
L=evidence/blockO109-neon-2026-11-30/luby
python3 -I evidence/blockO109-neon-2026-11-30/recut/neon_recut.py \
  --walls "$L/neon_luby_walls.tsv" \
  --ledgers "$L/ledgers/tncn-c1/ledger.tsv" "$L/ledgers/ncnluby-c1/ledger.tsv" "$L/ledgers/ncnluby-c2/ledger.tsv" \
            "$L/ledgers/ncnluby-c3/ledger.tsv" "$L/ledgers/ncnluby-c4/ledger.tsv" "$L/ledgers/ncnluby-c5/ledger.tsv" \
  --price evidence/blockO109-neon-2026-11-30/neon_price.out \
  --pool 100 99 2026-12-08T06:11:11Z 1 --now 2026-12-01T08:38:47Z --remaining 42
