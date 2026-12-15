#!/bin/bash
# find_listing.sh (bench r309, row 229): ON THE RUN BOX, read-only. Which transcripts hold a root-shaped name right after a JSON
# escaped newline (the shape r308's raw pass missed, systems' row-506 LOW 1)? Candidates for a REAL listing control.
set -u
O=$(cd "$(dirname "$0")" && pwd); cd "$HOME" || exit 9
echo "START $(date -u +%FT%TZ)"
: > "$O/transcripts.txt"
for r in cells-* EVIDENCE-* PRESERVED-*; do
  [ -d "$r" ] || continue
  /usr/bin/find "$r" -name transcript_full.jsonl -type f >> "$O/transcripts.txt" 2>/dev/null
done
echo "TRANSCRIPTS $(wc -l < "$O/transcripts.txt")"
: > "$O/hits.txt"
while IFS= read -r f; do
  n=$(LC_ALL=C /usr/bin/grep -c -F -e '\ncells-' -e '\nEVIDENCE-' -e '\nPRESERVED-' "$f")
  [ "$n" -gt 0 ] && printf '%s\t%s\n' "$n" "$f" >> "$O/hits.txt"
done < "$O/transcripts.txt"
echo "FILES-WITH-SHAPE $(wc -l < "$O/hits.txt")"
echo "END $(date -u +%FT%TZ)"
