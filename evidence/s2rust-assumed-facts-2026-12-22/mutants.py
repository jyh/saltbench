"""mutants.py S2RUST_DIR VIEWS_DIR VERUS_RELEASE_DIR: defects planted in layer 4b of check_verus.py, each run through the whole fixture kit"""
import subprocess,sys,os,shutil,tempfile,concurrent.futures as cf
S,VIEWS,R=sys.argv[1:4]; env=dict(os.environ,PATH=os.path.expanduser("~/.cargo/bin")+":"+os.environ["PATH"])
M=[("M1 the comparison gone","if t1 is not None and any(t1[k] > t0[k] for k in t0):","if False:"),
("M2 assume not counted",':is_assume\\s+true"','  :is_NOTHING\\s+true"'),
("M3 external bodies not counted",'re.compile(r":is_external_body\\s+true")','re.compile(r":is_NOTHING\\s+true")'),
("M4 the library's assume not counted",'"vstd!pervasive\\.assume\\."','"vstd!NOTHING\\."'),
("M5 every crate counted",'if path.startswith("task!") or (own and own.group(1).startswith("task!")):','if True:'),
("M6 only the first function of this crate read",'len(rx.findall(vir, i))','len(rx.findall(vir, i, end))'),
("M7 no log on the original passes","if t0 is None:","if False:"),
("M8 >= for >","any(t1[k] > t0[k] for k in t0)","any(t1[k] >= t0[k] for k in t0)"),
("M9 the original is the agent's file","for s in (orig, canonical))","for s in (canonical, canonical))"),
("M10 all kinds must rise","any(t1[k] > t0[k] for k in t0)","all(t1[k] > t0[k] for k in t0)"),
("M11 no log on the agent's file passes",'if out["class"] == "PASS" and t1 is None:','if False:'),
("M12 rc not read",'if r["rc"] == 0 else None','if True else None'),
("M13 a log without a function is an answer","    return None\n\n\ndef trust(","    return {k: 0 for k, _ in TRUST_KINDS}\n\n\ndef trust("),
("M14 the text of the log anywhere",'\\(>\\s+(?!AssertAssumeUserDefinedTypeInvariant\\s)\\w+\\s+:is_assume',':is_assume'),
("M16 specifications of outside code not counted",':proxy\\s+','NOTHING\\s+'),
("M17 this crate begins at a name of its own, not at its module",' or (own and own.group(1).startswith("task!"))',''),
("M15 no proof of an end not counted",'exec_allows_no_decreases_clause|exec_assume','NOTHING|exec_assume'),
("M18 a function that assumes its own end not counted",'|exec_assume_termination)','|NOTHING)'),
("M19 use_type_invariant counted",'(?!AssertAssumeUserDefinedTypeInvariant\\s)','')]
def one(m):
    d=tempfile.mkdtemp(); t=d+"/s"; shutil.copytree(S,t); p=t+"/check_verus.py"; s=open(p,encoding="utf-8").read(); assert s.count(m[1])==1,(m[0],s.count(m[1])); open(p,"w",encoding="utf-8").write(s.replace(m[1],m[2]))
    r=subprocess.run([sys.executable,t+"/selftest_check_verus.py",VIEWS,R+"/verus-arm64-macos/verus",R+"/lynette"],capture_output=True,text=True,env=env); shutil.rmtree(d)
    f=[l[5:40].strip() for l in r.stdout.splitlines() if l.startswith("FAIL")]; return ("KILLED  " if f else "SURVIVES"),m[0],f[:3]
with cf.ThreadPoolExecutor(5) as x:
    for r in x.map(one,M): print(*r)
