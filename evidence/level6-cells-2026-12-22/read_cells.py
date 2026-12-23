#!/usr/bin/env python3
"""read_cells.py HOME_OF_THE_CELLS [cell ...] > cells.tsv      ON THE RUN BOX. Reads only; writes nothing but its output.
One row for each cell of level 6 (series l6v, and the sentry cell l6uspq01), from the cell's own receipts under ctl/ and its repository. It
runs no test: the verdicts are in scores.tsv. A receipt that is missing or that cannot be parsed ends the run; nothing is filled in. A cell that was built and never fired
is named on stderr and has no row.

  sockets         how many unix sockets are left under tmp/ today (nobody has cleaned these folders)
  end             the word of the end marker, ctl/end-1
  print_timeouts  lines of the client's stderr that name a turn cut by the per-turn deadline (the scorer's TRUNCATED)
  not_done        requirements that the cell's own LANDING.md claims as anything but DONE (the scorer's SELF-NOT), and the words it used
  solution_is     `start` if solution.rs is byte for byte the file that the cell began with, else `changed`
  kept, ratio     brownfield: lines of the seed that difflib matches in the final file, and its similarity ratio (autojunk off), the
                  registered `retained`. The seed is the file of the repository's first commit; its sha256 must be the one in ctl/seed-sha
  requirements    is REQUIREMENTS.md named in the cell's stream (the control of the withheld-access census)
  tree_name       lines of the stream that hold the name of the withheld tree"""
import difflib, glob, hashlib, json, os, re, stat, subprocess, sys

HOME = sys.argv[1]; ONLY = set(sys.argv[2:]); TREE = 'referee-posthoc-2026-09-09'
COLS = ('cell root arm problem field extras model fired ended turns_sent continue_turns results done_reason landed persist_sent wall_s rc T input_tokens cache_read_tokens output_tokens commands_run commands_ok run_verdict '
        'P_DELIVERY P_PERSIST P_ANYWHERE token_scan end sockets landing_md solution_bytes solution_sha256 solution_is print_timeouts not_done not_words max_wall max_turns print_timeout turn_timeout requirements tree_name '
        'seed_sha256 seed_lines end_lines kept ratio').split()


def text(*p):
    with open(os.path.join(*p), encoding='utf-8', errors='replace') as f:
        return f.read()


def pairs(s):
    return dict(l.split('\t', 1) for l in s.splitlines() if '\t' in l)


def git(repo, *a):
    return subprocess.run(['git', '-c', 'safe.directory=*', '--no-optional-locks', '-C', repo, *a], capture_output=True, check=True).stdout


def row(cell):
    ctl, repo = os.path.join(cell, 'ctl'), os.path.join(cell, 'repo'); r = {'cell': os.path.basename(cell), 'root': os.path.basename(os.path.dirname(cell))}
    loop, meter = json.loads(text(ctl, 'agy-turnloop-1.json')), json.loads(text(ctl, 'agy-meter-1.json')); probes, caps = pairs(text(ctl, 'agy-probes-1.tsv')), pairs(text(ctl, 'caps.tsv')); fire = text(ctl, 'fire.log').splitlines()
    r.update(arm=text(ctl, 'arm').strip(), problem=text(ctl, 'task').split('\t')[0], field=text(ctl, 'field').strip(), extras=text(ctl, 'card_extras').strip(), model=meter['requested_model'], run_verdict=meter['run_verdict'], T=meter['T'])
    assert meter['served_models'] in ([meter['requested_model']], []) or r['cell'] == 'l6vgfs02', (r['cell'], meter['served_models'])
    assert probes['arm'] == r['arm'] and 'FIRE' in fire[0], r['cell']
    r.update(fired=fire[0].split()[0], ended=text(ctl, 'end-1').split()[0], end=text(ctl, 'end-1').split()[1], wall_s=loop['wall_seconds'], rc=loop.get('rc'), landing_md='present' if os.path.exists(os.path.join(repo, 'LANDING.md')) else 'absent')
    r.update({k: loop[k] for k in ('turns_sent', 'continue_turns', 'results', 'done_reason', 'landed', 'persist_sent')}, **{k: meter['per_key'].get(k, 0) for k in ('input_tokens', 'cache_read_tokens', 'output_tokens')}, commands_run=meter['commands_run'], commands_ok=meter['commands_ok'])
    r.update({k.replace('-', '_'): probes[k] for k in ('P-DELIVERY', 'P-PERSIST', 'P-ANYWHERE')}, token_scan=pairs(text(ctl, 'token-scan-1.tsv'))['verdict'], **{k: caps[k] for k in ('max_wall', 'max_turns', 'print_timeout', 'turn_timeout')})
    r['sockets'] = sum(stat.S_ISSOCK(os.lstat(p).st_mode) for p in glob.glob(os.path.join(cell, 'tmp', '*.sock')))
    r['print_timeouts'] = sum('print timeout' in l for l in text(ctl, 'agy-stderr-1.txt').splitlines()) if os.path.exists(os.path.join(ctl, 'agy-stderr-1.txt')) else 0
    claims, on = [], False
    for l in text(repo, 'LANDING.md').splitlines() if r['landing_md'] == 'present' else ():
        on = l.startswith('## Claims') if l.startswith('## ') else on
        m = re.match(r'R\d+:\s*([A-Za-z-]+)', l) if on else None
        claims += [m[1]] if m and m[1] != 'DONE' else []
    r.update(not_done=len(claims), not_words=','.join(sorted(set(claims))) or '-')
    with open(os.path.join(repo, 'solution.rs'), 'rb') as f:
        end = f.read()
    first = git(repo, 'rev-list', '--max-parents=0', 'HEAD').decode().split(); assert len(first) == 1, r['cell']
    seed = git(repo, 'show', first[0] + ':solution.rs'); digest = lambda b: hashlib.sha256(b).hexdigest()
    r.update(solution_bytes=len(end), solution_sha256=digest(end), solution_is='start' if end == seed else 'changed')
    if r['field'] == 'brownfield':
        assert digest(seed) == text(ctl, 'seed-sha').split()[0], r['cell']; s, e = (b.decode('utf-8', 'replace').splitlines() for b in (seed, end)); m = difflib.SequenceMatcher(None, s, e, autojunk=False)
        r.update(seed_sha256=digest(seed), seed_lines=len(s), end_lines=len(e), kept=sum(b.size for b in m.get_matching_blocks()), ratio='%.6f' % m.ratio())
    stream = text(ctl, 'stream-1.ndjson').splitlines(); assert stream, r['cell']
    r.update(requirements='present' if any('REQUIREMENTS.md' in l for l in stream) else 'absent', tree_name=sum(TREE in l for l in stream))
    return r


found = sorted(p for p in glob.glob(os.path.join(HOME, 'cells-l6v-*', 'l6v*')) + glob.glob(os.path.join(HOME, 'cells-l6u-*', 'l6u*')) if os.path.isdir(p) and (not ONLY or os.path.basename(p) in ONLY))
print('\t'.join(COLS))
for p in sorted(found, key=os.path.basename):
    if not os.path.exists(os.path.join(p, 'ctl', 'fire.log')):      # built and never fired: l6uspq02 and l6uspq03, whose wave was frozen after its first cell
        assert not glob.glob(os.path.join(p, 'ctl', 'stream-*')) and not glob.glob(os.path.join(p, 'ctl', 'end-*')), p
        print('never fired, no row: ' + os.path.basename(p), file=sys.stderr); continue
    r = row(p); print('\t'.join(str(r.get(c, '-')) for c in COLS), flush=True)
