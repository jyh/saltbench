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
rep('minus not skipped','\\s*(?:(?:local|scoped)\\s+)?-?\\s*','\\s*(?:(?:local|scoped)\\s+)?\\s*')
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
rep('a brace in a string not seen','if "{" in src[i:j]:','if False:')
rep('the rest stripped after all','return head + src[i:], len(head)','return head + "".join(x + strip(y) for x, y in [(src[i:j], src[j:])]), len(head)')
rep('no unstripped part named','return head + src[i:], len(head)','return head + src[i:], len(head + src[i:])')
rep('raw strings not looked into','raw = _RAW.match(src, i) if c == "r"','raw = _RAW.match(src, i) if c == "R"')
rep('an escaped quote ends the string','j += 2 if src[j] == "\\\\" else 1','j += 1')
rep('every attribute plain past the string','if i > tail and not _PLAIN_ATTRS','if False and not _PLAIN_ATTRS')
rep('only an attribute that starts there','if i > tail and','if m.start() > tail and')
rep('a line comment is plain','(?:(?!--)[','(?:(?:)[')
rep('a guillemet is plain',"'↓↑←()-])*","'↓↑←()«»-])*")
rep('a block comment is plain',"'↓↑←()-])*","'↓↑←()/-])*")
rep('no attribute is plain there','not _PLAIN_ATTRS.fullmatch(s, m.end(), i - 1)','True')
rep('guillemets stay past the string','.replace("«", " ").replace("»", " ")','.replace("«", "x").replace("»", " ")')
rep('_root_ stays',', _ROOT): s','): s')
rep('_root_ taken out, not blanked','return re.sub(r"[^\\n]", " ", m.group(0))','return ""')
rep('set_option allowed only before the string','s = rx.sub(_blank, s)','s = rx.sub(_blank, s[:tail]) + s[tail:]')
rep('raw string lines dropped','\'""\' + "\\n" * src.count("\\n", i, j)','\'""\'')
for a in re.findall(r'"([^"]+)"',src[src.index('ALLOWED_ATTRS = {'):src.index('}\n_ATTR_HEAD')]): 
    k=src.index('ALLOWED_ATTRS = {'); e=src.index('}\n_ATTR_HEAD'); M.append(('allowed attr %s dropped'%a,src[:k]+re.sub(r'"%s",? ?'%re.escape(a),'',src[k:e],count=1)+src[e:]))
from concurrent.futures import ThreadPoolExecutor
k=0; surv=[]
with ThreadPoolExecutor(8) as ex: R=list(ex.map(lambda x: run(x[1]),M))
for (n,t),(rc,f,err) in zip(M,R):
    if rc and f: k+=1
    elif rc: surv.append((n,'CRASH '+err[-80:]))
    else: surv.append((n,'survives'))
    if 'allowed attr' not in n: print('%-28s %s'%(n,'KILLED by %d: %s'%(len(f),f[0][5:70]) if f else surv[-1][1]))
print('mutants',len(M),'killed',k,'not killed',[s for s in surv])
