#!/bin/bash
# catcause.sh (run box, read-only): what changed between 2026-10-06 and 2026-10-17 for `cat` in a Claude cell: the OS, or the cells' fence
sw_vers; echo "--- OS installs"; system_profiler SPInstallHistoryDataType 2>/dev/null | awk '/^    [^ ].*:$/{n=$0} /Version:/{v=$0} /Install Date:/{print $0 " |" n v}' | grep -i -E 'macOS|command line' | tail -8
echo "--- /bin/cat"; ls -lT /bin/cat; shasum -a 256 /bin/cat | cut -c1-16
echo "--- fences: root, cell, does denyRead / denyWrite name the shared tmp"
for r in cells-clb-no-luby-plain cells-clb-ao-crc32-lean-aeneas cells-clb-x86p-o60-plain cells-clb-x86v-o60-plain cells-clb-fh-crc32-plain cells-clb-fx-lzw-plain cells-clb-zo-lzw-lean-aeneas cells-clb-nco-luby-plain cells-clb-o9p-t4-o90; do
  for c in "$HOME/$r"/*/; do f=$(ls "$c"ctl/fence*.json 2>/dev/null | head -1); [ -n "$f" ] || continue
    python3 -I - "$f" "$r" "$(basename "$c")" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1])); fs = d.get("sandbox", {}).get("filesystem", {})
t = lambda k: sorted(x for x in fs.get(k, []) if "tmp" in x.split("/")[1:3] or x in ("/tmp", "/private/tmp"))
print(sys.argv[2], sys.argv[3], "denyRead", t("denyRead"), "denyWrite", t("denyWrite"), "allowRead", [x for x in fs.get("allowRead", []) if "tmp" in x][:3], "n", len(fs.get("denyRead", [])))
EOF
    break; done; done
echo "--- launch env of one cell on each side"
for r in cells-clb-x86p-o60-plain cells-clb-fh-crc32-plain; do c=$(ls -d "$HOME/$r"/*/ | head -1); grep -h -o -E 'CLAUDE_CODE_TMPDIR|TMPDIR=[^ ]*|export [0-9a-f]{8,}' -r "$c"ctl/launch*.log 2>/dev/null | sort | uniq -c | head -5; ls "$c"ctl | head -40 | tr '\n' ' '; echo; done
