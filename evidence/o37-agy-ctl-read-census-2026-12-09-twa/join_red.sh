#!/bin/bash
# join_red.sh (bench r308): drive twa_join.py's refusals on a scratch repo built from origin/main's two input files.
set -u
SB=~/projects/claude/saltbench; H=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d "$H/joinred.XXXX")
mk() { # $1 label, $2 sed on cells.tsv, $3 sed on census
  local d="$T/$1"; mkdir -p "$d/evidence/blockTWA-result-2026-11-28" "$d/harness/systems-v3"
  if [ "${2#AWK-OF-RECORD=}" != "$2" ]; then # row 2's of_record set to the text after '=' (r309: a VOID arm beside the empty one)
    git -C "$SB" show origin/main:evidence/blockTWA-result-2026-11-28/cells.tsv | awk -F'\t' -v OFS='\t' -v val="${2#AWK-OF-RECORD=}" 'NR==1{for(i=1;i<=NF;i++) h[i]=$i} NR==2{for(i=1;i<=NF;i++) if(h[i]=="of_record") $i=val} 1' > "$d/evidence/blockTWA-result-2026-11-28/cells.tsv"
  else
    git -C "$SB" show origin/main:evidence/blockTWA-result-2026-11-28/cells.tsv | sed -e "$2" > "$d/evidence/blockTWA-result-2026-11-28/cells.tsv"
  fi
  git -C "$SB" show origin/main:harness/systems-v3/CENSUS-full-matrix-2026-09-14.md | sed -e "$3" > "$d/harness/systems-v3/CENSUS-full-matrix-2026-09-14.md"
  git -C "$d" init -q && git -C "$d" add -A && git -C "$d" -c user.name=t -c user.email=t@t commit -qm t
  cp "$H/twa_join.py" "$d/twa_join.py"
  out=$(python3 -I "$d/twa_join.py" "$d" HEAD 2>&1); rc=$?
  printf '%-12s rc=%s %s\n' "$1" "$rc" "$(printf '%s' "$out" | head -1)"
}
mk control   's/^//'       's/^//'
mk droprow   '$d'          's/^//'
mk duprow    '3p'          's/^//'
mk dupcensus 's/^//'           '/^block TWA: .*cells of record 24/p'
mk badroot   '2s/cells-twa-/cells-twx-/' 's/^//'
mk emptyrec  'AWK-OF-RECORD=' 's/^//'
mk voidrec   'AWK-OF-RECORD=VOID (served x)' 's/^//'
mk unreadrec 'AWK-OF-RECORD=UNREAD (served model)' 's/^//'
