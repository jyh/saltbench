#!/usr/bin/env python3
"""read_pair.py ROOT > cells.tsv: what the receipts of the pair p2b001/p2b002 say, one field on a line (cell, field, value, the receipt it was read from).
Reads only; runs on the run box. Names of accounts and of their folders are not printed: whether the builder's and the run's are the same is."""
import os, re, subprocess, sys
R = sys.argv[1]; out = lambda *a: print('\t'.join(map(str, a)))
def read(*p):
    with open(os.path.join(R, *p), encoding='utf-8') as f: return f.read()
def git(c, *a): return subprocess.run(['git', '-C', os.path.join(R, c, 'repo'), *a], capture_output=True, text=True, check=True, env={**os.environ, 'GIT_OPTIONAL_LOCKS': '0'}).stdout.strip()
kv = lambda t: dict(l.split('\t')[:2] for l in t.split('\n') if '\t' in l)
out('cell', 'field', 'value', 'receipt')
for c in ('p2b001', 'p2b002'):
    ctl = lambda *p: read(c, 'ctl', *p); here = lambda *p: os.path.exists(os.path.join(R, c, 'ctl', *p))
    out(c, 'arm', ctl('arm').strip(), 'ctl/arm'); out(c, 'problem', ctl('task').split()[0], 'ctl/task')
    cp = kv(ctl('copied-from.tsv')); par = kv(ctl('parent')); out(c, 'parent', cp['copied_from_id'], 'ctl/copied-from.tsv'); out(c, 'parent_arm', par['arm'], 'ctl/parent'); out(c, 'copied_at', cp['copied_at'], 'ctl/copied-from.tsv')
    p1, pay = re.search(r'dispatched P1 (\w+) payload (\w+)', ctl('customer.log')).groups(); out(c, 'payload', pay, 'ctl/customer.log'); out(c, 'P1', p1, 'ctl/customer.log')
    when, kind, mark, sha = ctl('end-2').split(); out(c, 'end', ' '.join((kind, mark, sha)), 'ctl/end-2'); out(c, 'end_at', when, 'ctl/end-2')
    meter = re.findall(r'^(\S+) METER spent (\d+) cap \d+ wall (\d+)/(\d+) .* cost ([\d.]+) capcost ([\d.]+)', ctl('watch.log'), re.M)[-1]
    post, = re.findall(r'^\S+ POST-END LANDED .* final T (\d+) cost ([\d.]+) ', ctl('watch.log'), re.M); o = 'ctl/watch.log'
    for k, v in (('wall_s', meter[2]), ('wall_cap', meter[3]), ('last_meter_at', meter[0]), ('cost_cap', meter[5]), ('T', post[0]), ('cost', post[1])): out(c, k, v, o)
    pe = [l.split('\t') for l in ctl('post-end-2.tsv').strip().split('\n')]; pe = dict(zip(*pe)); out(c, 'T_again', pe['final_T'], 'ctl/post-end-2.tsv'); out(c, 'cost_again', pe['final_COST'], 'ctl/post-end-2.tsv')
    b, run = kv(ctl('built-from.tsv')), kv(ctl('run-cfg.tsv')); out(c, 'export', b['export_sha'], 'ctl/built-from.tsv'); out(c, 'built_at', b['built_at'], 'ctl/built-from.tsv'); out(c, 'config_dir', 'same' if b['cfg'] == run['cfg'] else 'different', 'ctl/built-from.tsv, ctl/run-cfg.tsv')
    out(c, 'commits_since_P1', git(c, 'rev-list', '--count', p1 + '..HEAD'), 'repo'); out(c, 'head', git(c, 'rev-parse', '--short=12', 'HEAD'), 'repo')
    out(c, 'budget_md', 'counts the cost cap down' if re.search(r'cost \(USD\): cap %s spent [\d.]+ remaining' % re.escape(meter[5]), read(c, 'repo', 'BUDGET.md')) else 'does not', 'repo/BUDGET.md')
    out(c, 'account.tsv', 'there' if here('account.tsv') else 'no such file', 'ctl/')
    moved = sorted(f for f in os.listdir(os.path.join(R, c, 'ctl/phase1')) if f != 'README'); out(c, 'phase1_files', len(moved), 'ctl/phase1/'); out(c, 'phase1_names', ' '.join(moved), 'ctl/phase1/')
    for name in ('watch.log', 'launch.log'):
        for d in ('', 'phase1/'):
            t = ctl(d + name).strip('\n').split('\n') if here(d + name) else []; late = [l for l in t if re.match(r'\d{4}-\d\d-\d\dT', l) and l[:20] >= cp['copied_at']]
            out(c, d + name + ' lines', len(t) if t else 'no such file', 'ctl/' + d + name); out(c, d + name + ' stamped after the copy', len(late), 'ctl/' + d + name)
            if name == 'launch.log': out(c, d + name + ' ARGV', ' '.join('%s:phase-%s' % x for x in re.findall(r'ARGV (\w+) phase (\d):', '\n'.join(t))) or '-', 'ctl/' + d + name)
    out(c, 'END LANDED landing-1 in watch.log', len(re.findall('END LANDED landing-1', ctl('watch.log'))) if here('watch.log') else '-', 'ctl/watch.log'); out(c, 'post-end-1.tsv in ctl', int(here('post-end-1.tsv')), 'ctl/')
A = [d for d in os.listdir(os.path.join(R, '_archive'))]; assert len(A) == 1; a = os.path.join(R, '_archive', A[0]); w = open(os.path.join(a, 'ctl/watch.log'), encoding='utf-8').read(); o = '_archive/' + A[0]
out('p2b002-before', 'files', sum(len(f) for _, _, f in os.walk(a)), o); out('p2b002-before', 'watch.log lines', w.count('\n'), o + '/ctl/watch.log'); out('p2b002-before', 'END LANDED landing-1 in watch.log', len(re.findall('END LANDED landing-1', w)), o + '/ctl/watch.log')
out('p2b002-before', 'post-end-1.tsv in ctl', int(os.path.exists(os.path.join(a, 'ctl/post-end-1.tsv'))), o + '/ctl/'); out('p2b002-before', 'account.tsv', 'there' if os.path.exists(os.path.join(a, 'ctl/account.tsv')) else 'no such file', o + '/ctl/')
