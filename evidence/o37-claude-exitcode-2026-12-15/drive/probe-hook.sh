#!/bin/bash -p
# r315 probe: a PreToolUse hook with OUR hooks' first line. It writes what it can see of its own start (its argv and its parents' as ps
# shows them, its shell flags, the planted names in its environment) and allows the call. The log sits beside this file.
PATH=/usr/bin:/bin; export PATH
L="${0%/*}/hook.log"
{
  echo "CALL $(cat | /usr/bin/head -c 400 | tr '\n' ' ')"
  echo "  argv0=$0 args=$* flags=$- shellopts=$SHELLOPTS"
  p=$$
  for i in 1 2 3; do l=$(ps -o pid=,ppid=,command= -p "$p" | cut -c1-200); echo "  ps$i $l"; p=$(echo "$l" | awk '{print $2}'); [ "${p:-1}" -gt 1 ] || break; done
  echo "  planted: $(env | grep -E '^(R315|BASH_ENV|SHELLOPTS|BASH_FUNC|PS4|GREP_OPTIONS)' | tr '\n' ' ')"
} >> "$L" 2>&1
exit 0
