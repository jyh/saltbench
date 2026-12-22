"""mutants.py HARNESS_DIR VERUS GUARD [K/N]: defects planted in proof_reading.py, part K of N of them, each run through its self-test up to the first arm that fails"""
import concurrent.futures as cf,os,shutil,subprocess,sys,tempfile
S,V,G=sys.argv[1:4]; K,N=map(int,(sys.argv[4] if len(sys.argv)>4 else '0/1').split('/'))
M=[("assume not counted",'\\w+\\s+:is_assume\\s+true','NOTHING\\s+:is_assume\\s+true'),("a type's invariant counted",'(?!AssertAssumeUserDefinedTypeInvariant\\s)',''),("the text of the log anywhere",'\\(>\\s+(?!AssertAssumeUserDefinedTypeInvariant\\s)\\w+\\s+:is_assume',':is_assume'),
("the library's assume not counted",'vstd!pervasive\\.assume\\.','vstd!NOTHING\\.'),("external bodies not counted",':is_external_body\\s+true',':is_NOTHING\\s+true'),
("outside specifications not counted",':proxy\\s+\\(@',':NOTHING\\s+\\(@'),("no decreases not counted",'exec_allows_no_decreases_clause|exec_assume_termination)\\s+true','NOTHING|exec_assume_termination)\\s+true'),
("assume_termination not counted",'exec_allows_no_decreases_clause|exec_assume_termination)\\s+true','exec_allows_no_decreases_clause|NOTHING)\\s+true'),
("the owning module not asked",' or (own and own.group(1).startswith(crate + "!"))',''),("the whole log counted",'if path.startswith(crate + "!") or (own and own.group(1).startswith(crate + "!")):','if True:'),
("function by function",'len(rx.findall(vir, i))','len(rx.findall(vir, i, end))'),
("errors not read",'if wrong: return v, c, flag, "NOT-VERIFIED"','pass'),("a count is not read",'if any(n for k, n in c.items() if k != "external"): return v, c, flag, "ASSUMED"','pass'),
("the flag is not read",'if c["external"] or flag != "clean"','if c["external"]'),("external bodies are no matter",'if c["external"] or flag != "clean"','if flag != "clean"'),("external bodies are called assumed",' if k != "external")',')'),
("no proof is no matter",'if m.group(1) == "0": return v, c, flag, "NO-VERUS"','pass'),("no function of the file is no matter",'"PROVED" if any_own else "NO-ANSWER"','"PROVED"'),
("the log's rc not read",'c if rc2 == 0 and vir else None','c if vir else None'),("an empty log is an answer",'c if rc2 == 0 and vir else None','c if rc2 == 0 else None'),
("the referee's silence not read",'if m is None or c is None or flag == "-"','if c is None or flag == "-"'),("the log's silence not read",'if m is None or c is None or flag == "-"','if m is None or flag == "-"'),
("the flag's silence not read",'if m is None or c is None or flag == "-"','if m is None or c is None'),("the referee's exit code not read",'if rc != 0 and not wrong:','if rc != 0 and m is None:'),
("silence read as no build",'"NO-BUILD" if re.search(r"^error", o, re.M) and not UNREAD.search(o) else "NO-ANSWER"','"NO-BUILD"'),("a refused file is no answer",'"NO-BUILD" if re.search(r"^error", o, re.M) and not UNREAD.search(o) else "NO-ANSWER"','"NO-ANSWER"'),
("a wrong proof is a file that does not build",'if rc != 0 and not wrong:','if rc != 0:'),("the flag's words anywhere",'^error.*not allowed','not allowed'),("no fence",'if FENCED else ()','if False else ()'),
("the top folder alone is copied",'ds[:] = [x for x in ds if x != "target" and not x.startswith(".")]','ds[:] = []'),("what was built is copied too",'x != "target" and ',''),("folders are not kept",'os.path.join(d, os.path.relpath(b, repo))','d'),
("a link is copied",'stat.S_ISREG(s.st_mode) and ',''),("a link is followed",'os.lstat(','os.stat('),("a second name is copied",' and s.st_nlink == 1',''),("the repository may be a link",'() if os.path.islink(repo) else ',''),
("the home folder is open",'\\n(deny file-read* (subpath "%s"))\\n(allow file-read* %s)\\n\' % (os.path.realpath(H), mine)','\\n%.0s%.0s\' % (H, mine)'),("the cells' own folder is not denied by its real name",'(os.path.realpath(H), mine)','("/nowhere", mine)'),
("Verus may not read itself",'(os.path.dirname(verus), rustup,','(rustup,'),("Verus may not read rustup",'(os.path.dirname(verus), rustup,','(os.path.dirname(verus),'),("Verus may not read its toolchain",'H + ".rustup", d)','d)'),
("the copy may not be read",'H + ".rustup", d)','H + ".rustup")'),("the leader alone is stopped",'os.killpg(p.pid','os.kill(p.pid'),("no group of its own",',\n                         errors="replace", start_new_session=True)',')'),
("the crate's name is not told",'"--crate-name", "solution", ',''),("a file that is not there is no matter","couldn't read|",''),("a module that is not there is no matter",'|file not found for module',''),
("a cell without its file is no matter",'if not os.path.isfile(d + "/solution.rs")','if False')]
def one(m):
    t=tempfile.mkdtemp(); d=t+'/systems-v3'; os.mkdir(d); shutil.copytree(S+'/../s2rust',t+'/s2rust')      # the fence is the one of harness/s2rust
    try:
        for f in ('proof_reading.py','selftest_proof_reading.py'): shutil.copy(S+'/'+f,d)
        s=open(d+'/proof_reading.py',encoding='utf-8').read(); assert s.count(m[1])==1,(m[0],s.count(m[1])); open(d+'/proof_reading.py','w',encoding='utf-8').write(s.replace(m[1],m[2]))
        r=subprocess.run([sys.executable,d+'/selftest_proof_reading.py',V,G],capture_output=True,text=True,env=dict(os.environ,FIRST='1',JOBS='3')); f=[l[5:48].strip() for l in r.stdout.splitlines() if l.startswith('FAIL')]
        return ('KILLED  ' if f else 'CRASHES ' if r.returncode else 'SURVIVES'),m[0],f[:3] or r.stderr[-90:]
    finally: shutil.rmtree(t)
M=M[K::N]
with cf.ThreadPoolExecutor(5) as x: R=list(x.map(one,M))
for r in R: print(*r)
print(len(M),'mutants,',sum(r[0]!='SURVIVES' for r in R),'fail the self-test')
