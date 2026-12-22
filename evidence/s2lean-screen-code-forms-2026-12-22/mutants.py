"""mutants.py: one mutant per added token, per allowed attribute and per clause; each must fail the screen's own self-test."""
import re,subprocess,sys,os,tempfile
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'screen_after.py'),encoding='utf-8').read()
def run(t):
    p=tempfile.NamedTemporaryFile('w',suffix='.py',delete=False,encoding='utf-8'); p.write(t); p.close()
    r=subprocess.run([sys.executable,'-I',p.name,'--selftest'],capture_output=True,text=True); os.unlink(p.name)
    return r.returncode,[l for l in r.stdout.split('\n') if l.startswith('FAIL')],r.stderr
M=[]
i=src.index('    "simproc", "dsimproc"'); j=src.index(']\n',i)
for tok in re.findall(r'"([^"]+)"',src[i:j]): 
    seg=src[i:j].replace('"%s",'%tok,'',1); assert seg!=src[i:j],tok; M.append(('token '+tok,src[:i]+seg+src[j:]))
def rep(n,a,b):
    assert src.count(a)==1,(n,src.count(a)); M.append((n,src.replace(a,b)))
rep('tactic word gone',' + [TACTIC_WORD]','')
rep('tactic refused before =>',r'tactic(?!\s*=>)','tactic')
rep('attributes not read','hits += [(p, "@[%s]" % a)','[(p, "@[%s]" % a)')
rep('no split at commas','(c == "," and depth == 1)','False')
rep('nesting not counted','depth += (c in "[({") - (c in "])}")','depth += -(c == "]")')
rep('unclosed passes','yield m.start(), "unclosed"','pass')
rep('double report',' and p not in seen','')
rep('local not skipped','(?:(?:local|scoped)\\s+)?','')
rep('minus not skipped','\\s*-?\\s*(?:(?:local|scoped)\\s+)?-?\\s*','\\s*(?:(?:local|scoped)\\s+)?\\s*')
rep('order by kind','sorted(hits)','hits')
rep('norm_num allowed','"simp", "simps",','"simp", "simps", "norm_num",')
rep('scoped not skipped','(?:local|scoped)','(?:local)')
rep('round brackets not counted','"[({") - (c in "])}")','"[{") - (c in "]}")')
rep('curly brackets not counted','"[({") - (c in "])}")','"[(") - (c in "])")')
rep('meta names not read',' + [(m.start(), "open Lean" if m.group(0).startswith("open") else m.group(0)) for m in _META.finditer(s)]','')
rep('open Lean allowed',r"open\s+(?:[\w.]+\s+)*Lean(?![\w.])|",'')
rep('Lean.Elab allowed',r"(?:Lean|Mathlib)\.(?:Elab|Meta|PrettyPrinter|Parser|Macro|Environment)|",'')
rep('TacticM allowed','(?:Tactic|Meta|','(?:Meta|')
rep('NormNumExt allowed','NormNumExt|','')
rep('Simproc type allowed','M|Simproc|','M|')
rep('guillemets not read','if c == "«":','if False:')
rep('guillemet names not unwrapped','name if re.fullmatch','"_" if re.fullmatch')
rep('guillemet text kept as it is','"_" + "\\n" * name.count("\\n")','name')
rep('string code dropped','if code and src[i] == "{":','if False:')
rep('nested braces not counted','if c == "}" and depth == 0:','if c == "}":')
rep('every word! read as interpolated','(?:[smf]!|e?println!|dbg_trace)','(?:[a-z]+!|dbg_trace)')
rep('dbg_trace not read','|dbg_trace)',')')
rep('println not read','|e?println!','')
rep('loose braces dropped','if loose:','if False:')
rep('raw string lines dropped','\'""\' + "\\n" * src.count("\\n", i, j)','\'""\'')
for a in re.findall(r'"([^"]+)"',src[src.index('ALLOWED_ATTRS = {'):src.index('}\n_ATTR_HEAD')]): 
    k=src.index('ALLOWED_ATTRS = {'); e=src.index('}\n_ATTR_HEAD'); M.append(('allowed attr %s dropped'%a,src[:k]+re.sub(r'"%s",? ?'%re.escape(a),'',src[k:e],count=1)+src[e:]))
k=0; surv=[]
for n,t in M:
    rc,f,err=run(t)
    if rc and f: k+=1
    elif rc: surv.append((n,'CRASH '+err[-80:]))
    else: surv.append((n,'survives'))
    if 'allowed attr' not in n: print('%-28s %s'%(n,'KILLED by %d: %s'%(len(f),f[0][5:70]) if f else surv[-1][1]))
print('mutants',len(M),'killed',k,'not killed',[s for s in surv])
