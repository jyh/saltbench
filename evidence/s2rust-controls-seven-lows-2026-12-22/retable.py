"""retable.py HARNESS: the rows of HASHES.txt for the files of the harness as they stand, for a test copy alone (hashes.sh makes the real one)"""
import hashlib,os,sys
H=sys.argv[1]; t=os.path.join(H,'HASHES.txt'); out=[]; seen=set()
sha=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
for l in open(t,encoding='utf-8'):
    w=l.split()
    if len(w)==2 and not l.startswith('#') and os.path.isfile(os.path.join(H,w[0])) and w[0]!='settings.json': seen.add(w[0]); l='%s %s\n'%(w[0],sha(os.path.join(H,w[0])))
    out.append(l)
for d in ('','s2lean','s2rust'):
    for f in sorted(os.listdir(os.path.join(H,d))):
        k=os.path.join(d,f)
        if os.path.isfile(os.path.join(H,k)) and k not in seen and not f.startswith(('.','HASHES')) and not f.endswith('.pyc') and (d or f.endswith(('.py','.sh','.md','.template','.json'))): out.append('%s %s\n'%(k,sha(os.path.join(H,k))))
b=open(os.path.join(H,'s2rust/base.md'),'rb').read()+open(os.path.join(H,'arms/a0.md'),'rb').read()      # the arm that the dry uses, rendered as hashes_s2rust.sh does
out=['rendered-s2rust-a0(__EP__) %s bytes=%d\n'%(hashlib.sha256(b).hexdigest(),len(b)) if l.startswith('rendered-s2rust-a0(') else l for l in out]
open(t,'w',encoding='utf-8').writelines(out)
