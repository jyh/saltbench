"""late.py: the cells whose proof run stopped at 170 s, read again with 1500 s; copies"""
import shutil, sys, tempfile, concurrent.futures as cf
sys.path.insert(0, "h/systems-v3"); import proof_reading as P
run = P.run; P.run = lambda d, *a, timeout=1500: run(d, *a, timeout=timeout)
R = [l.rstrip("\n").split("\t") for l in open("rest.tsv", encoding="utf-8")]; want = set(sys.argv[1:])
with cf.ThreadPoolExecutor(4) as x:
    for f in x.map(P.one, [r for r in R if r[5] in want and "DISC" not in r[6]]): print("\t".join(f), flush=True)
