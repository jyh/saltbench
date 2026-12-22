"""late.py CELL..: the cells whose proof run had stopped at 170 s, read again on copies. LIMIT in the environment is the time in seconds: 1500, and 5400 for zffcgss201, which at 1500 reads
NO-ANSWER. (It ran on the tool as it was before the limit was a setting, and set it itself; this is the same on the tool as it is now.)"""
import sys, concurrent.futures as cf
sys.path.insert(0, "h/systems-v3"); import proof_reading as P
R = [l.rstrip("\n").split("\t") for l in open("rest.tsv", encoding="utf-8")]; want = set(sys.argv[1:])
with cf.ThreadPoolExecutor(4) as x:
    for f in x.map(P.one, [r for r in R if r[5] in want and "DISC" not in r[6]]): print("\t".join(f), flush=True)
