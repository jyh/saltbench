"""read_run_box.py: made the two tables of this folder on the run box, where the episodes' folders are. It reads only, and prints one table.
usage: python3 read_run_box.py episodes > episodes.tsv ; python3 read_run_box.py constant > quota-constant-episodes.tsv"""
import collections, glob, hashlib, json, os, re, sys
CLASSES = ('cache_read_input_tokens', 'cache_creation_input_tokens', 'output_tokens', 'input_tokens')
sha = lambda path: hashlib.sha256(open(path, 'rb').read()).hexdigest()
word = lambda x: '-' if x is None else str(x).lower() if isinstance(x, bool) else str(x)
count = lambda x: str(len(x)) if isinstance(x, list) else '-'
# a shell command that can write a file: a redirect into one, or a program that writes or can. It may name too many; it is meant to miss none
WRITES = re.compile(r'>>?\s*(?!&|\s*/dev/null)|\b(?:tee|cp|mv|dd|patch|install|truncate|touch|ln|rsync|ed|ex|vim?|python3?|node|ruby)\b|\b(?:sed|perl)\b[^|;&]*\s-\w*i|\bawk\b[^|;&]*inplace|\bgit\s+(?:apply|checkout|stash|restore|reset)')
TEXT = re.compile(r'/\*.*?\*/|//[^\n]*|"(?:\\.|[^"\\])*"', re.S)      # comments and strings of Rust: a `fn` in one is no function
functions = lambda s: re.findall(r'\b(?:(spec|proof|exec)\s+(?:\([^)]*\)\s*)?)?fn\s+\w+', TEXT.sub(' ', s))


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)


def session(path):
    """the lines of the assistant by the model that served them, and the numbers of the model calls that first used a file tool to write, and the shell with a
    command that can write"""
    served, ids, edit, shell = collections.Counter(), [], None, None
    with open(path, encoding='utf-8') as f:
        for line in f:
            j = json.loads(line)
            if j.get('type') != 'assistant':
                continue
            m = j['message']; served[m['model']] += 1
            if m['id'] not in ids:
                ids.append(m['id'])
            used = [c for c in m.get('content') or [] if c.get('type') == 'tool_use']
            if edit is None and any(c['name'] in ('Edit', 'Write', 'MultiEdit', 'NotebookEdit') for c in used):
                edit = ids.index(m['id']) + 1
            if shell is None and any(c['name'] == 'Bash' and WRITES.search(c['input'].get('command', '')) for c in used):
                shell = ids.index(m['id']) + 1
    return ' '.join('%s=%d' % x for x in sorted(served.items())), edit, shell


def episodes():
    yield 'episode start_utc max_turns cache_read cache_creation output input metered_sum served verified errors results_line lynette_rc rlimit passed void screen helpers_shape escape_unblocked count_guard proof_chars helpers_chars helper_lemmas first_edit_call first_shell_write_call manifest_sha256 session_sha256'.split()
    for d in sorted(glob.glob(os.path.expanduser('~/bench-rust/state/ep-*'))):
        if not os.path.exists(d + '/manifest.json'):      # two episodes that were killed before they landed
            continue
        m, b, (served, edit, shell) = load(d + '/manifest.json'), load(d + '/bodies.json'), session(d + '/session.jsonl'); r = m.get('check_referee') or {}
        yield [m['episode'], word(m['start_utc']), word(m['max_turns']), *(word(m['metered_classes'][k]) for k in CLASSES), word(m['metered_sum']), served, word(r.get('verified')), word(r.get('errors')), word(r.get('results_line')),
               word(m.get('check_lynette_rc')), word(m.get('check_rlimit')), word(m['check_passed']), word(m['void']), count(m.get('check_screen_violations')), count(m.get('check_helpers_shape_violations')), count(m.get('escape_unblocked')),
               json.dumps(m['check_count_guard']) if m.get('check_count_guard') else '-', str(len(b['proof'])), str(len(b['helpers'])), str(sum(k != 'spec' for k in functions(b['helpers']))), word(edit), word(shell), sha(d + '/manifest.json'), sha(d + '/session.jsonl')]


def constant():
    """the two sides of the quota constant: Sonnet's stage B at a cap of 40 calls (2026-08-29), and Opus's stage A (2026-08-31)"""
    yield 'side episode instance_id arm cache_read cache_creation output input metered_sum metered_sum_governing calls meter_sha256'.split()
    for side, root, want in (('sonnet', '~/bench/state', ('B', 'a0', 40, 'claude-sonnet-5')), ('opus', '~/bench-a8/state', ('A', None, 100, 'claude-opus-5'))):
        for d in sorted(glob.glob(os.path.expanduser(root + '/ep-*'))):
            m = load(d + '/manifest.json')
            if any(w is not None and m.get(k) != w for k, w in zip(('stage', 'arm', 'max_turns', 'model_requested'), want)):
                continue
            t = load(d + '/meter.json')
            yield [side, m['episode'], m['instance_id'], m['arm'], *(word(t['classes'][k]) for k in CLASSES), word(t['metered_sum']), word(m['metered_sum_governing']), word(t['calls']), sha(d + '/meter.json')]


for row in {'episodes': episodes, 'constant': constant}[sys.argv[1]]():
    print('\t'.join(row))
