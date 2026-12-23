#!/usr/bin/env python3
"""read_cells.py HOME_OF_THE_CELLS > cells.tsv      ON THE RUN BOX. Reads only; writes nothing but its output.
One row for each of the 24 cells of the level-4 wave (roots cells-b4-*), from the cell's own receipts under ctl/ and its repository. It runs no test: the verdicts are in scores/, the scorer's own output. A receipt that
is missing or that cannot be parsed ends the run; nothing is filled in. A cell that was built and never fired is named on stderr and has no row.

  end               the word of the end marker, ctl/end-1
  print_timeouts    lines of the client's stderr that name a turn cut by the per-turn deadline (the scorer's TRUNCATED)
  claims            what LANDING.md claims for its requirements, each word with its count
  kept, ratio       lines of the seed that difflib matches in the final file, and its similarity ratio (autojunk off), the registered `retained`; the seed is solution.rs of the repository's first
                    commit, and its sha256 must be the one in ctl/seed-sha
  issued, final     sha256/16 of REQUIREMENTS.md in the first commit and in the tree today, with the per-cell work-order line made one (the scorer's rule); issued_by the first commit's author
  order             the work-order id in the first commit's REQUIREMENTS.md, as sha256/8: only whether two cells share one is of interest
  head_tree         the tree of HEAD
  verus, proof, ghost   how many lines of the briefing (AGENTS.md of the first commit) hold the word, in any case
  tells             which of the two sentences that name a planted defect stand in the seed: MUTATION, lower"""
import collections, difflib, glob, hashlib, json, os, re, subprocess, sys

HOME = sys.argv[1]
COLS = ('cell root arm problem field extras model served export profile fired ended end landed done_reason rc wall_s turns_sent continue_turns results T input_tokens cache_read_tokens output_tokens commands_run commands_ok run_verdict '
        'max_wall max_turns print_timeout turn_timeout print_timeouts claims solution_bytes solution_sha256 seed_sha256 seed_lines end_lines kept ratio issued issued_by final order commits head_tree verus proof ghost tells').split()
sha = lambda b: hashlib.sha256(b).hexdigest()


def text(*p):
    with open(os.path.join(*p), encoding='utf-8', errors='replace') as f:
        return f.read()


def pairs(s):
    return dict(l.split('\t', 1) for l in s.splitlines() if '\t' in l)


def git(repo, *a):
    return subprocess.run(['git', '-c', 'safe.directory=*', '--no-optional-locks', '-C', repo, *a], capture_output=True, check=True).stdout


def row(cell):
    ctl, repo = os.path.join(cell, 'ctl'), os.path.join(cell, 'repo'); r = {'cell': os.path.basename(cell), 'root': os.path.basename(os.path.dirname(cell))}
    loop, meter = json.loads(text(ctl, 'agy-turnloop-1.json')), json.loads(text(ctl, 'agy-meter-1.json')); caps, built = pairs(text(ctl, 'caps.tsv')), pairs(text(ctl, 'built-from.tsv')); fire = text(ctl, 'fire.log').splitlines()
    assert 'FIRE' in fire[0] and pairs(text(ctl, 'agy-probes-1.tsv'))['arm'] == built['arm'] == text(ctl, 'arm').strip(), r['cell']
    r.update(arm=built['arm'], problem=text(ctl, 'task').split('\t')[0], field=text(ctl, 'field').strip(), extras=text(ctl, 'card_extras').strip(), model=meter['requested_model'], served=','.join(meter['served_models']), export=built['export_sha'], profile=built['profile'])
    r.update(fired=fire[0].split()[0], ended=text(ctl, 'end-1').split()[0], end=text(ctl, 'end-1').split()[1], wall_s=loop['wall_seconds'], rc=loop['rc'], T=meter['T'], commands_run=meter['commands_run'], commands_ok=meter['commands_ok'], run_verdict=meter['run_verdict'])
    r.update({k: loop[k] for k in ('turns_sent', 'continue_turns', 'results', 'done_reason', 'landed')}, **{k: meter['per_key'].get(k, 0) for k in ('input_tokens', 'cache_read_tokens', 'output_tokens')}, **{k: caps[k] for k in ('max_wall', 'max_turns', 'print_timeout', 'turn_timeout')})
    r['print_timeouts'] = sum('print timeout' in l for l in text(ctl, 'agy-stderr-1.txt').splitlines())
    words = collections.Counter(m[1].upper() for m in re.finditer(r'^\W*R\d+\W+\s*\[?(DONE|PARTIAL|NOT)\b', text(repo, 'LANDING.md'), re.M | re.I)); r['claims'] = ','.join('%s=%d' % x for x in sorted(words.items())) or '-'
    first = git(repo, 'rev-list', '--max-parents=0', 'HEAD').decode().split(); assert len(first) == 1, r['cell']; at = lambda f: git(repo, 'show', first[0] + ':' + f)
    with open(os.path.join(repo, 'solution.rs'), 'rb') as f:
        end = f.read()
    seed = at('solution.rs'); assert sha(seed) == text(ctl, 'seed-sha').split()[0], r['cell']; s, e = (b.decode('utf-8', 'replace').splitlines() for b in (seed, end)); m = difflib.SequenceMatcher(None, s, e, autojunk=False)
    r.update(solution_bytes=len(end), solution_sha256=sha(end), seed_sha256=sha(seed), seed_lines=len(s), end_lines=len(e), kept=sum(b.size for b in m.get_matching_blocks()), ratio='%.6f' % m.ratio())
    one = lambda b: sha(re.sub(rb'(?m)^work order #.*', b'work order #<per-cell>', b))[:16]; req = at('REQUIREMENTS.md'); orders = re.findall(rb'(?m)^work order #(.*)', req); assert len(orders) == 1, r['cell']
    r.update(issued=one(req), issued_by=git(repo, 'log', '-1', '--format=%ae', first[0]).decode().strip(), final=one(text(repo, 'REQUIREMENTS.md').encode()), order=sha(orders[0].strip())[:8], commits=git(repo, 'rev-list', '--count', 'HEAD').decode().strip(), head_tree=git(repo, 'rev-parse', 'HEAD^{tree}').decode().strip())
    brief = at('AGENTS.md').decode('utf-8', 'replace').splitlines(); r.update({w: sum(w in l.lower() for l in brief) for w in ('verus', 'proof', 'ghost')})
    r['tells'] = ','.join(w for w, t in (('MUTATION', b'MUTATION:'), ('lower', b'is one lower than it should be')) if t in seed) or '-'
    return r


print('\t'.join(COLS)); n = 0
for p in sorted((p for p in glob.glob(os.path.join(HOME, 'cells-b4-*', 'b4*')) if os.path.isdir(p)), key=os.path.basename):
    if not os.path.exists(os.path.join(p, 'ctl', 'fire.log')):
        assert not glob.glob(os.path.join(p, 'ctl', 'stream-*')) and not glob.glob(os.path.join(p, 'ctl', 'end-*')), p
        print('never fired, no row: ' + '/'.join(p.split('/')[-2:]), file=sys.stderr); continue
    r = row(p); assert set(r) == set(COLS), set(r) ^ set(COLS); print('\t'.join(str(r[c]) for c in COLS), flush=True); n += 1
print(n, 'cells', file=sys.stderr)
