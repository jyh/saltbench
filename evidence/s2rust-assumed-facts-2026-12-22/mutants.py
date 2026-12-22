"""mutants.py S2RUST_DIR VIEWS_DIR VERUS_RELEASE_DIR: twelve defects planted in layer 4b of check_verus.py, each run through the whole fixture kit"""
import subprocess,sys,os,shutil,tempfile,concurrent.futures as cf
S,VIEWS,R=sys.argv[1:4]; env=dict(os.environ,PATH=os.path.expanduser("~/.cargo/bin")+":"+os.environ["PATH"])
M=[("M1 the comparison gone","if t1 is not None and any(t1[k] > t0[k] for k in t0):","if False:"),
("M2 assume not counted",'re.compile(r":is_assume\\s+true")','re.compile(r":is_NOTHING\\s+true")'),
("M3 external bodies not counted",'re.compile(r":is_external_body\\s+true")','re.compile(r":is_NOTHING\\s+true")'),
("M4 the library's assume not counted",'"vstd!pervasive\\.assume\\."','"vstd!NOTHING\\."'),
("M5 every crate counted",'if path.startswith("task!"):','if True:'),
("M6 only the first function read","for (i, path), end in zip(at,","for (i, path), end in zip(at[:1],"),
("M7 no log on the original passes","if t0 is None:","if False:"),
("M8 >= for >","any(t1[k] > t0[k] for k in t0)","any(t1[k] >= t0[k] for k in t0)"),
("M9 the original is the agent's file","for s in (orig, canonical))","for s in (canonical, canonical))"),
("M10 all kinds must rise","any(t1[k] > t0[k] for k in t0)","all(t1[k] > t0[k] for k in t0)"),
("M11 no log on the agent's file passes",'if out["class"] == "PASS" and t1 is None:','if False:'),
("M12 rc not read",'if r["rc"] == 0 and FUNCTION.search(text) else None','if FUNCTION.search(text) else None')]
def one(m):
    d=tempfile.mkdtemp(); t=d+"/s"; shutil.copytree(S,t); p=t+"/check_verus.py"; s=open(p,encoding="utf-8").read(); assert s.count(m[1])==1,(m[0],s.count(m[1])); open(p,"w",encoding="utf-8").write(s.replace(m[1],m[2]))
    r=subprocess.run([sys.executable,t+"/selftest_check_verus.py",VIEWS,R+"/verus-arm64-macos/verus",R+"/lynette"],capture_output=True,text=True,env=env); shutil.rmtree(d)
    f=[l[5:40].strip() for l in r.stdout.splitlines() if l.startswith("FAIL")]; return ("KILLED  " if f else "SURVIVES"),m[0],f[:3]
with cf.ThreadPoolExecutor(4) as x:
    for r in x.map(one,M): print(*r)
