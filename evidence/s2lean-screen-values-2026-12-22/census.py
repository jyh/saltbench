"""census362.py BASE...: do the landed S2-Lean bodies hold a word or a form that ADDENDUM 2 would refuse? READ-ONLY.
Axis 1: the words. Axis 2: what the bodies hold, whatever our list says: every `(name :=`, `name :=` in braces and `+name`, with the values that are not plain."""
import sys,os,re,json,collections,importlib.util
H=os.path.dirname(os.path.abspath(__file__)); s=importlib.util.spec_from_file_location('mf',H+'/metaforms_census.py'); C=importlib.util.module_from_spec(s); s.loader.exec_module(C)
PURE="#aesop_stats #find_syntax #widget from_lrat lrat_proof mk_rpc_widget% pi_lower_bound pi_upper_bound plausible show_panel_widgets success_if_fail_with_msg test_extern trace with_panel_widgets".split()
E=r"(?![A-Za-z0-9_'!?])"
RX=collections.OrderedDict((w,re.compile(re.escape(w)+('' if w[-1]=='%' else E))) for w in PURE)
RX['native']=re.compile(r"(native_decide|(?:of)?[rR]educe(?:Bool|Nat))"+E+r"|(?:\+|-/|--[^\n]*\n)\s*(native)"+E+r"|(native)(?=\s*(?::=|--|/-))")
RX['autoParam']=re.compile('autoParam'+E); RX['Syntax']=re.compile('T?Syntax'+E)
PLAIN=re.compile(r"\s*(?:true|false|\d+(?:_\d+)*|\.(?:pos|neg)\s*\[[\d\s,]*\]|\.[A-Za-z]\w*)\s*[),}\n]")
OPT=re.compile(r"\(\s*([^\W\d][\w'.]*)\s*:=(?=([^\n]{0,60}))"); PLUS=re.compile(r"(?<=\s)\+([A-Za-z]\w*)")
def look(t,K,N,P,where,name):
    for w,rx in RX.items():
        for m in rx.finditer(t): K[w]+=1; where[w].append((name,t[max(0,m.start()-50):m.end()+30].replace('\n','⏎')))
    for m in OPT.finditer(t): N[m.group(1)]+=1; 
    for m in OPT.finditer(t):
        if not PLAIN.match(m.group(2)+'\n'): P[m.group(1)].append(m.group(2)[:50])
    for m in PLUS.finditer(t): N['+'+m.group(1)]+=1
K,N,P,W=collections.Counter(),collections.Counter(),collections.defaultdict(list),collections.defaultdict(list)
look("by trace f x\nby native_decide\nby simp (maxSteps := f 5)\nby decide +native\ndef a : autoParam T s := (s : Lean.Syntax)",K,N,P,W,'plant')
ok=K['trace']==1 and K['native']==2 and K['autoParam']==1 and K['Syntax']==1 and P['maxSteps']==[' f 5)'] and N['+native']==1
print('CONTROL the plant is seen on every axis:',ok); 
if not ok: print(K,N,dict(P)); sys.exit(2)
roots=[]
for b in sys.argv[1:]:
    f,_=C.discover(os.path.realpath(b)); roots+=[r for r in f if r not in roots]
for tag in ('BODIES','COMPILED'):
    K,N,P,W=collections.Counter(),collections.Counter(),collections.defaultdict(list),collections.defaultdict(list); n=ch=0; cls=collections.Counter()
    for r in roots:
        eps,bodies,other,canon=C.files_of(r,{x for x in roots if x!=r})
        for p in (bodies+other if tag=='BODIES' else canon):
            n+=1
            if tag=='BODIES':
                o=json.load(open(p)); ts=[v for k,v in o.items() if not k.startswith('_') and isinstance(v,str)] if isinstance(o,dict) else []
            else: ts=[open(p,errors='replace').read()]
            ck=os.path.join(os.path.dirname(p),'check.json'); c=json.load(open(ck)).get('class') if os.path.exists(ck) else '-'
            for t in ts: ch+=len(t); look(t,K,N,P,W,C.short(p)+' ['+str(c)+']')
    print('==',tag,'files',n,'characters',ch); print('WORDS',{w:K[w] for w in RX})
    for w in RX:
        fs=collections.Counter(a for a,_ in W[w]); 
        for a,k in fs.most_common(12): print('  ',w,k,a,'|',next(x for y,x in W[w] if y==a))
    print('OPTIONS AND NAMED ARGUMENTS',dict(N.most_common())); print('NOT PLAIN',{k:(len(v),sorted(set(v))[:6]) for k,v in P.items()})
