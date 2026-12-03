#!/bin/bash
# pause_slice_check.sh (v2, r257): the lead's read of the driver box's reboot pause (AMENDMENT-O109 ADDENDUM 4). Read-only.
# usage: bash pause_slice_check.sh <runs-dir>
#   <runs-dir> holds the manifest dir ncn-o109-2026-11-30/ and the two chain dirs ncnblk-chain/ and ncnblkb-chain/.
# It prints basenames, sha256/16 and verdicts only, never a path. Exit 0 iff every check reads as registered
# and the red control fails; any other outcome exits 1. EVERY GUARD PRINTS ITS OWN FAIL LINE (kent's read of #503, MED 7).
# Checks (the lead's CONCUR @119,088,187, conditions 1-3; the record of condition 4):
#   C1  the stopped chain ended rc=30, STOPPED before cell 11, fired 10 of 31 (so no cell 11 straddles the pause)
#   C2  the relaunch manifest is BYTE-EQUAL to the block manifest's header line + lines 12-32 (block cells 11-31),
#       with a RED CONTROL (line 12 dropped) that must DIFFER; 21 data rows, 21 MAP rows, the last MAP row is T-WCN
#   C3  the two chains' START lines agree on model, export, pin, persist and probe_end, and are equal once stamp and
#       manifest are removed; both chains log the same supervisor blob
#   C4  the pause record: start, end and gap agree; start = the stopped chain's CHAIN-END stamp; end = the relaunch START;
#       the OS readings exist before and after AND DIFFER; the boot after falls INSIDE the gap; the boot before precedes it
# v1 (seat r256) judged two guards only by the closing VERDICT and asserted no OS change: a record with the same OS before
# and after passed. v2 closes both.
set -u
R="${1:?usage: pause_slice_check.sh <runs-dir>}"
M="$R/ncn-o109-2026-11-30"; A="$R/ncnblk-chain"; B="$R/ncnblkb-chain"
fail=0
F() { echo "$1 FAIL: $2"; fail=1; }
h16() { shasum -a 256 "$1" | cut -c1-16; }
echo "READ AT $(date -u +%Y-%m-%dT%H:%M:%SZ) (the relaunch chain's chain.log grows while its chain runs; its INPUT hash is of the file read)"
for f in "$M/NCN-block.tsv" "$M/NCN-block-c11on.tsv" "$M/NCN-block-c11on.MAP.tsv" "$A/CHAIN-END" "$A/chain.log" "$A/PAUSE-REBOOT.txt" "$B/chain.log"; do
  if [ -f "$f" ]; then printf 'INPUT %s/%s %s\n' "$(basename "$(dirname "$f")")" "$(basename "$f")" "$(h16 "$f")"
  else printf 'INPUT %s ABSENT\n' "$(basename "$f")"; fail=1; fi
done
# C1: each clause its own guard
ce=$(cat "$A/CHAIN-END")
case "$ce" in rc=30\ *) echo "C1 PASS: CHAIN-END rc=30";; *) F C1 "CHAIN-END is not rc=30";; esac
case "$ce" in *\ STOPPED\ before\ cell\ 11\ *) echo "C1 PASS: STOPPED before cell 11";; *) F C1 "CHAIN-END does not read STOPPED before cell 11";; esac
case "$ce" in *\ fired=10\ *) echo "C1 PASS: fired=10";; *) F C1 "CHAIN-END does not read fired=10";; esac
case "$ce" in *\ expected=31*) echo "C1 PASS: expected=31";; *) F C1 "CHAIN-END does not read expected=31";; esac
# C2
tmp=$(mktemp -d "${TMPDIR:-/tmp}/pausechk.XXXXXX")
{ sed -n '1p' "$M/NCN-block.tsv"; sed -n '12,32p' "$M/NCN-block.tsv"; } > "$tmp/slice"
{ sed -n '1p' "$M/NCN-block.tsv"; sed -n '13,32p' "$M/NCN-block.tsv"; } > "$tmp/red"
if cmp -s "$tmp/slice" "$M/NCN-block-c11on.tsv"; then echo "C2 PASS: NCN-block-c11on.tsv == NCN-block.tsv line 1 + lines 12-32 (cmp rc 0)"
else F C2 "the relaunch manifest is not the byte-equal slice"; fi
if cmp -s "$tmp/red" "$M/NCN-block-c11on.tsv"; then F C2 "RED CONTROL: line 12 dropped still compares equal (the check cannot fail)"
else echo "C2 RED-CONTROL PASS: line 12 dropped compares UNEQUAL (cmp rc 1)"; fi
nb=$(($(wc -l < "$M/NCN-block-c11on.tsv") - 1)); nm=$(command grep -c '^ncnblkb-c' "$M/NCN-block-c11on.MAP.tsv")
if [ "$nb" = 21 ]; then echo "C2 PASS: relaunch manifest data rows 21"; else F C2 "relaunch manifest data rows $nb, registered 21"; fi
if [ "$nm" = 21 ]; then echo "C2 PASS: MAP rows 21"; else F C2 "MAP rows $nm, registered 21"; fi
last=$(tail -1 "$M/NCN-block-c11on.MAP.tsv" | cut -f1-3)
if [ "$last" = "$(printf 'ncnblkb-c21\tblock cell 31\tcells-wcn-ntt-neon-salt-r1')" ]; then echo "C2 PASS: the last MAP row is T-WCN: $last"
else F C2 "the last MAP row is not ncnblkb-c21 / block cell 31 / cells-wcn-ntt-neon-salt-r1: $last"; fi
# C3: field by field, then the whole line
la=$(command grep -m1 ' ncn-chain START ' "$A/chain.log"); lb=$(command grep -m1 ' ncn-chain START ' "$B/chain.log")
[ -n "$la" ] && [ -n "$lb" ] || F C3 "a START line is absent (stopped: ${la:+present}${la:-ABSENT} · relaunch: ${lb:+present}${lb:-ABSENT})"
fld() { printf '%s' "$1" | command grep -oE "$2"; }
for k in 'model [^ ]+' 'export [^(]+\([0-9a-f]{40}\)' 'pin [^ ]+' 'persist [^ ]+' 'probe_end [^ ]+'; do
  va=$(fld "$la" "$k"); vb=$(fld "$lb" "$k"); name=${k%% *}
  if [ -n "$va" ] && [ "$va" = "$vb" ]; then echo "C3 PASS: $name equal"; else F C3 "$name differs or absent"; fi
done
sa=$(printf '%s' "$la" | sed -E 's/^[^ ]+ //; s/manifest [^ ]+ \([0-9]+ cell\(s\)\) //'); sb=$(printf '%s' "$lb" | sed -E 's/^[^ ]+ //; s/manifest [^ ]+ \([0-9]+ cell\(s\)\) //')
if [ -n "$sa" ] && [ "$sa" = "$sb" ]; then echo "C3 PASS: the two START lines are equal after stamp and manifest are removed"
else F C3 "START lines differ beyond stamp and manifest"; fi
echo "C3 the common START: $(printf '%s' "$sa" | sed -E 's#export [^ ]*-([0-9a-f]{8}) #export <THE RELEASE EXPORT>-\1 #')"
ba=$(command grep -m1 -o 'supervisor blob [0-9a-f]*' "$A/chain.log"); bb=$(command grep -m1 -o 'supervisor blob [0-9a-f]*' "$B/chain.log")
if [ -n "$ba" ] && [ "$ba" = "$bb" ]; then echo "C3 PASS: both chains log $ba"; else F C3 "supervisor blob differs or absent ($ba | $bb)"; fi
# C4
rec() { awk -F'\t' -v k="$1" '$1==k{print $2; exit}' "$A/PAUSE-REBOOT.txt"; }
gs=$(rec gap_start_chain_end); ge=$(rec gap_end_ncnblkb_start); gn=$(rec gap_seconds)
st=$(printf '%s' "$lb" | cut -d' ' -f1)
es=$(date -j -u -f '%Y-%m-%dT%H:%M:%SZ' "$gs" +%s 2>&1) || es=; ee=$(date -j -u -f '%Y-%m-%dT%H:%M:%SZ' "$ge" +%s 2>&1) || ee=
if [ -n "$es" ] && [ -n "$ee" ] && [ "$((ee - es))" = "$gn" ]; then echo "C4 PASS: gap $gs to $ge = $((ee - es)) s, the record says $gn"
else F C4 "gap start '$gs' end '$ge' seconds '$gn' do not agree"; fi
if [ -n "$ge" ] && [ "$ge" = "$st" ]; then echo "C4 PASS: the gap's end equals the relaunch chain's START stamp ($st)"; else F C4 "gap end '$ge' != relaunch START '$st'"; fi
ced=$(printf '%s' "$ce" | cut -d' ' -f2)
if [ -n "$gs" ] && [ "$gs" = "$ced" ]; then echo "C4 PASS: the gap's start equals the stopped chain's CHAIN-END stamp ($ced)"; else F C4 "gap start '$gs' != CHAIN-END '$ced'"; fi
for k in sw_vers_before sw_vers_after kern_boottime_before kern_boottime_after; do
  n=$(awk -F'\t' -v k="$k" '$1==k' "$A/PAUSE-REBOOT.txt" | wc -l | tr -d ' ')
  if [ "$n" -ge 1 ]; then echo "C4 PASS: record rows $k: $n"; else F C4 "record has no $k row"; fi
done
ver() { awk -F'\t' -v k="$1" '$1==k{v=$2; for(i=3;i<=NF;i++) if($i!="") v=v " " $i; print v}' "$A/PAUSE-REBOOT.txt" | command grep -E 'ProductVersion|BuildVersion' | tr -s ' ' | tr '\n' ' '; }
vb=$(ver sw_vers_before); va=$(ver sw_vers_after)
echo "C4   sw_vers_before: $vb"; echo "C4   sw_vers_after:  $va"
if [ -n "$vb" ] && [ -n "$va" ] && [ "$vb" != "$va" ]; then echo "C4 PASS: the OS changed across the pause"; else F C4 "the OS readings are absent or EQUAL before and after (no update is shown)"; fi
bt() { rec "$1" | sed -nE 's/^\{ sec = ([0-9]+),.*/\1/p'; }
b0=$(bt kern_boottime_before); b1=$(bt kern_boottime_after)
if [ -n "$b1" ] && [ -n "$es" ] && [ -n "$ee" ] && [ "$b1" -gt "$es" ] && [ "$b1" -lt "$ee" ]; then echo "C4 PASS: the boot after ($b1) falls inside the gap"
else F C4 "the boot after '$b1' is not inside the gap ($es, $ee)"; fi
if [ -n "$b0" ] && [ -n "$es" ] && [ "$b0" -lt "$es" ]; then echo "C4 PASS: the boot before ($b0) precedes the gap"; else F C4 "the boot before '$b0' does not precede the gap start ($es)"; fi
rm -f "$tmp/slice" "$tmp/red"; rmdir "$tmp"
if [ "$fail" = 0 ]; then echo "VERDICT PASS (C1-C4, red control fails)"; exit 0; else echo "VERDICT FAIL"; exit 1; fi
