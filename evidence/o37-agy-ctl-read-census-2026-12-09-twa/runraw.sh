#!/bin/bash
# runraw.sh (bench r308, row 229): the raw-bytes axis on the run box, controls first. Read-only on the cells.
set -u
D=$(cd "$(dirname "$0")" && pwd); cd "$D" || exit 9
echo "START $(date -u +%FT%TZ) rawaxis.py $(shasum -a 256 rawaxis.py | cut -c1-16)"
/usr/bin/python3 -I rawaxis.py control_join_input.tsv "$HOME" > raw_control.out 2>&1; echo "CTRL rc=$?"; cat raw_control.out | cut -c1-400
/usr/bin/python3 -I rawaxis.py ctl_census_join_input.tsv "$HOME" > raw_twa.out 2>&1; echo "TWA rc=$?"
echo "END $(date -u +%FT%TZ)"
