"""first_run.py [STATE]: made answers.tsv on the run box, where the S2-Rust episodes' folders are. It reads only, and prints one table.

For each plain episode that ran the referee: the tokens that it had spent when it started its first run of the referee, when it started the first run that ended with rc 0
(both by the clock of the wrapper's log, rt.log, against the clock of the transcript), and when the first answer with a result line and the first one with 0 errors came
back (by the text of the transcript); what its commands had written of `assume(` and `admit(` by its first run with rc 0;
the size of the file that it left, how many `assume(` the checker found in that, and every line of results that it was shown, as verified/errors.
A message of the model counts once, by its id, with the four kinds of token that the meter counts: over the whole transcript that is the manifest's metered_sum, and the program stops if not."""
import calendar, glob, json, os, re, sys, time
KINDS = ('input_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens', 'output_tokens')
LINE = re.compile(r'verification results:: (\d+) verified, (\d+) errors'); TRUST = re.compile(r'\b(?:assume|admit)\s*\(')
at = lambda s: calendar.timegm(time.strptime(s[:19], '%Y-%m-%dT%H:%M:%S'))
print('\t'.join('episode class metered_sum model_calls runs first_run_rc first_run_tokens clean_run clean_run_tokens first_line_tokens clean_line_tokens trust_inputs_before_clean trust_inputs trust_text delivered_bytes assumes_at_the_end lines'.split()))
for d in sorted(glob.glob(os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else '~/bench-rust/state') + '/ep-*')):
    if not all(os.path.exists(os.path.join(d, f)) for f in ('manifest.json', 'session.jsonl', 'rt.log')): continue
    with open(os.path.join(d, 'manifest.json')) as f: man = json.load(f)
    with open(os.path.join(d, 'rt.log'), errors='replace') as f: log = [l.rstrip('\n').split('\t') for l in f]
    with open(os.path.join(d, 'check.json')) as f: check = json.load(f)
    if man.get('arm') != 'a0' or str(man.get('termination', '')).startswith('DRYEXEC'): continue
    starts, ends = [at(l[0]) for l in log if l[1:2] == ['START']], [int(l[2][3:]) for l in log if l[1:2] == ['END']]
    if not starts: continue
    assert len(starts) == len(ends), d
    seen, spent, first, clean, trust, said = {}, 0, None, None, [], []
    with open(os.path.join(d, 'session.jsonl'), errors='replace') as f:
        for l in f:
            try: r = json.loads(l)
            except ValueError: continue
            m = r.get('message') or {}; u = m.get('usage') or {}; i = m.get('id')
            if u and i and i not in seen: spent += sum(u.get(k) or 0 for k in KINDS); seen[i] = (at(r['timestamp']), spent)
            for b in m.get('content') if isinstance(m.get('content'), list) else []:
                if b.get('type') == 'tool_use':
                    s = json.dumps(b.get('input') or {}); w = TRUST.findall(s)
                    if w: trust.append((at(r['timestamp']), re.sub(r'\s+', ' ', re.search(r'.{0,60}\b(?:assume|admit)\s*\(.{0,30}', s)[0].replace('\\n', ' '))))
                elif b.get('type') == 'tool_result':
                    c = b.get('content'); t = c if isinstance(c, str) else json.dumps(c)
                    for v, e in LINE.findall(t):
                        said.append(v + '/' + e); first = first or spent; clean = clean or (spent if e == '0' else None)
    assert spent == man['metered_sum'], (d, spent, man['metered_sum'])
    before = lambda t: max(v for s, v in seen.values() if s <= t); k = ends.index(0) if 0 in ends else None
    held = [x for x in trust if k is not None and x[0] <= starts[k]]
    print('\t'.join(str('-' if x is None else x) for x in (os.path.basename(d), man.get('check_class'), spent, len(seen), len(starts), ends[0], before(starts[0]), None if k is None else k + 1, None if k is None else before(starts[k]), first, clean, len(held), len(trust), held[-1][1] if held else None, os.path.getsize(os.path.join(d, 'agent_task.rs')), sum('assume(' in x for x in check.get('screen_violations') or []), ' '.join(said))))
