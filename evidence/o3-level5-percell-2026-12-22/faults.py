#!/usr/bin/env python3
"""Faults planted in percell.tsv, one at a time, in a scratch copy: signs.py must refuse each, and must print signs.out on the table as it is.

usage: python3 -I evidence/o3-level5-percell-2026-12-22/faults.py [another signs.py]     exit 0 all as wanted, 1 otherwise
"""
import os, re, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(HERE)); SIGNS = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(HERE, "signs.py")
T = open(os.path.join(HERE, "percell.tsv"), encoding="utf-8").read(); WANT = open(os.path.join(HERE, "signs.out"), encoding="utf-8").read()
def row(cell, a, b):   # one field of one row
    ls = T.split("\n"); i = [k for k, l in enumerate(ls) if l.startswith(cell + "\t")]; assert len(i) == 1 and a in ls[i[0]], (cell, a); ls[i[0]] = ls[i[0]].replace(a, b, 1); return "\n".join(ls)
def every(pick, a, b): return "\n".join(l.replace("\t%s\t" % a, "\t%s\t" % b) if pick(l) else l for l in T.split("\n"))
line = lambda c: next(l for l in T.split("\n") if l.startswith(c + "\t"))
swap = T.replace(line("l5psra202"), line("l5psra202").replace("PASS", "FAIL")).replace(line("l5psra203"), line("l5psra203").replace("FAIL", "PASS"))
FAULTS = [("the six plain verdicts are no verdicts", every(lambda l: "\tplain\t" in l, "PASS", "BOGUS").replace("\tplain\tnone\tFAIL\t", "\tplain\tnone\tBOGUS\t")),
          ("the salt-diet FAILs are no verdicts", every(lambda l: "\tsalt-diet\t" in l, "FAIL", "BOGUS")),
          ("one plain verdict flipped", row("l5ppr03", "FAIL\t16/17\t1", "PASS\t17/17\t0")),
          ("a salt-diet verdict flipped", row("l5psra203", "FAIL\t16/17\t1", "PASS\t17/17\t0")),
          ("two verdicts swapped inside one condition", swap),
          ("every test passed and the exit code is 1", row("l5ppr01", "17/17\t0", "17/17\t1")),
          ("a test failed and the exit code is 0", row("l5ppr03", "16/17\t1", "16/17\t0")),
          ("a cell's name misspelled", row("l5psra202", "l5psra202", "l5psra202_TYPO")),
          ("a row is missing", T.replace(line("l5fp02") + "\n", "")),
          ("a row is there twice", T.replace(line("l5fp02"), line("l5fp02") + "\n" + line("l5fp02"))),
          ("a cell of no condition here", T + line("l5fp02").replace("l5fp02", "l5zz99") + "\n"),
          ("a cell in the other arm", row("l5fp02", "\tplain\t", "\tsalt-diet\t")),
          ("two columns of the header changed places", T.replace("verdict\ttests", "tests\tverdict", 1)),
          ("the table holds its header only", T.split("\n", 1)[0] + "\n")]
bad = 0
with tempfile.TemporaryDirectory() as d:
    d = os.path.realpath(d); os.symlink(os.path.join(R, "harness"), os.path.join(d, "harness")); E = os.path.join(d, "evidence"); os.mkdir(E); me = os.path.basename(HERE)
    for x in os.listdir(os.path.dirname(HERE)):
        if x != me: os.symlink(os.path.join(os.path.dirname(HERE), x), os.path.join(E, x))
    os.mkdir(os.path.join(E, me)); shutil.copy(SIGNS, os.path.join(E, me, "signs.py"))
    for name, text in [("the table as it is", T)] + FAULTS:
        assert name == "the table as it is" or text != T, name
        open(os.path.join(E, me, "percell.tsv"), "w", encoding="utf-8").write(text)
        r = subprocess.run([sys.executable, "-I", "-B", os.path.join(E, me, "signs.py")], capture_output=True, text=True)
        ok = (r.returncode == 0 and r.stdout == WANT) if text == T else (r.returncode == 1 and "REFUSE: " in r.stderr); bad += not ok
        print("%s  %-46s rc %d  %s" % ("ok " if ok else "BAD", name, r.returncode, (r.stderr.strip().split("\n")[-1] if r.returncode else "prints signs.out" if r.stdout == WANT else "prints OTHER signs")))
print("%d of %d as wanted" % (len(FAULTS) + 1 - bad, len(FAULTS) + 1)); sys.exit(1 if bad else 0)
