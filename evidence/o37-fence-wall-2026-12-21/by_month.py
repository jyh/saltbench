"""clock337.py (run box, read-only): seconds between a Bash call and its result in every Claude-lane cell session (head sessions; sub-agents apart), by month and arm, and their share of the session's wall.
The seconds hold the command itself as well as the fence; `quick` = calls whose command is one of a few that do no work (ls, cat, head, grep, echo, pwd, wc, sed -n), where the fence is nearly all of it."""
import collections,glob,json,os,re,statistics as st,sys
from datetime import datetime
from multiprocessing import Pool
H=os.path.expanduser('~'); T=lambda s: datetime.fromisoformat(s.replace('Z','+00:00')).timestamp()
Q=re.compile(r'^\s*(?:cd [^;&|]+(?:&&|;)\s*)?(?:ls|cat|head|tail|echo|pwd|wc|sed -n|grep)\b[^;&|]*$')
def one(a):
    d,f=a; use={}; dur=[]; q=[]; lo=hi=None
    for l in open(f,encoding='utf-8',errors='replace'):
        if '"timestamp"' not in l: continue
        try: r=json.loads(l)
        except ValueError: continue
        if not r.get('timestamp'): continue
        t=T(r['timestamp']); lo=t if lo is None else min(lo,t); hi=t if hi is None else max(hi,t)
        c=(r.get('message') or {}).get('content')
        for b in c if isinstance(c,list) else []:
            if not isinstance(b,dict): continue
            if b.get('type')=='tool_use' and b.get('name')=='Bash': use[b['id']]=(t,(b.get('input') or {}).get('command') or '')
            elif b.get('type')=='tool_result' and b.get('tool_use_id') in use:
                t0,cmd=use.pop(b['tool_use_id']); dur.append(t-t0); (q.append(t-t0) if Q.match(cmd) else None)
    return (d,f,lo,hi,dur,q)
if __name__=='__main__':
    J=[(d,f) for c in sorted(p for p in os.listdir(H) if p.startswith('.claude')) for d in glob.glob(f'{H}/{c}/projects/*cells*') for f in glob.glob(d+'/*.jsonl')]
    with Pool(10) as p: R=[r for r in p.imap_unordered(one,J,chunksize=8) if r[4]]
    G=collections.defaultdict(lambda:[0,[],[],0.0,0.0,[]])
    for d,f,lo,hi,dur,q in R:
        m=datetime.fromtimestamp(lo).strftime('%Y-%m'); g=G[(m,'salt-diet' if 'saltdiet' in d else 'plain/other')]; g[0]+=1; g[1]+=dur; g[2]+=q; g[3]+=sum(dur); g[4]+=hi-lo; g[5].append(sum(dur)/max(1,hi-lo))
    print('head sessions with a Bash call',len(R),'of',len(J)); print('month arm sessions calls median_s p90_s | quick calls median_s p90_s | Bash share of wall: pooled, median session, max')
    p9=lambda x: sorted(x)[int(.9*(len(x)-1))] if x else float('nan')
    for k in sorted(G): n,a,q,s,w,sh=G[k]; print(*k,n,len(a),f'{st.median(a):.2f} {p9(a):.1f} | {len(q)} {st.median(q) if q else float("nan"):.2f} {p9(q):.1f} | {s/w:.1%} {st.median(sh):.1%} {max(sh):.1%}')
