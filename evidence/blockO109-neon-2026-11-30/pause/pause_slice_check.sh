#!/bin/bash
# pause_slice_check.sh — the lead's read of the driver box's reboot pause (AMENDMENT-O109 ADDENDUM 4), read-only.
# usage: bash pause_slice_check.sh <runs-dir>
#   <runs-dir> holds the manifest dir ncn-o109-2026-11-30/ and the two chain dirs ncnblk-chain/ and ncnblkb-chain/.
# It prints basenames, sha256/16 and verdicts only, never a path. Exit 0 iff every check reads as registered
# and the red control fails; any other outcome exits 1.
# Checks (the lead's CONCUR conditions 1-3, bus offset 119,088,187):
#   C1  the stopped chain ended STOPPED before cell 11, fired 10 of 31 (so no cell 11 straddles the pause)
#   C2  the relaunch manifest is BYTE-EQUAL to the block manifest's header line + lines 12-32 (block cells 11-31),
#       with a RED CONTROL (line 12 dropped) that must DIFFER
#   C3  the two chains' START lines differ only in stamp and manifest name (model, export, pin, persist, probe_end equal),
#       and both chains log the same supervisor blob
#   C4  the pause record carries a start, an end and a gap in seconds, and the gap equals end - start
set -u
R="${1:?usage: pause_slice_check.sh <runs-dir>}"
M="$R/ncn-o109-2026-11-30"; A="$R/ncnblk-chain"; B="$R/ncnblkb-chain"
fail=0
h16() { shasum -a 256 "$1" | cut -c1-16; }
echo "READ AT $(date -u +%Y-%m-%dT%H:%M:%SZ) (the relaunch chain's chain.log grows while its chain runs; its INPUT hash is of this moment)"
for f in "$M/NCN-block.tsv" "$M/NCN-block-c11on.tsv" "$M/NCN-block-c11on.MAP.tsv" "$A/CHAIN-END" "$A/chain.log" "$A/PAUSE-REBOOT.txt" "$B/chain.log"; do
  if [ -f "$f" ]; then printf 'INPUT %s/%s %s\n' "$(basename "$(dirname "$f")")" "$(basename "$f")" "$(h16 "$f")"
  else printf 'INPUT %s ABSENT\n' "$(basename "$f")"; fail=1; fi
done
# C1
ce=$(cat "$A/CHAIN-END" 2>/dev/null)
case "$ce" in
  rc=30\ *STOPPED\ before\ cell\ 11\ *fired=10\ expected=31*) echo "C1 PASS: CHAIN-END rc=30, STOPPED before cell 11, fired=10 expected=31";;
  *) echo "C1 FAIL: CHAIN-END does not read rc=30 STOPPED before cell 11 fired=10 expected=31"; fail=1;;
esac
# C2
tmp=$(mktemp -d "${TMPDIR:-/tmp}/pausechk.XXXXXX")
{ sed -n '1p' "$M/NCN-block.tsv"; sed -n '12,32p' "$M/NCN-block.tsv"; } > "$tmp/slice"
{ sed -n '1p' "$M/NCN-block.tsv"; sed -n '13,32p' "$M/NCN-block.tsv"; } > "$tmp/red"
if cmp -s "$tmp/slice" "$M/NCN-block-c11on.tsv"; then echo "C2 PASS: NCN-block-c11on.tsv == NCN-block.tsv line 1 + lines 12-32 (cmp rc 0)"
else echo "C2 FAIL: the relaunch manifest is not the byte-equal slice"; fail=1; fi
if cmp -s "$tmp/red" "$M/NCN-block-c11on.tsv"; then echo "C2 RED-CONTROL FAIL: line 12 dropped still compares equal (the check cannot fail)"; fail=1
else echo "C2 RED-CONTROL PASS: line 12 dropped compares UNEQUAL (cmp rc 1)"; fi
nb=$(($(wc -l < "$M/NCN-block-c11on.tsv") - 1)); nm=$(command grep -c '^ncnblkb-c' "$M/NCN-block-c11on.MAP.tsv")
echo "C2 counts: relaunch manifest data rows $nb · MAP rows $nm (registered: 21 and 21)"
[ "$nb" = 21 ] && [ "$nm" = 21 ] || fail=1
last=$(tail -1 "$M/NCN-block-c11on.MAP.tsv" | cut -f1-3)
echo "C2 last MAP row: $last"
# C3
sa=$(command grep -m1 ' ncn-chain START ' "$A/chain.log" | sed -E 's/^[^ ]+ //; s/manifest [^ ]+ \([0-9]+ cell\(s\)\) //')
sb=$(command grep -m1 ' ncn-chain START ' "$B/chain.log" | sed -E 's/^[^ ]+ //; s/manifest [^ ]+ \([0-9]+ cell\(s\)\) //')
if [ -n "$sa" ] && [ "$sa" = "$sb" ]; then echo "C3 PASS: the two START lines are equal after stamp and manifest are removed"
else echo "C3 FAIL: START lines differ beyond stamp and manifest"; fail=1; fi
echo "C3 the common START: $(printf '%s' "$sa" | sed -E 's#export [^ ]*-([0-9a-f]{8}) #export <THE RELEASE EXPORT>-\1 #')"
ba=$(command grep -m1 -o 'supervisor blob [0-9a-f]*' "$A/chain.log"); bb=$(command grep -m1 -o 'supervisor blob [0-9a-f]*' "$B/chain.log")
if [ -n "$ba" ] && [ "$ba" = "$bb" ]; then echo "C3 PASS: both chains log $ba"; else echo "C3 FAIL: supervisor blob differs or absent ($ba | $bb)"; fail=1; fi
# C4
gs=$(awk -F'\t' '$1=="gap_start_chain_end"{print $2}' "$A/PAUSE-REBOOT.txt"); ge=$(awk -F'\t' '$1=="gap_end_ncnblkb_start"{print $2}' "$A/PAUSE-REBOOT.txt")
gn=$(awk -F'\t' '$1=="gap_seconds"{print $2}' "$A/PAUSE-REBOOT.txt")
st=$(command grep -m1 ' ncn-chain START ' "$B/chain.log" | cut -d' ' -f1)
es=$(date -j -u -f '%Y-%m-%dT%H:%M:%SZ' "$gs" +%s 2>/dev/null); ee=$(date -j -u -f '%Y-%m-%dT%H:%M:%SZ' "$ge" +%s 2>/dev/null)
if [ -n "$es" ] && [ -n "$ee" ] && [ "$((ee - es))" = "$gn" ]; then echo "C4 PASS: gap $gs to $ge = $((ee - es)) s, the record says $gn"
else echo "C4 FAIL: gap start '$gs' end '$ge' seconds '$gn' do not agree"; fail=1; fi
if [ "$ge" = "$st" ]; then echo "C4 PASS: the gap's end equals the relaunch chain's START stamp ($st)"; else echo "C4 FAIL: gap end $ge != relaunch START $st"; fail=1; fi
ced=$(printf '%s' "$ce" | cut -d' ' -f2)
if [ "$gs" = "$ced" ]; then echo "C4 PASS: the gap's start equals the stopped chain's CHAIN-END stamp ($ced)"; else echo "C4 FAIL: gap start $gs != CHAIN-END $ced"; fail=1; fi
for k in sw_vers_before sw_vers_after kern_boottime_before kern_boottime_after; do
  n=$(awk -F'\t' -v k="$k" '$1==k' "$A/PAUSE-REBOOT.txt" | wc -l | tr -d ' ')
  echo "C4 record rows $k: $n"; [ "$n" -ge 1 ] || fail=1
done
awk -F'\t' '$1=="sw_vers_before"||$1=="sw_vers_after"{v=$2; for(i=3;i<=NF;i++) if($i!="") v=v " " $i; print "C4   " $1 ": " v}' "$A/PAUSE-REBOOT.txt" | command grep -E 'ProductVersion|BuildVersion'
rm -f "$tmp/slice" "$tmp/red"; rmdir "$tmp"
if [ "$fail" = 0 ]; then echo "VERDICT PASS (C1-C4, red control fails)"; exit 0; else echo "VERDICT FAIL"; exit 1; fi
