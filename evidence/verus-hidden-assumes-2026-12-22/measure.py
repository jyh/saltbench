"""record_proofs.py REC.tsv GUARD OUT SHARD/N WORKERS: every salt-diet cell of record, three answers about its landed solution.rs, on a COPY:
  guard   the real verus_guard.sh (rc 0 = no escape token)
  verus   the real command of the method's verify.sh (rlimit 250, seed 0): N verified, M errors
  own     Verus's own --no-verify --no-cheating: CLEAN, or the forbidden thing it names with its line (`global layout` is printed as LAYOUT, not a cheat)
  vstd    a call to vstd's own assume or admit by path or by alias, which --no-cheating does not see (a proof fn of the library)"""
import sys,os,glob,re,shutil,subprocess,tempfile,hashlib,concurrent.futures as cf
H=os.path.expanduser("~/"); V=H+"verus-pin/verus-arm64-macos/verus"; env=dict(os.environ,PATH=H+".cargo/bin:"+os.environ["PATH"])
k,n=map(int,sys.argv[4].split("/"))
rec=[l.rstrip("\n").split("\t") for l in open(sys.argv[1],encoding="utf-8") if not l.startswith("#")]
rec=[r for r in rec if r[3]=="salt-diet"]; rec=[r for i,r in enumerate(rec) if i%n==k]
VS=re.compile(r"pervasive\s*::\s*(?:assume|affirm)\b|\buse\b[^;]*pervasive[^;]*\bassume\b[^;]*;")
def sh(d,*a,t=110):
    try: p=subprocess.run(a,cwd=d,env=env,capture_output=True,text=True,timeout=t); return p.returncode,p.stdout+p.stderr
    except subprocess.TimeoutExpired: return "TIMEOUT",""
def one(r):
    src=H+r[6]+"/"+r[5]+"/repo"; head=[r[0],r[1],r[2],r[4],r[6],r[5]]
    if not os.path.isfile(src+"/solution.rs"): return head+["ABSENT","","","","",""]
    d=tempfile.mkdtemp(prefix="recp.")
    try:
        for f in glob.glob(src+"/*.rs"): shutil.copy(f,d)
        t=open(d+"/solution.rs",encoding="utf-8",errors="replace").read(); sha=hashlib.sha256(open(d+"/solution.rs","rb").read()).hexdigest()[:16]
        code=re.sub(r"(?m)//.*$","",t)
        if "verus!" not in t: return head+[sha,"NO-VERUS-BLOCK","","","",""]
        g,_=sh(d,"bash",sys.argv[2],"solution.rs")
        rc,o=sh(d,V,"--crate-type=lib","--rlimit","250","--smt-option","smt.random_seed=0","solution.rs"); m=re.search(r"verification results:: (\d+ verified, \d+ errors)",o)
        rc2,o2=sh(d,V,"--crate-type=lib","--no-verify","--no-cheating","solution.rs"); own="CLEAN" if rc2==0 else "NO-BUILD"
        e=re.search(r"error: ([^\n]*not allowed with --no-cheating)\n\s*-->\s*solution\.rs:(\d+)",o2)
        if e: ln=t.split("\n")[int(e.group(2))-1].strip(); own="LAYOUT" if ln.startswith("global layout") else "L%s %s"%(e.group(2),ln[:80])
        sites=len(re.findall(r"\b(?:assume_?|admit)\b\)?(?:\s*/\*.*?\*/)?(?:::<>)?\s*\(",code))
        return head+[sha,"guard=%s"%g,(m.group(1) if m else "no result rc=%s"%rc),own,"vstd-assume" if VS.search(code) else "",str(sites)]
    finally: shutil.rmtree(d,ignore_errors=True)
with open(sys.argv[3],"w") as o, cf.ThreadPoolExecutor(int(sys.argv[5])) as x:
    for f in cf.as_completed([x.submit(one,r) for r in rec]): o.write("\t".join(f.result())+"\n"); o.flush()
    o.write("#END %d\n"%len(rec))
