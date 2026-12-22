"""mutants.py [SCREEN]: one mutant per added token, per option, per allowed attribute and per clause; each must fail the screen's own self-test.
Made from the file of the same name in s2lean-screen-code-forms-2026-12-22; the mutants of the plain values went with the rule, and those from `ADDENDUM 2` on are new."""
import re,subprocess,sys,os,tempfile
src=open(sys.argv[1] if sys.argv[1:] else os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../harness/s2lean/screen.py'),encoding='utf-8').read()
def run(t):
    p=tempfile.NamedTemporaryFile('w',suffix='.py',delete=False,encoding='utf-8'); p.write(t); p.close()
    try: r=subprocess.run([sys.executable,'-I',p.name,'--selftest'],capture_output=True,text=True,timeout=10)
    except subprocess.TimeoutExpired: return 124,['FAIL the self-test did not end in 10 s'],''
    finally: os.unlink(p.name)
    return r.returncode,[l for l in r.stdout.split('\n') if l.startswith('FAIL')],r.stderr
M=[]
i=src.index('    "simproc", "dsimproc"'); j=src.index(']\n',i)
for tok in re.findall(r'"([^"]+)"',src[i:j]): 
    seg=src[i:j].replace('"%s",'%tok,'',1); assert seg!=src[i:j],tok; M.append(('token '+tok,src[:i]+seg+src[j:]))
def rep(n,a,b):
    assert src.count(a)==1,(n,src.count(a)); M.append((n,src.replace(a,b)))
rep('tactic word gone','[TACTIC_WORD, PREFIX_WORD]','[PREFIX_WORD]')
rep('tactic refused before =>',r'"tactic(?!\s*=>)"','"tactic"')
rep('attributes not read','hits += [(p, "@[%s]" % a)','[(p, "@[%s]" % a)')
rep('no split at commas','(c == "," and depth == 1)','False')
rep('nesting not counted','depth += (c in "[({") - (c in "])}")','depth += -(c == "]")')
rep('unclosed passes','yield m.start(), "unclosed"','pass')
rep('double report',' and p not in seen','')
rep('local not skipped','(?:(?:local|scoped)\\s+)?','')
rep('minus not skipped','\\s*(?:(?:local|scoped)\\s+)?-?\\s*','\\s*(?:(?:local|scoped)\\s+)?\\s*')
rep('order by kind','sorted(hits)','hits')
rep('norm_num allowed','"simp", "ext",','"simp", "norm_num", "ext",')
rep('scoped not skipped','(?:local|scoped)','(?:local)')
rep('round brackets not counted','"[({") - (c in "])}")','"[{") - (c in "]}")')
rep('curly brackets not counted','"[({") - (c in "])}")','"[(") - (c in "])")')
rep('meta names not read','_META.finditer(s)','[]')
rep('open Lean allowed','("open", _opened(s), _ALONE)','("open", (), _ALONE)')
rep('namespace Lean allowed: none read','for m in _NAMESPACE.finditer(s)), _HOME','for m in ()), _HOME')
def table(name):      # one mutant for each entry of a table of the screen
    a=src.index('\n%s = '%name)+1; e=src.index('\n_',a); xs=re.findall(r'"([^"]+)"',src[a:e]); assert len(xs)>2,name
    for x in xs: seg=re.sub(r'"%s"(?:,\s*)?'%re.escape(x),'',src[a:e],count=1); assert seg!=src[a:e]; M.append(('%s: no %s'%(name,x),src[:a]+seg+src[e:]))
for name in ('META_PLACES','META_TYPES','OPTIONS','RULE_TACTICS','HOMES'): table(name)
rep('Lean.Elab allowed',r"(?:Lean|Mathlib)\.(?:%s)|",r"(?:Lean|Mathlib)\.(?:%s)(?!)|")
rep('Mathlib.Meta allowed',r"(?:Lean|Mathlib)\.(?:%s)|",r"Lean\.(?:%s)|")
rep('guillemets not refused','for m in _QUOTED.finditer(s)]','for m in ()]')
R='return k < j and (s[k] == "_" or s[k].isalpha()) and (k == 0 or s[k - 1] in _BEFORE_A_NAME)'
rep('no name is ever longer',R,'return False')
rep('whatever a name may hold protects',R,'return k < j')
rep('a number starts a name','s[k].isalpha()','s[k].isalnum()')
rep('a prime starts a name','s[k] == "_"','s[k] in "_\'"')
rep('a ! starts a name','s[k] == "_"','s[k] in "_!?"')
rep('no _ starts a name','s[k] == "_" or ','')
rep('a point ends the name','j = i - 1 if field and s[i - 1:i] == "." else i','j = i')
rep('a namespace is a longer name','if field and s[i - 1:i] == "."','if s[i - 1:i] == "."')
rep('anything stands before a name','(k == 0 or s[k - 1] in _BEFORE_A_NAME)','True')
rep('RuleTac allowed','for m in _RULE_TAC.finditer(s)]','for m in ()]')
rep('a comment in an open list is always refused','(name or last > end)','True')
rep('a comment in an open list never is','(name or last > end)','name')
rep('the first Lean decides, not the last','last = max((m.start() for m in home','last = min((m.start() for m in home')
rep('a list of names walked again at every open','for w in walked: first[w] = first[i]','first = {i: first[i]}')
rep('the first name of a list alone','if n and n.group(1) is not None and n.group(1) not in HOMES: i = n.end()','if False: i = 0')
rep('a name that begins with such a letter ends a list','n.group(1) is not None and','n.group(1) and')
rep('a comment does not end a list',r'_NEXT = re.compile(r"\s*(?:--|/-)|','_NEXT = re.compile(r"')
OW='(?!(?:open|namespace)(?!" + _NAME + r"))'; rep('an open list goes on over the next open',OW,''); rep('a name that begins with open ends a list',OW,'(?!(?:open|namespace)\\b)')
for c in (' ','\\n','\\t','(','{','⟨',',',';',':','@','.'): rep('no name after %r'%c,'_BEFORE_A_NAME = frozenset(" \\n\\t({⟨,;:@.")','_BEFORE_A_NAME = frozenset(" \\n\\t({⟨,;:@.".replace("%s", ""))'%c)
# not planted: a name after ' (that sign is part of the run already) and after " (a word that a string's end touches is a name of its own, and nothing is hidden)
for c in "→[=|-~\\#)}": rep('a name after %s'%c,'({⟨,;:@.")','({⟨,;:@." + %r)'%c)
rep('a sign asks for a name before it','if m.group(0)[0] == "#" or not','if not')
rep('a sign must end as a word does','if t[0] == "#" or t[-1] == "%")','if t[-1] == "%")')
rep('a % word must end as a word does','if t[0] == "#" or t[-1] == "%")','if t[0] == "#")')
rep('prefix not read','[TACTIC_WORD, PREFIX_WORD]','[TACTIC_WORD]')
rep('prefix read in English',r'prefix(?=\s*(?::|--|/-))','prefix')
rep('prefix, a line comment',r'(?::|--|/-))"',r'(?::|/-))"')
rep('prefix, a block comment',r'(?::|--|/-))"',r'(?::|--))"')
rep('prefix, a new line',r'prefix(?=\s*(','prefix(?=[ ]*(')
OL='_NEXT = re.compile(r"\\s*(?:--|/-)|'; HOMES=('Lean','Aesop','Mathlib'); NM='_NAME = r"[\\w.\'!?" + "'; but=lambda w: [x for x in HOMES if x!=w]
rep('open, a line comment',OL,OL.replace('--|',''))
rep('open, a block comment',OL,OL.replace('|/-',''))
rep('open, a prime in a name',NM,NM.replace("'",''))
rep('open, a ! in a name',NM,NM.replace('!','')); rep('open, a ? in a name',NM,NM.replace('?','')); rep('open, a letter that Python does not know',NM,NM.replace('" + "',']" or "'))
rep('open, a bullet is a letter',NM,NM.replace('" + "','\\u00b7" + "'))
NL=src[src.index(NM):].split('\n')[0]; assert src.count(NL)==1      # the line of the letters; the self-test names some of them too
# a range that Python's own \\w covers whole changes nothing when it goes: those are counted and not planted
SPARE=[]
for piece in re.findall(r'\\[uU][0-9a-f]+(?:-\\[uU][0-9a-f]+)?',NL):
    assert NL.count(piece)==1; a,b=(piece.split('-')*2)[:2]; a,b=(int(x[2:],16) for x in (a,b))
    if all(re.match(r'\w',chr(c)) for c in range(a,b+1)): SPARE.append(piece)
    else: rep('open, no letters '+piece,NL,NL.replace(piece,''))
assert len(SPARE)<15
ND='\\s+\\d+(?:_\\d+)*\\s+in('; rep('a number with _ refused',ND,'\\s+\\d+\\s+in('); rep('any number of the author allowed',ND,'\\s+\\d\\w*\\s+in('); rep('a number that ends in _',ND,'\\s+\\d[\\d_]*\\s+in(')
rep('no prime in a plain name',"[^\\W\\d][\\w']*(?![\\w'])","[^\\W\\d]\\w*(?![\\w'])")
rep('a prime after a number',"\\d\\w*(?![\\w'])","\\d[\\w']*(?![\\w'])")
rep('a word split in many ways',"[^\\W\\d][\\w']*(?![\\w'])","[^\\W\\d][\\w']*")
rep('a number split in many ways',"\\d\\w*(?![\\w'])","\\d\\w*")
rep('a list inside a list read again','if m.start() < end: continue','pass')
rep('names of Aesop allowed','Aesop\\.[A-Za-z]\\w*|','')
for a in ('aesop','simps','to_additive'): rep(a+' allowed','"simp", "ext",','"simp", "%s", "ext",'%a)
rep('no plain string in an attribute','|"[\\w\\s.-]*")*','|"[^\\w\\W]*")*')
rep('any string in an attribute','|"[\\w\\s.-]*")*','|"[^"]*")*')
rep('no brackets in an attribute','()\\[\\]{}-]','()-]')
rep('a line comment is plain','|(?!--)[\\s','|[\\s')
rep('a guillemet is plain',"()\\[\\]{}-]","()\\[\\]{}«»-]")
rep('a block comment is plain',"()\\[\\]{}-]","()\\[\\]{}/-]")
rep('a quote is plain in an attribute',"()\\[\\]{}-]","()\\[\\]{}'-]")
rep('no attribute is plain there','not _PLAIN_ATTRS.fullmatch(s, m.end(), i - 1)','True')
rep('_root_ stays',', _ROOT): s','): s')
rep('_root_ taken out, not blanked','return _NOT_NEWLINE.sub(" ", m.group(0))','return ""')
# the last part: configs, rules of aesop, dotted namespaces, a number with an exponent
NS='re.compile(r"namespace(?:\\s+(%s)(?![\\w\'!?])|\\s*(?:--|/-))" % "|".join(HOMES))'; AL='re.compile(r"\\b(?:%s)\\b(?!\\.)" % "|".join(HOMES))'; HO='re.compile(r"\\b(?:%s)\\b" % "|".join(HOMES))'
rep('a namespace with a point allowed',NS,NS.replace("[\\w'","[\\w.'"))
for w in HOMES:
    for n,at in (('namespace %s allowed',NS),('open: no %s after a comment',AL),('namespace: no %s after a comment',HO)): rep(n%w,at,at.replace('HOMES','%r'%but(w)))
    rep('open %s allowed'%w,'n.group(1) not in HOMES','n.group(1) not in %r'%but(w))
rep('namespace, a comment after it',NS,NS.replace('|\\s*(?:--|/-)',''))
rep('open Lean.X refused',"([\\w.'!?]*)","([\\w'!?]*)"); rep('open Lean and a sign allowed',"([\\w.'!?]*)\" + _NAME + \"*\"","(\" + _NAME + \"*)\"")
rep('open, a lemma of Lean is a namespace',AL,HO)
EXP='    if k > 1 and s[k - 1] == "." and s[k] in "eE" and s[k + 1:k + 2] in _DIGITS and s[k - 2] in _DIGITS: return False'
rep('an exponent starts a name',EXP,'    if False: return False')
for n,a,b in (('no E','in "eE"','in "e"'),('no e','in "eE"','in "E"'),('any letter is an exponent','s[k] in "eE" and ',''),('no digit asked after e','s[k + 1:k + 2] in _DIGITS and ',''),('no digit asked before the point',' and s[k - 2] in _DIGITS',''),('no point asked','s[k - 1] == "." and ','')):
    assert EXP.count(a)==1; rep('exponent: '+n,EXP,EXP.replace(a,b))
rep('configs not read','_CONFIG.finditer(s)','[]')
CF='config(?=\\s*(?::=|--|/-))'
rep('the word config refused',CF,'config')
rep('config, no line comment',CF,CF.replace('|--','')); rep('config, no block comment',CF,CF.replace('|/-',''))
rep('simp_config allowed','(?:simp_)?config','config')
CL='for m in _CONFIG.finditer(s) if not _in_a_name(s, m.start())'
rep('a longer name is a config',CL,'for m in _CONFIG.finditer(s)')
rep('a field called config refused at a comment',CL,'for m in _CONFIG.finditer(s) if not _in_a_name(s, m.start(), field=False)')
OP='(?:%s)(?=\\s*(?::=|--|/-))'
rep('option words refused in English',OP,OP[:OP.index('(?=')])
rep('option, no line comment',OP,OP.replace('|--','')); rep('option, no block comment',OP,OP.replace('|/-',''))
rep('an option after a point is a name','_OPTION.finditer(s) if not _in_a_name(s, m.start(), field=False)','_OPTION.finditer(s) if not _in_a_name(s, m.start())')
rep('a longer name is an option','_OPTION.finditer(s) if not _in_a_name(s, m.start(), field=False)','_OPTION.finditer(s)')
RT='if end in adds or (s.startswith("/-", end) and last > end)]'
rep('aesop add allowed',RT,'if s.startswith("/-", end) and last > end]')
rep('a comment in a comment always refused',RT,'if end in adds or s.startswith("/-", end)]')
rep('a comment in a comment never refused',RT,'if end in adds]')
rep('add refused without aesop','if _AESOP.search(s): hits','if True: hits')
BL='re.compile(r"\\s+|%s" % _PLAIN_COMMENT)'
rep('add, no line comment','elif n < len(lines): i = lines[n]','elif False: i = 0'); rep('add, no block comment',BL,'re.compile(r"\\s+")'); rep('add, no blank',BL,BL.replace('\\s+|',''))
rep('a line of comment read again at every bracket','if s.startswith("--", i) else len(lines)','if (s.startswith("--", i) and sum(1 for c in s[i:] if c) >= 0) else len(lines)')
rep('a line of comment ends one line on','bisect.bisect_right(lines, i)','(bisect.bisect_right(lines, i) + 1)')
rep('a text walked again at every bracket','for w in walked: ends[w] = ends[i]','ends = {i: ends[i]}')
rep('any comment is a comment in a comment','_PLAIN_COMMENT = r"/-(?:(?!/-|-/)[\\s\\S])*-/"','_PLAIN_COMMENT = r"/-(?!)"')
rep('Nat.add is add','(?<![\\w.])add(','\\badd('); rep('add_x is add',"_ADD = re.compile(r\"(?<![\\w.])add(?![\\w.'!?])\")",'_ADD = re.compile(r"(?<![\\w.])add")')
for a in re.findall(r'"([^"]+)"',src[src.index('ALLOWED_ATTRS = {'):src.index('}\n_ATTR_HEAD')]):
    k=src.index('ALLOWED_ATTRS = {'); e=src.index('}\n_ATTR_HEAD'); M.append(('allowed attr %s dropped'%a,src[:k]+re.sub(r'"%s",? ?'%re.escape(a),'',src[k:e],count=1)+src[e:]))
# ADDENDUM 2: every option by its name, native evaluation, the tactic built by hand, the brackets
k=src.index('VALUED = ('); e=src.index(').split()',k); names=src[k:e].replace('"','').split()[3:]; assert len(names)==184
for a in names:
    seg=re.sub(r'(?<=["\s])%s '%re.escape(a),'',src[k:e],count=1); assert seg!=src[k:e]; M.append(('option %s'%a,src[:k]+seg+src[e:]))
rep('options not read','for p, w in _values_given(s) if p not in taken','for p, w in ()')
rep('an option twice',' for p, w in _values_given(s) if p not in taken',' for p, w in _values_given(s)')
rep('an option once for each bracket','hits += sorted({(p, w) for p, w in _values_given(s) if p not in taken})','hits += [(p, w) for p, w in _values_given(s) if p not in taken]')
NM2='_NAMED = re.compile(r"(%s)(?=\\s*(?::=|--|/-))"'
rep('an option with no value',NM2,NM2.replace('(?=\\s*(?::=|--|/-))',''))
rep('value, no line comment',NM2,NM2.replace('|--','')); rep('value, no block comment',NM2,NM2.replace('|/-','')); rep('value, no blank before the sign',NM2,NM2.replace('\\s*',''))
GV='_GIVEN = re.compile(r"(?:[\\w\'!?]+\\.)*" + _NAMED.pattern)'
rep('no path to an option',GV,'_GIVEN = _NAMED'); rep('a path of one step',GV,GV.replace(')*"',')?"')); rep('a path with no prime',GV,GV.replace("\\w'!?","\\w"))
rep('an option anywhere, no bracket asked','    for p, end in _brackets(s):\n        if end not in found','    for p, end in [(m.start(), m.start()) for m in _NAMED.finditer(s)]:\n        if end not in found')
rep('a comment in a comment, options never','        elif s.startswith("/-", end) and last > end: yield p, "(/-"\n','')
rep('a comment in a comment, options always','elif s.startswith("/-", end) and last > end','elif s.startswith("/-", end)')
rep('the first option decides',"last = max((m.start() for m in _NAMED","last = min((m.start() for m in _NAMED")
rep('an option read again at every bracket','if end not in found: found[end] = _GIVEN.match(s, end)','found[end] = _GIVEN.match(s, end)')
NV='(?:native_decide|reduceBool|reduceNat|ofReduceBool|ofReduceNat|\\\\+native)(?![A-Za-z0-9_!?\'])'.replace('\\\\','\\')
for a in ('native_decide|','reduceBool|','reduceNat|','ofReduceBool|','ofReduceNat|','|\\+native'): assert NV.count(a)==1; rep('native: no '+a.strip('|'),NV,NV.replace(a,''))
rep('native: a longer word',NV,NV[:-len("(?![A-Za-z0-9_!?'])")])
rep('native: not after a point',"_NATIVE.finditer(s) if m.group(0)[0] == \"+\" or not _in_a_name(s, m.start(), field=False)","_NATIVE.finditer(s) if m.group(0)[0] == \"+\" or not _in_a_name(s, m.start())")
rep('native: any longer name',"_NATIVE.finditer(s) if m.group(0)[0] == \"+\" or not _in_a_name(s, m.start(), field=False)","_NATIVE.finditer(s)")
BH="_BY_HAND = re.compile(r\"(?:autoParam|T?Syntax)(?![A-Za-z0-9_!?'])\")"
rep('by hand: no autoParam',BH,BH.replace('autoParam|','')); rep('by hand: no Syntax',BH,BH.replace('T?Syntax','TSyntax')); rep('by hand: no TSyntax',BH,BH.replace('T?Syntax','Syntax'))
rep('by hand: not after a point',"_BY_HAND.finditer(s) if not _in_a_name(s, m.start(), field=False)","_BY_HAND.finditer(s) if not _in_a_name(s, m.start())"); rep('by hand: any longer name',"_BY_HAND.finditer(s) if not _in_a_name(s, m.start(), field=False)","_BY_HAND.finditer(s)")
from concurrent.futures import ThreadPoolExecutor
c=run(src)
if c[0] or c[1]: sys.exit('CONTROL: the screen as it is fails its own self-test, so no mutant can be judged: %s'%c[1][:2])
print('CONTROL: the screen as it is passes')
k=0; surv=[]
with ThreadPoolExecutor(os.cpu_count() or 8) as ex: R=list(ex.map(lambda x: run(x[1]),M))
for (n,t),(rc,f,err) in zip(M,R):
    if rc and f: k+=1
    elif rc: surv.append((n,'CRASH '+err[-80:]))
    else: surv.append((n,'survives'))
    if not n.startswith(('allowed attr','option ')): print('%-28s %s'%(n,'KILLED by %d: %s'%(len(f),f[0][5:70]) if f else surv[-1][1]))
print('mutants',len(M),'killed',k,'not killed',[s for s in surv])
