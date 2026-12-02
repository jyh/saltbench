#!/bin/bash
# One mutant per arm of pause_slice_check.sh, each on a fresh scratch copy of the real inputs. Each must exit 1 and name its arm.
set -u
CHK="$1"; SRC="$2"; W="$3"
mk() {  # fresh copy of the three dirs into $W/r
  [ -d "${W:?}/r" ] && rm -rf "${W:?}/r"; mkdir -p "$W/r"
  cp -R "$SRC/ncn-o109-2026-11-30" "$SRC/ncnblk-chain" "$SRC/ncnblkb-chain" "$W/r/"
}
run() {  # name, expected arm needle
  out=$(bash "$CHK" "$W/r" 2>&1); rc=$?
  if [ "$rc" = 1 ] && printf '%s\n' "$out" | command grep -qF "$2"; then echo "MUTANT $1: KILLED (rc 1, '$2')"
  else echo "MUTANT $1: SURVIVED (rc $rc)"; printf '%s\n' "$out" | command grep -E 'FAIL|VERDICT' | sed 's/^/    /'; fi
}
mk; bash "$CHK" "$W/r" >/dev/null 2>&1; echo "BASELINE on the copy: rc $?"
mk; sed -i '' 's/fired=10 expected=31/fired=11 expected=31/' "$W/r/ncnblk-chain/CHAIN-END"; run "C1 fired=11" "C1 FAIL"
mk; sed -i '' 's/STOPPED before cell 11/STOPPED before cell 12/' "$W/r/ncnblk-chain/CHAIN-END"; run "C1 before cell 12" "C1 FAIL"
mk; printf 'extra\trow\n' >> "$W/r/ncn-o109-2026-11-30/NCN-block-c11on.tsv"; run "C2 extra row" "C2 FAIL"
mk; sed -i '' '2s/plain/salt-diet/' "$W/r/ncn-o109-2026-11-30/NCN-block-c11on.tsv"; run "C2 arm swapped in row 1" "C2 FAIL"
mk; sed -i '' '$d' "$W/r/ncn-o109-2026-11-30/NCN-block-c11on.MAP.tsv"; run "C2 MAP short" "VERDICT FAIL"
mk; sed -i '' '/ncn-chain START/s/pin 1.5.11/pin 1.5.12/' "$W/r/ncnblkb-chain/chain.log"; run "C3 pin moved" "C3 FAIL"
mk; sed -i '' '/ncn-chain START/s/persist 600s/persist 300s/' "$W/r/ncnblkb-chain/chain.log"; run "C3 persist moved" "C3 FAIL"
mk; sed -i '' 's/supervisor blob 53de50b64006/supervisor blob 53de50b64007/' "$W/r/ncnblkb-chain/chain.log"; run "C3 supervisor blob" "C3 FAIL"
mk; sed -i '' 's/^gap_seconds	9129/gap_seconds	9128/' "$W/r/ncnblk-chain/PAUSE-REBOOT.txt"; run "C4 gap off by one" "C4 FAIL"
mk; sed -i '' 's/^gap_end_ncnblkb_start	2026-12-02T00:12:00Z/gap_end_ncnblkb_start	2026-12-02T00:12:01Z/' "$W/r/ncnblk-chain/PAUSE-REBOOT.txt"; run "C4 end not START" "C4 FAIL"
mk; sed -i '' '/^sw_vers_after/d' "$W/r/ncnblk-chain/PAUSE-REBOOT.txt"; run "C4 no AFTER reading" "VERDICT FAIL"
mk; rm "${W:?}/r/ncnblkb-chain/chain.log"; run "input absent" "ABSENT"
mk; sed -i '' 's/^gap_start_chain_end	2026-12-01T21:39:51Z/gap_start_chain_end	2026-12-01T21:39:50Z/; s/^gap_seconds	9129/gap_seconds	9130/' "$W/r/ncnblk-chain/PAUSE-REBOOT.txt"; run "C4 start not CHAIN-END (sum kept true)" "C4 FAIL"
mk; sed -i '' '/ncn-chain START/d' "$W/r/ncnblk-chain/chain.log" "$W/r/ncnblkb-chain/chain.log"; run "C3 START absent in both" "C3 FAIL"
[ -d "${W:?}/r" ] && rm -rf "${W:?}/r"
