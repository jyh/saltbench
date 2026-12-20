#!/bin/bash
# ncnluby-harvest-run.sh — gemini 2026-12-01: run the Luby harvest detached; rc to a marker written LAST.
cd "$HOME/.fleet/executors/gemini.runs/ncn-o109-2026-11-30" || exit 9
echo "START $(date -u +%FT%TZ) ncn-harvest.sh sha256/16 $(shasum -a 256 ncn-harvest.sh | cut -c1-16)" > ncnluby-harvest.out
bash ncn-harvest.sh NCN-luby.tsv Luby ncnluby-harvest 5 >> ncnluby-harvest.out 2>&1
rc=$?
echo "END $(date -u +%FT%TZ) rc=$rc" >> ncnluby-harvest.out
echo "rc=$rc $(date -u +%FT%TZ)" > ncnluby-harvest.rc
