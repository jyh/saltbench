"""old_and_new.py BASE...: the screen before and after this change over every landed body file, the call check.py makes. READ-ONLY."""
import importlib.util,json,os,sys,collections
H=os.path.dirname(os.path.abspath(__file__))
def mod(n,f):
    s=importlib.util.spec_from_file_location(n,os.path.join(H,f)); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
C=mod('c','metaforms_census.py'); O=mod('o','screen_before.py'); N=mod('n','screen_after.py')
roots=[]
for b in sys.argv[1:]:
    f,_=C.discover(os.path.realpath(b)); roots+=[r for r in f if r not in roots]
n=0; dif=0; ref=collections.Counter(); cls=collections.Counter(); tac=0
for r in roots:
    eps,bodies,other,canon=C.files_of(r,{x for x in roots if x!=r})
    for p in bodies+other:
        o=json.load(open(p))
        if not isinstance(o,dict): cls['not a dict']+=1; continue
        a,b=O.screen_bodies(o),N.screen_bodies(o); n+=1; ref['old refuses']+=bool(a); ref['new refuses']+=bool(b)
        tac+=sum(v.count('tactic') for v in o.values() if isinstance(v,str))
        if a!=b: dif+=1; print('DIFFERS',C.short(p),a,b)
        if a: print('REFUSED BY BOTH' if b else 'x',C.short(p),a)
        elif b: print('REFUSED BY THE NEW ONE ALONE',C.short(p),[(x,o[x.split(': ')[0]].split('\n')[int(x.rsplit('@',1)[1])-1].strip()) for x in b])
print('body files screened',n,'· roots',len(roots),'· verdict lists that differ',dif,'·',dict(ref),'· the word tactic in the bodies as they stand',tac,dict(cls))
print('--- the driven forms')
for f in sorted(os.listdir(os.path.join(H,'forms'))):
    if f.endswith('.lean'):
        b='\n'.join(l for l in open(os.path.join(H,'forms',f)).read().split('\n') if not l.startswith('import'))
        print('%-28s before %-12s after %s'%(f,O.screen_text(b) or 'ADMITS',N.screen_text(b) or 'ADMITS'))
