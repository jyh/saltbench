"""same.py PREVIOUS NEW SEED N: random texts of fragments, both screens. A difference may only be an `open` that the previous screen did not report; the first of each kind is printed."""
import importlib.util,random,sys,collections
def load(p,n): sp=importlib.util.spec_from_file_location(n,p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
A,B=load(sys.argv[1],'a'),load(sys.argv[2],'b'); R=random.Random(int(sys.argv[3])); N=int(sys.argv[4])
F=['(','--','/-','-/','@[',']','open','open ',' open ','xopen ','1open ',"'open ",'namespace ','xnamespace ','namespace','config',':=','{','}',' a := 1',',','prefix',' ',' ','\n','\n','aesop ','add','.','set_option ','.a','«',"'",'"','1','Lean','Lean','Aesop','Mathlib','Lean.X','e5','macro',')','_root_.','#eval','x','x ','Elab','TacticM','RuleTac','true','_','!','\t','oracle','discharger','α','\r\n','\u2118','Foo\u2118 ','\u2192','open\u2118 ']
C=collections.Counter()
for _ in range(N):
    t=''.join(R.choice(F) for _ in range(R.randint(2,18))); a,b=collections.Counter(A.screen_text(t)),collections.Counter(B.screen_text(t))
    k='same' if a==b else 'LOST '+str(dict(a-b)) if a-b else 'one more open' if all(x.startswith('open') for x in b-a) and a else 'open, and the previous screen passed the text' if all(x.startswith('open') for x in b-a) else 'OTHER '+str(dict(b-a))
    if k not in C and k!='same': print(k,repr(t),dict(b-a))
    C[k]+=1
print(dict(C))
