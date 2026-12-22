"""mutants.py HARNESS_DIR VERUS GUARD: defects planted in proof_reading.py, each run through its self-test"""
import concurrent.futures as cf,os,shutil,subprocess,sys,tempfile
S,V,G=sys.argv[1:4]
M=[("assume not counted",'\\w+\\s+:is_assume\\s+true','NOTHING\\s+:is_assume\\s+true'),("a type's invariant counted",'(?!AssertAssumeUserDefinedTypeInvariant\\s)',''),("the text of the log anywhere",'\\(>\\s+(?!AssertAssumeUserDefinedTypeInvariant\\s)\\w+\\s+:is_assume',':is_assume'),
("the library's assume not counted",'vstd!pervasive\\.assume\\.','vstd!NOTHING\\.'),("external bodies not counted",':is_external_body\\s+true',':is_NOTHING\\s+true'),
("outside specifications not counted",':proxy\\s+\\(@',':NOTHING\\s+\\(@'),("no decreases not counted",'exec_allows_no_decreases_clause|exec_assume_termination)\\s+true','NOTHING|exec_assume_termination)\\s+true'),
("assume_termination not counted",'exec_allows_no_decreases_clause|exec_assume_termination)\\s+true','exec_allows_no_decreases_clause|NOTHING)\\s+true'),
("the owning module not asked",' or (own and own.group(1).startswith(crate + "!"))',''),("the whole log counted",'if path.startswith(crate + "!") or (own and own.group(1).startswith(crate + "!")):','if True:'),
("function by function",'len(rx.findall(vir, i))','len(rx.findall(vir, i, end))'),
("errors not read",'"NOT-VERIFIED" if m.group(2) != "0" else ',''),("a count is not read",'"ASSUMED" if any(n for k, n in c.items() if k != "external") else ',''),("the flag is not read",' or flag != "clean" else "PROVED"',' else "PROVED"'),
("external bodies are no matter",'"LOOK" if c["external"] or flag','"LOOK" if flag'),("external bodies are called assumed",' if k != "external")',')'),
("no function is no matter",'if not any_own: return v, c, flag, "NO-VERUS"','pass'),("the log's rc not read",'if rc2 != 0 or not vir:','if not vir:'),("an empty log is an answer",'if rc2 != 0 or not vir:','if rc2 != 0:'),
("the referee's silence not read",'if not m or flag == "-":','if flag == "-":'),("the flag's silence not read",'if not m or flag == "-":','if not m:'),("silence read as no build",' and re.search(r"^error", o, re.M)',''),("a refused file is no answer",'if not m and rc != 0 and re.search','if False and re.search')]
def one(m):
    d=tempfile.mkdtemp()
    try:
        for f in ('proof_reading.py','selftest_proof_reading.py'): shutil.copy(S+'/'+f,d)
        s=open(d+'/proof_reading.py',encoding='utf-8').read(); assert s.count(m[1])==1,(m[0],s.count(m[1])); open(d+'/proof_reading.py','w',encoding='utf-8').write(s.replace(m[1],m[2]))
        r=subprocess.run([sys.executable,d+'/selftest_proof_reading.py',V,G],capture_output=True,text=True); f=[l[5:48].strip() for l in r.stdout.splitlines() if l.startswith('FAIL')]
        return ('KILLED  ' if f else 'CRASHES ' if r.returncode else 'SURVIVES'),m[0],f[:3] or r.stderr[-90:]
    finally: shutil.rmtree(d)
with cf.ThreadPoolExecutor(4) as x: R=list(x.map(one,M))
for r in R: print(*r)
print(len(M),'mutants,',sum(r[0]!='SURVIVES' for r in R),'fail the self-test')
