#!/bin/bash
# pause_slice_check_mutants.sh (v2, r257): one mutant per GUARD of pause_slice_check.sh v2, each on a fresh scratch copy of
# the inputs. Each must exit 1 AND print ITS OWN guard's FAIL text (a match on the closing VERDICT alone does not count:
# kent's read of #503, MED 7). One mutant edits the CHECKER (the red-control branch); every other edits one input.
# usage: bash pause_slice_check_mutants.sh <pause_slice_check.sh> <runs-dir> <scratch-dir>
set -u
CHK="$1"; SRC="$2"; W="$3"; mkdir -p "$W"
k=0; s=0
mk() {  # a fresh copy of the three input dirs into $W/r
  [ -d "${W:?}/r" ] && rm -rf "${W:?}/r"; mkdir -p "$W/r"
  cp -R "$SRC/ncn-o109-2026-11-30" "$SRC/ncnblk-chain" "$SRC/ncnblkb-chain" "$W/r/"
}
run() {  # name, the guard's own FAIL text (fixed string), [checker]
  out=$(bash "${3:-$CHK}" "$W/r" 2>&1); rc=$?
  if [ "$rc" = 1 ] && printf '%s\n' "$out" | command grep -qF -- "$2"; then echo "MUTANT $1: KILLED (rc 1, '$2')"; k=$((k+1))
  else echo "MUTANT $1: SURVIVED (rc $rc)"; s=$((s+1)); printf '%s\n' "$out" | command grep -E 'FAIL|VERDICT' | sed 's/^/    /'; fi
}
P="$W/r/ncnblk-chain/PAUSE-REBOOT.txt"; CE="$W/r/ncnblk-chain/CHAIN-END"; MAN="$W/r/ncn-o109-2026-11-30"
LA="$W/r/ncnblk-chain/chain.log"; LB="$W/r/ncnblkb-chain/chain.log"
mk; bash "$CHK" "$W/r" >/dev/null 2>&1; echo "BASELINE on the copy: rc $? (must be 0)"
# C1
mk; sed -i '' 's/^rc=30 /rc=31 /' "$CE";                                   run "C1 rc=31"                 "C1 FAIL: CHAIN-END is not rc=30"
mk; sed -i '' 's/STOPPED before cell 11/STOPPED before cell 12/' "$CE";    run "C1 before cell 12"        "C1 FAIL: CHAIN-END does not read STOPPED before cell 11"
mk; sed -i '' 's/fired=10 /fired=11 /' "$CE";                              run "C1 fired=11"              "C1 FAIL: CHAIN-END does not read fired=10"
mk; sed -i '' 's/expected=31/expected=32/' "$CE";                          run "C1 expected=32"           "C1 FAIL: CHAIN-END does not read expected=31"
# C2
mk; sed -i '' '2s/plain/salt-diet/' "$MAN/NCN-block-c11on.tsv";            run "C2 arm swapped in row 1"  "C2 FAIL: the relaunch manifest is not the byte-equal slice"
mk; sed -i '' '2d' "$MAN/NCN-block-c11on.tsv"   # the relaunch manifest becomes header + lines 13-32: the red control's own bytes
                                                                           run "C2 slice = red control"   "C2 FAIL: RED CONTROL"
mk; printf 'extra\trow\n' >> "$MAN/NCN-block-c11on.tsv";                   run "C2 extra row"             "C2 FAIL: relaunch manifest data rows 22"
mk; sed -i '' '$d' "$MAN/NCN-block-c11on.MAP.tsv";                         run "C2 MAP short"             "C2 FAIL: MAP rows 20"
mk; sed -i '' '$s/cells-wcn-ntt-neon-salt-r1/cells-wcn-ntt-neon-plain-r1/' "$MAN/NCN-block-c11on.MAP.tsv"
                                                                           run "C2 last MAP row not T-WCN" "C2 FAIL: the last MAP row is not"
# the red-control BRANCH in the checker: the red file is built as the slice itself, so it cannot differ
sed 's/sed -n '"'"'13,32p'"'"' "$M\/NCN-block.tsv"; } > "$tmp\/red"/sed -n '"'"'12,32p'"'"' "$M\/NCN-block.tsv"; } > "$tmp\/red"/' "$CHK" > "$W/chk-red.sh"
if cmp -s "$CHK" "$W/chk-red.sh"; then echo "MUTANT C2 red-control branch: NOT APPLIED"; s=$((s+1)); else mk; run "C2 red-control branch (checker)" "C2 FAIL: RED CONTROL" "$W/chk-red.sh"; fi
# C3
mk; sed -i '' '/ncn-chain START/s/model gemini-4-neon-high/model gemini-4-neon-low/' "$LB"; run "C3 model moved"   "C3 FAIL: model differs or absent"
mk; sed -i '' '/ncn-chain START/s/(4e76cc3a2c68/(4e76cc3a2c69/' "$LB";      run "C3 export sha moved"      "C3 FAIL: export differs or absent"
mk; sed -i '' '/ncn-chain START/s/pin 1.5.11/pin 1.5.12/' "$LB";           run "C3 pin moved"             "C3 FAIL: pin differs or absent"
mk; sed -i '' '/ncn-chain START/s/persist 600s/persist 300s/' "$LB";       run "C3 persist moved"         "C3 FAIL: persist differs or absent"
mk; sed -i '' '/ncn-chain START/s/probe_end stop/probe_end none/' "$LB";   run "C3 probe_end moved"       "C3 FAIL: probe_end differs or absent"
mk; sed -i '' '/ncn-chain START/s/ (21 cell(s))/ (21 cell(s)) EXTRA/' "$LB"; run "C3 extra START token"   "C3 FAIL: START lines differ beyond stamp and manifest"
mk; sed -i '' 's/supervisor blob 53de50b64006/supervisor blob 53de50b64007/' "$LB"; run "C3 supervisor blob" "C3 FAIL: supervisor blob differs"
mk; sed -i '' '/ncn-chain START/d' "$LA" "$LB";                            run "C3 START absent in both"  "C3 FAIL: a START line is absent"
# C4
mk; sed -i '' 's/^gap_seconds	9129/gap_seconds	9128/' "$P";               run "C4 gap off by one"        "seconds '9128' do not agree"
mk; sed -i '' 's/^gap_end_ncnblkb_start	2026-12-02T00:12:00Z/gap_end_ncnblkb_start	2026-12-02T00:12:01Z/; s/^gap_seconds	9129/gap_seconds	9130/' "$P"
                                                                           run "C4 end not START (sum kept true)"   "C4 FAIL: gap end"
mk; sed -i '' 's/^gap_start_chain_end	2026-12-01T21:39:51Z/gap_start_chain_end	2026-12-01T21:39:50Z/; s/^gap_seconds	9129/gap_seconds	9130/' "$P"
                                                                           run "C4 start not CHAIN-END (sum kept true)" "C4 FAIL: gap start '2026-12-01T21:39:50Z' != CHAIN-END"
for key in sw_vers_before sw_vers_after kern_boottime_before kern_boottime_after; do
  mk; sed -i '' "/^$key	/d" "$P";                                        run "C4 no $key row"           "C4 FAIL: record has no $key row"
done
mk; sed -i '' 's/^sw_vers_after	ProductVersion:		27.2.1/sw_vers_after	ProductVersion:		27.2/; s/^sw_vers_after	BuildVersion:		26B131/sw_vers_after	BuildVersion:		26B123/' "$P"
                                                                           run "C4 OS unchanged"          "C4 FAIL: the OS readings are absent or EQUAL"
mk; sed -i '' 's/^kern_boottime_after	{ sec = 1796169583,/kern_boottime_after	{ sec = 1793322231,/' "$P"
                                                                           run "C4 no boot in the gap"    "C4 FAIL: the boot after"
mk; sed -i '' 's/^kern_boottime_before	{ sec = 1793322231,/kern_boottime_before	{ sec = 1796169583,/' "$P"
                                                                           run "C4 boot before not before" "C4 FAIL: the boot before"
mk; rm "${W:?}/r/ncnblkb-chain/chain.log";                                 run "input absent"             "ABSENT"
[ -d "${W:?}/r" ] && rm -rf "${W:?}/r"; [ -f "$W/chk-red.sh" ] && rm -f "${W:?}/chk-red.sh"
echo "# check under test: pause_slice_check.sh sha256/16 $(shasum -a 256 "$CHK" | cut -c1-16)"
echo "MUTANTS: $((k+s)) · KILLED $k, each by its own guard's FAIL text · SURVIVED or NOT APPLIED $s"
[ "$s" = 0 ]
