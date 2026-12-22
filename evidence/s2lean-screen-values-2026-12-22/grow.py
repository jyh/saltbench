"""grow.py SCREEN.py K/N TRIPLES: repeat every fragment, every pair and TRIPLES drawn triples 250 and 2,000 times: which text makes the time grow faster than the length?"""
import importlib.util,itertools,random,sys,time
sp=importlib.util.spec_from_file_location('scr',sys.argv[1]); S=importlib.util.module_from_spec(sp); sp.loader.exec_module(S)
k,n=map(int,sys.argv[2].split('/'))
F=['(','--','/-','-/','@[',']','open ','namespace ','config',':=','{','}',' a := 1',',','prefix',' ','\n','aesop ','add','.','set_option ','linter','.a','«',"'",'"','1','proc','Lean','e5','macro',')','_root_ ','#eval','simp','x','maxDepth','a.','native','+native','Syntax','trace','/- c -/','-- ( c\n']
def t(s):
    b=9
    for _ in range(2):
        a=time.process_time(); S.screen_text(s); b=min(b,time.process_time()-a)
    return b
random.seed(7); T=[(a,) for a in F]+list(itertools.product(F,repeat=2))+random.sample(list(itertools.product(F,repeat=3)),int(sys.argv[3]))
bad=[]
for i,p in enumerate(T):
    if i%n!=k: continue
    u=''.join(p); a=t('by aesop '+u*250+'\n add'); b=t('by aesop '+u*2000+'\n add')      # eight times the text: in proportion is 8, squared is 64
    if b>.002 and b/max(a,1e-6)>20: bad.append((round(b/max(a,1e-6)),round(b,4),repr(u)))
print(len(T),'shapes, part',k,'of',n,'grow too fast:',len(bad)); [print(*x) for x in sorted(bad,reverse=True)]
