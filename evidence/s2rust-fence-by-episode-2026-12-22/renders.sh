#!/bin/bash
# renders.sh REPO: S2-Rust's settings as three commits of 2026-09-02 render them for the run's folders; the hash of each, and how many rules it holds for the client's own tools
R=$(cd "${1:?repo}" && pwd) || exit 9; D=$(mktemp -d) || exit 9; [ -d "$D" ] || exit 9; trap 'rm -rf -- "${D:?}"' EXIT
for c in bf730b2f 61ec72b3 917faa1a; do
  mkdir "$D/$c" && git -C "$R" archive "$c" harness | tar -x -C "$D/$c" || exit 9
  (cd "$D/$c/harness/s2rust" && python3 render_settings_verus.py --bench "$HOME/bench-rust" --cfg "$HOME/.claude-bench-rust" > "$D/$c.json") || exit 9
  echo "$c sha256/16 $(shasum -a 256 < "$D/$c.json" | cut -c1-16) $(python3 -c 'import json,sys; print(len((json.load(open(sys.argv[1])).get("permissions") or {}).get("deny") or []))' "$D/$c.json") deny rules"
done
