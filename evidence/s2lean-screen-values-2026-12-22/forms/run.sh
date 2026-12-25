#!/bin/bash
# run.sh PROJECT JOBS: each r*.lean here on the project's Lean, in its own process; the lines its own code printed
D=$(cd "$(dirname "$0")" && pwd); cd "${1:?}" || exit 9; L=$(lake env which lean) || exit 9; export D L LEAN_PATH="$(lake env printenv LEAN_PATH)"; cd "$D" || exit 9; "$L" --version
one() { ( ulimit -t 120 -f 200000; exec "$L" "$1" ) > "$1.log" 2>&1; r=$?; printf '%-36s rc %s RAN %s  %s\n' "${1%.lean}" $r "$(grep -c RAN "$1.log")" "$(grep -m1 -E 'error|axioms' "$1.log" | cut -c1-170)"; }
export -f one; ls r*.lean | xargs -P "${2:-8}" -I{} bash -c 'one {}' | sort
