#!/bin/bash
# twa_events.sh MANIFEST_DIR [CELLS_HOME] — block TWA, read-only, zero spend: per population cell, the agy client's AGY_ERROR lines in
# ctl/agy-stderr-1.txt, each CLASSIFIED BY ITS OWN `reason` FIELD. A timeout EVENT is a line whose reason names a timeout (print_timeout,
# and any other *timeout*); every other reason is printed by name with its count and is never a truncation. Beside them, the
# `[agy] print timeout` lines (the form the scorer and wa_facts.py count) and each distinct short_error wording, so an instrument that
# keys on one wording can be read against the event itself (twanfs101, 2026-11-28: a print_timeout the scorer read as TRUNCATED 0).
# Prints events.tsv on stdout:
#   id root stderr agy_error_lines timeout_events other_reasons print_timeout_lines unparsed wordings
#   stderr = present | UNREAD (no file: a cell not yet fired, or gone). With UNREAD every count is UNREAD, never 0.
set -u
M=${1:?manifest dir}; H=${2:-$HOME}
printf 'id\troot\tstderr\tagy_error_lines\ttimeout_events\tother_reasons\tprint_timeout_lines\tunparsed\twordings\n'
for f in TWA-flash-tripwire.tsv TWA-flash-rest.tsv TWA-argon-tripwire.tsv TWA-argon-rest.tsv; do
  [ -r "$M/$f" ] || { echo "REFUSE: no manifest $M/$f" >&2; exit 3; }
  /usr/bin/grep -v '^#' "$M/$f" | while IFS=$'\t' read -r root prob arm reps prefix rest; do
    [ -n "$root" ] || continue
    k=1; while [ "$k" -le "$reps" ]; do
      id=$(printf '%s%02d' "$prefix" "$k"); k=$((k+1))
      e="$H/$root/$id/ctl/agy-stderr-1.txt"
      if [ ! -r "$e" ]; then printf '%s\t%s\tUNREAD\tUNREAD\tUNREAD\tUNREAD\tUNREAD\tUNREAD\tUNREAD\n' "$id" "$root"; continue; fi
      python3 -I -c '
import json, re, sys
idv, root, path = sys.argv[1:]
n = to = bad = 0; other = {}; words = []
for line in open(path, errors="replace"):
    if not line.startswith("AGY_ERROR"):
        continue
    n += 1
    j = line.find("{")
    try:
        d = json.loads(line[j:]) if j >= 0 else None
    except ValueError:
        d = None
    if not isinstance(d, dict):
        bad += 1
        continue
    r = str(d.get("reason", ""))
    if "timeout" in r:
        to += 1
    else:
        other[r or "NO-REASON"] = other.get(r or "NO-REASON", 0) + 1
    w = re.sub(r"[0-9]+m[0-9]+s", "<t>", str(d.get("short_error", "")))[:70]
    if w not in words:
        words.append(w)
pt = sum(1 for l in open(path, errors="replace") if re.match(r"^\[agy\] print timeout", l))
print("\t".join([idv, root, "present", str(n), str(to), ",".join("%s=%d" % kv for kv in sorted(other.items())) or "-",
                 str(pt), str(bad), " | ".join(words) or "-"]))
' "$id" "$root" "$e"
    done
  done
done
