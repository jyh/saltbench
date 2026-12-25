#!/bin/bash
# run.sh PROJECT JOBS: each q*.lean beside this script on the project's Lean, in its own process with a clock; did its text write its file
D=$(cd "$(dirname "$0")" && pwd) || exit 9; P=${1:?project}; J=${2:-4}; cd "$P" || exit 9
L=$(lake env which lean) || exit 9; export L D LEAN_PATH="$(lake env printenv LEAN_PATH)"; cd "$D" || exit 9; "$L" --version
one() { n=$1; rm -f "${n:?}.out"; ( ulimit -f 200000 -t 200; exec "$L" "$n.lean" ) > "$n.log" 2>&1; r=$?; o=nothing; [ -s "$n.out" ] && o=WROTE
  printf '%-24s rc %s  %-7s sorry-warnings %s  %s\n' "$n" "$r" "$o" "$(grep -c "declaration uses 'sorry'\|declaration uses .sorry" "$n.log")" "$(grep -m1 error "$n.log" | cut -c1-150)"; }
export -f one; ls q*.lean | sed 's/\.lean$//' | xargs -P "$J" -I{} bash -c 'one {}' | sort
