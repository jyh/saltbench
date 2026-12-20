#!/usr/bin/env python3
"""ncn_result_check.py — bench r268: the NCN RESULT's verbatim check, with the frame's population rule IN the tool.

usage:  python3 -I neon_cells_gen.py --summary | python3 -I ncn_result_check.py RESULT.md

The lead's r267 NCN RESULT frame checked that every NCN summary line occurs verbatim in the
RESULT, and stated its item 5 ("NCN must read IN-FLIGHT 0 · NOT-RUN 0") as prose a hand had to remember. This tool refuses it:
  rc 1 REFUSE  the summary carries no NCN line (an empty or wrong input reads as a refusal, never "OK 0")
  rc 1 REFUSE  no NCN population line, or one this parser cannot read (a parse miss is a refusal, never a pass)
  rc 1 REFUSE  IN-FLIGHT or NOT-RUN is not 0, or ENDED is not rows: not a result of record (post it; never write around it)
  rc 1 MISSING an NCN summary line absent from the RESULT, verbatim
  rc 0 CHECK OK: n NCN lines verbatim, population rows = ENDED = n_rows
LIMIT: it reads the generator's summary as given; it does not run the generator, and it does not check WCN's lines (WCN gets its
own RESULT). A line that occurs in the RESULT anywhere counts, inside a quotation too.
"""
import re
import sys

POP = re.compile(r'^NCN: rows (\d+) · ENDED (\d+) · IN-FLIGHT (\d+) · NOT-RUN (\d+)$')


def main():
    if len(sys.argv) != 2:
        print('usage: ... --summary | ncn_result_check.py RESULT.md')
        return 2
    doc = open(sys.argv[1], encoding='utf-8').read()
    lines = [l.rstrip('\n') for l in sys.stdin if l.startswith('NCN')]
    if not lines:
        print('REFUSE: the summary carries no NCN line')
        return 1
    pops = [l for l in lines if l.startswith('NCN: rows')]
    if len(pops) != 1:
        print('REFUSE: %d NCN population lines (want exactly 1)' % len(pops))
        return 1
    m = POP.match(pops[0])
    if not m:
        print('REFUSE: the population line does not parse: ' + pops[0])
        return 1
    rows, ended, inflight, notrun = (int(x) for x in m.groups())
    if inflight != 0 or notrun != 0 or ended != rows:
        print('REFUSE: not a result of record (IN-FLIGHT and NOT-RUN must read 0, ENDED must equal rows): ' + pops[0])
        return 1
    missing = [l for l in lines if l not in doc]
    if missing:
        print('\n'.join('MISSING: ' + l for l in missing))
        return 1
    print('CHECK OK: %d NCN lines verbatim · rows %d = ENDED %d · IN-FLIGHT 0 · NOT-RUN 0' % (len(lines), rows, ended))
    return 0


if __name__ == '__main__':
    sys.exit(main())
