"""same.py PREVIOUS NEW SEED N: random texts of fragments, both screens. The new one may only report more: LOST is a line that the previous screen reported and this one does not. The first of each kind is printed."""
import importlib.util,random,sys,collections
def load(p,n): sp=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
A,B=load(sys.argv[1],'a'),load(sys.argv[2],'b'); R=random.Random(int(sys.argv[3])); N=int(sys.argv[4])
F=['(','--','/-','-/','@[',']','open','open ',' open ','xopen ','1open ',"'open ",'namespace ','xnamespace ','namespace','config',':=','{','}',' a := 1',',','prefix',' ',' ','\n','\n','aesop ','add','.','set_option ','.a','«',"'",'"','1','Lean','Lean','Aesop','Mathlib','Lean.X','e5','macro',')','_root_.','#eval','x','x ','Elab','TacticM','RuleTac','true','_','!','\t','oracle','discharger','maxDepth','max','(maxDepth := ','native','+','native_decide','ofReduceBool','autoParam','Syntax','TSyntax','trace','#test','toApplyConfig.','=>','α','\r\n','\u2118','Foo\u2118 ','\u2192','open\u2118 ']
C=collections.Counter()
for _ in range(N):
    t=''.join(R.choice(F) for _ in range(R.randint(2,18))); a,b=collections.Counter(A.screen_text(t)),collections.Counter(B.screen_text(t))
    lines=lambda c: {x.rsplit('@',1)[1] for x in c}
    k='same' if a==b else 'LOST' if lines(a)-lines(b) else 'other name' if a-b else 'more'      # other name: `@[trace]` is reported as `trace` now, at the same place
    if k not in C and k.startswith('LOST'): print(k,repr(t),dict(b-a))
    C[k]+=1
print('texts',N,dict(C))
