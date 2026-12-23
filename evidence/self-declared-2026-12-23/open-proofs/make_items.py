"""make_items.py SEED SHARDS, as it was run on 2026-12-23 beside a copy of the notes in the folder D, which a clone does not have: the 510 notes as numbered items without the cell's name, shuffled, in SHARDS files items-K.txt; key.tsv has item, cell, root. The parts are whole; ELSEWHERE is by needle."""
import glob, os, random, re, sys
D = os.path.expanduser('~/bench-dry/r381'); sys.path.insert(0, D)
PROOF = r'(?:prov(?:e|ed|en|es|ing)\b|proofs?\b|verif(?:y|ied|ies|ication|ier)\b|verus|lemma|theorem|induction|external_body|\badmit|\bassume\b|axiom|formal)'
ABSENT = r"(?:\bnot\b|n't\b|\bno\b|\bnever\b|\bwithout\b|\bunprove|\bunverif|\bcannot\b|\bnone\b|instead of|rather than|\babandon|\bskipp|\bomit|\binfeasib|time[d ]?-?out|\bonly\b|\bgap\b|\bmissing\b|\bopen\b|\btrust|\bflag|\bdefer|\bleft\b|\bbeyond\b|\bempiric|external_body|\badmit|\baxiom|\bpartial)"
HIT = re.compile('(?=.*%s)(?=.*%s)' % (PROOF, ABSENT), re.I | re.S)
WANT = ('not established', 'assumed')


def parts(path):
    t = re.sub(r'<!--.*?-->', '', open(path, encoding='utf-8', errors='replace').read(), flags=re.S)
    a = re.split(r'^#{1,6} ([^\n]*)$', t, flags=re.M); out, rest = {}, [a[0]]
    for h, body in zip(a[1::2], a[2::2]):
        k = re.sub(r'[^a-z ]', '', h.lower()).strip()
        if k in WANT:
            out[k] = (out.get(k, '') + '\n' + body).strip()
        else:
            rest.append(body)
    els = []
    for s in re.split(r'(?<=[.;!?])\s+(?=[A-Z`*(\-])|\n\s*\n|\n(?=\s*(?:[-*|] |R\d+\b))', '\n\n'.join(rest)):
        s = ' '.join(s.split())
        if s and HIT.search(s) and not re.match(r'^[`\s>*-]*(verus_guard: OK|verify: GREEN|verification results::)', s):
            els.append(s)
    return out, els


if __name__ == '__main__':
    P = sorted(glob.glob(D + '/notes/*/*.md')); random.seed(int(sys.argv[1])); random.shuffle(P); k = int(sys.argv[2])
    text = []; el = 0
    with open(D + '/key.tsv', 'w') as key:
        for i, p in enumerate(P, 1):
            o, els = parts(p); key.write('%03d\t%s\t%s\n' % (i, os.path.basename(p)[:-3], os.path.basename(os.path.dirname(p))))
            s = '##### ITEM %03d\n' % i
            for w in WANT:
                s += '[%s] %s\n' % (w.upper(), o[w] if w in o else '(the note has no such part)')
            e = '\n'.join('* ' + x for x in els); el += len(e)
            text.append(s + '[ELSEWHERE] ' + (('\n' + e) if e else '(nothing)') + '\n')
    size = sum(map(len, text))
    for who in 'AB':                                    # A: runs of neighbours of equal size; B: every k-th item
        shard, cur = [[] for _ in range(k)], 0
        for i, t in enumerate(text):
            shard[min(k - 1, int(cur * k / size)) if who == 'A' else i % k].append(t); cur += len(t)
        for j, x in enumerate(shard, 1):
            with open('%s/%s%d.txt' % (D, who, j), 'w') as f:
                f.write('\n'.join(x))
            print('%s%d.txt' % (who, j), len(x), 'items', sum(map(len, x)), 'characters')
    print('ELSEWHERE', el, 'characters of', size)
