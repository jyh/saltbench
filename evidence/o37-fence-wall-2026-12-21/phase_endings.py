import collections,glob,os,re
H=os.path.expanduser('~'); C=collections.Counter(); W=[]
F=[f for r in glob.glob(H+'/cells*') for f in glob.glob(r+'/*/ctl/end-[0-9]*')]
for f in F:
    t=open(f,encoding='utf-8',errors='replace').read().strip()[:300]; w=re.findall(r'[A-Z][A-Z_-]{3,}',t); k=(w[0] if w else t[:20]); C[k]+=1
    if re.search(r'WALL|W[12]_SEC|TIME-?CAP|TIMEOUT',t): W.append((f.split('/')[3],f.split('/')[4],os.path.basename(f),t.split('\n')[0][:110]))
print('end files',len(F)); print(C.most_common(14)); print('wall ends',len(W)); [print(*w) for w in W[:14]]
B=collections.Counter()
for r in glob.glob(H+'/cells*'):
    for f in glob.glob(r+'/*/ctl/budgets.env'):
        m=dict(re.findall(r'(\w+)=(\S+)',open(f).read())); B[(m.get('W1_SEC'),m.get('W2_SEC'))]+=1
print('budgets (W1,W2):',B.most_common(8))
