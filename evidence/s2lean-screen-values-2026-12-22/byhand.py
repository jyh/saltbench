"""byhand.py BASE...: does a landed S2-Lean body build a piece of syntax by hand, or name what does? READ-ONLY. The way of q36 to q39 needs one of these.
It wants metaforms_census.py of ../s2lean-screen-code-forms-2026-12-22/ beside it, for the discovery of the roots."""
import collections, importlib.util, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); s = importlib.util.spec_from_file_location("mf", H + "/metaforms_census.py"); C = importlib.util.module_from_spec(s); s.loader.exec_module(C)
RX = re.compile(r"\.\s*(?:node|atom|ident|missing)(?![\w'])|mk(?:Node|Atom|Ident|NullNode|OptionalNode|SepArray)|SourceInfo|SyntaxNode|autoParam|T?Syntax(?![\w'])|:=\s*by\b[^\n]{0,40}\)\s*:|_tac\"|tacticSeq")
plant = open(H + "/writes/q39_inferred_library.lean", encoding="utf-8").read(); print("CONTROL the planted form is seen:", len(RX.findall(plant)), "times"); assert RX.search(plant)
roots = []
for b in sys.argv[1:]:
    f, _ = C.discover(os.path.realpath(b)); roots += [r for r in f if r not in roots]
n = 0; hit = collections.Counter(); seen = set()
for r in roots:
    eps, bodies, other, canon = C.files_of(r, {x for x in roots if x != r})
    for p in bodies + other:
        if p in seen: continue
        seen.add(p); o = json.load(open(p, encoding="utf-8")); n += 1
        for k, v in (o.items() if isinstance(o, dict) else []):
            if isinstance(v, str):
                for m in RX.finditer(v): hit[m.group(0)] += 1; print("HIT", C.short(p), k, repr(v[max(0, m.start() - 40):m.end() + 30]))
print("body files", n, "roots", len(roots), "hits", dict(hit))
