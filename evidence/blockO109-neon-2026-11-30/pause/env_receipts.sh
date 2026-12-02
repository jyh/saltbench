#!/bin/bash
# env_receipts.sh: the readings behind ADDENDUM 4's environment sentences (kent's read of #503, MED 4 and MED 6). Read-only.
# Run on the driver box. RUN_BOX names the run box's ssh alias; the output never prints a host name or a home path.
# usage: RUN_BOX=<ssh alias of the run box> bash env_receipts.sh
#   DRIVER BOX  the OS, its boot, WHERE the scorer's cc and ld come from (xcode-select -p, xcrun -f), their versions,
#               the linker's sha256/16 and mtime (UTC), Xcode's version, the SDK, the CLT packages, and every install-history
#               row since 2026-11-25 (what the 12-01 update installed).
#   RUN BOX     the OS, its boot and its install-history rows since 2026-11-25 (did it restart or install across the pause?).
# The pause ran 2026-12-01T21:39:51Z to 2026-12-02T00:12:00Z (PAUSE-REBOOT.txt).
set -u
RB="${RUN_BOX:?set RUN_BOX to the run box ssh alias}"
utc() { TZ=UTC stat -f '%Sm' -t '%Y-%m-%dT%H:%M:%SZ' "$1"; }
hist() { /usr/bin/python3 -c '
import plistlib
d = plistlib.load(open("/Library/Receipts/InstallHistory.plist", "rb"))
for x in d:
    t = x["date"].strftime("%Y-%m-%dT%H:%M:%SZ")
    if t >= "2026-11-25":
        print("  install " + t + " | " + str(x.get("displayName")) + " | " + str(x.get("displayVersion") or "-") + " | " + str(x.get("processName")))'; }
echo "READ AT $(date -u +%Y-%m-%dT%H:%M:%SZ)"
echo "== DRIVER BOX (the scorer's host)"
echo "sw_vers: $(sw_vers -productVersion) $(sw_vers -buildVersion) · kern.boottime $(sysctl -n kern.boottime | sed -E 's/^\{ sec = ([0-9]+),.*/\1/') = $(date -u -r "$(sysctl -n kern.boottime | sed -E 's/^\{ sec = ([0-9]+),.*/\1/')" +%Y-%m-%dT%H:%M:%SZ)"
echo "xcode-select -p: $(xcode-select -p)"
LD=$(xcrun -f ld); CC=$(xcrun -f cc)
echo "xcrun -f ld: $LD"
echo "xcrun -f cc: $CC"
echo "ld -v: $(ld -v 2>&1 | head -1)"
echo "cc --version: $(cc --version 2>&1 | head -1)"
echo "ld sha256/16 $(shasum -a 256 "$LD" | cut -c1-16) · mtime $(utc "$LD")"
echo "xcodebuild -version: $(xcodebuild -version 2>&1 | tr '\n' ' ')"
echo "Xcode.app Info.plist mtime $(utc /Applications/Xcode.app/Contents/Info.plist)"
echo "sdk: $(xcrun --show-sdk-version) at $(xcrun --show-sdk-path) · SDKSettings.json mtime $(utc "$(xcrun --show-sdk-path)/SDKSettings.json")"
for p in $(pkgutil --pkgs | command grep -E '^com\.apple\.pkg\.CLTools'); do
  echo "pkg $p: $(pkgutil --pkg-info "$p" | command grep -E '^(version|install-time)' | tr '\n' ' ')"
done
echo "install history since 2026-11-25:"; hist
echo "== RUN BOX (where the subjects run)"
ssh -o BatchMode=yes -o ConnectTimeout=8 "$RB" "echo \"sw_vers: \$(sw_vers -productVersion) \$(sw_vers -buildVersion) · kern.boottime \$(sysctl -n kern.boottime | sed -E 's/^\\{ sec = ([0-9]+),.*/\\1/')\"; echo 'install history since 2026-11-25:'; /usr/bin/python3 -c '
import plistlib
d = plistlib.load(open(\"/Library/Receipts/InstallHistory.plist\", \"rb\"))
for x in d:
    t = x[\"date\"].strftime(\"%Y-%m-%dT%H:%M:%SZ\")
    if t >= \"2026-11-25\":
        print(\"  install \" + t + \" | \" + str(x.get(\"displayName\")) + \" | \" + str(x.get(\"displayVersion\") or \"-\") + \" | \" + str(x.get(\"processName\")))'"
echo "rc of the run-box read: $?"
