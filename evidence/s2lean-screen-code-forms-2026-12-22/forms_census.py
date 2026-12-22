#!/usr/bin/env python3
"""forms_census.py BASE...: which forms that run code during elaboration do the scored S2-Lean bodies use? READ-ONLY.
Axis 1, needles: the substring `simproc` (every form of the family in Lean v4.27.0 holds it) and other names such code needs, in the
raw bytes and in the JSON-decoded text of every *bodies.json, and in the bytes of every canonical.lean.
Axis 2, the bodies describe themselves: every distinct attribute content (`@[...]`), and every distinct word that starts a line at column 0,
taken from the comment- and string-stripped decoded bodies (the strip of the screen before this change; the present one strips nothing), with counts. No list of ours decides what is printed."""
import collections, importlib.util, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
def mod(n, f):
    s = importlib.util.spec_from_file_location(n, os.path.join(HERE, f)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
C = mod("mf", "metaforms_census.py"); SCR = mod("scr", "screen_before.py")
NEEDLES = ["simproc", "Simproc", "Simp.Step", "by_elab", "run_meta", "NormNumExt", "PositivityExt", "evalTactic", "elabTerm", "eval%", "register_",
           "Lean.", "open Lean", "MetaM", "CoreM", "TacticM", "Elab", "Syntax", "Expr", "polyrith", "bv_decide", "native_decide"]
def main(bases):
    # control: a planted body is seen by both axes
    p = 'theorem a : True := trivial\n@[simp, norm_num f _] def g := 1\nsimproc_decl h (f _) := fun _ => do return .continue\n-- simproc in a comment'
    s = SCR.strip(p); at = re.findall(r'@\[([^\]]*)\]', s); w = re.findall(r'(?m)^([^\s]+)', s)
    ok = p.count('simproc') == 2 and s.count('simproc') == 1 and at == ['simp, norm_num f _'] and 'simproc_decl' in w
    print('CONTROL both axes see the plant:', ok)
    if not ok: return 2
    roots = []
    for b in bases:
        f, _ = C.discover(os.path.realpath(b)); roots += [r for r in f if r not in roots]
        print('BASE', C.short(b), 'roots', len(f))
    nb = nc = no = chars = 0; raw = collections.Counter(); dec = collections.Counter(); st = collections.Counter(); can = collections.Counter()
    attrs = collections.Counter(); words = collections.Counter(); where = collections.defaultdict(set); cls = collections.Counter()
    for r in roots:
        eps, bodies, other, canon = C.files_of(r, {x for x in roots if x != r})
        nb += len(bodies); no += len(other); nc += len(canon)
        for b in bodies:
            ck = os.path.join(os.path.dirname(b), 'check.json')
            cls[json.load(open(ck)).get('class') if os.path.exists(ck) else 'NO-CHECK'] += 1
        for b in bodies + other:
            t = open(b, 'rb').read()
            o = json.loads(t); L = list(C.strings(o)); chars += sum(map(len, L))
            for n in NEEDLES:
                k = t.count(n.encode()); raw[n] += k; k2 = sum(x.count(n) for x in L); dec[n] += k2
                k3 = sum(SCR.strip(x).count(n) for x in L); st[n] += k3
                if k or k2: where[n].add(C.short(b))
            for x in L:
                y = SCR.strip(x)
                attrs.update(a.strip() for a in re.findall(r'@\[([^\]]*)\]', y)); words.update(re.findall(r'(?m)^([^\s]+)', y))
        for c in canon:
            t = open(c, 'rb').read()
            for n in NEEDLES: can[n] += t.count(n.encode())
    print(f'READ roots {len(roots)} · bodies.json {nb} · other *bodies.json {no} · canonical.lean {nc} · decoded characters {chars}')
    print('CLASSES of the scored bodies', dict(cls))
    print('%-14s %6s %8s %9s %9s' % ('needle', 'raw', 'decoded', 'stripped', 'compiled'))
    for n in NEEDLES:
        print('%-14s %6d %8d %9d %9d' % (n, raw[n], dec[n], st[n], can[n]), '  '.join(sorted(where[n])[:3]))
    print('ATTRIBUTES in the stripped bodies:', dict(attrs.most_common()))
    print('WORDS at column 0 in the stripped bodies:', len(words), 'distinct'); print(' '.join(f'{w}:{k}' for w, k in words.most_common(400) if re.match(r'[#@A-Za-z_]', w)))
    return 0
sys.exit(main(sys.argv[1:]))
