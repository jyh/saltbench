"""read_run_box.py: made the three tables of this folder on the run box, where the episodes' folders are. It writes under the folder that it is given and nowhere else; no model is called.
It reads the text and is no parser of Lean. It does not see a theorem behind another command on its line without `in`, and it finds the wrong end of a statement that holds a bracket as a character, `let_fun`, a `let`,
`let rec` or `have` with cases, a field called `let`, or a `match` before a proof by cases. `both` says what that can hide: it lists each file that has the two names anywhere, in a comment too, and what this program said of it.
usage: python3 read_run_box.py self-test ; python3 read_run_box.py unproven > unproven.tsv ; python3 read_run_box.py both > both-names.tsv ; python3 read_run_box.py referee SCRATCH_FOLDER > referee.tsv"""
import glob, hashlib, json, os, re, subprocess, sys
HOME = os.path.expanduser('~'); ROOTS = ('bench', 'bench-a8', 'bench-aw'); S2, LEAN = HOME + '/bench/harness/s2lean', HOME + '/lean-shared/clever'
sha = lambda s: hashlib.sha256(s.encode('utf-8')).hexdigest(); word = lambda x: '-' if x in (None, '') else str(x).lower() if isinstance(x, bool) else str(x)
# before the word: commands that end with `in` on the same line (`open Nat in`), attributes, modifiers
BEFORE = r'[ \t]*(?:[a-z]\w*[^\n]*?\bin[ \t]+)*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|public|noncomputable|nonrec|unsafe|partial|scoped|local|meta)\s+)*'
DECL = re.compile(r'^(?=' + BEFORE + r'(?:theorem|lemma|example|def|abbrev|instance|structure|class|inductive|end|namespace|section|open|#\w+)\b)', re.M)
HOLE = re.compile(r'\b(?:sorry|admit|axiom|sorryAx|native_decide)\b')
THEOREM = re.compile(BEFORE + r'(?:theorem|lemma|example)\b')
BINDS, MARK = ('let', 'letI', 'have', 'haveI'), re.compile(r'[(\[{⟨]|[)\]}⟩]|:=|\n[ \t]*\||\b(?:let|letI|have|haveI|match)\b')
# a string, plain or raw (`r"\"`, `r#"a"b"#`), and a character that is a quotation mark; a mark behind a name (`h'`) begins no character
STRING, CHAR = re.compile(r'(?<![\w\'])r(#*)".*?"\1|"(?:\\.|[^"\\])*"', re.S), re.compile(r"(?<![\w'])'\\?\"'")


def text(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        return f.read()


def code(s):
    """without comments, which may nest, and with every string emptied"""
    out, i, deep = [], 0, 0
    while i < len(s):
        if s.startswith('/-', i) or deep and s.startswith('-/', i):
            deep += 1 if s[i] == '/' else -1; i += 2
        elif deep:
            i += 1
        elif s.startswith('--', i):
            i = s.find('\n', i) if '\n' in s[i:] else len(s)
        elif m := CHAR.match(s, i) or STRING.match(s, i):
            i = m.end(); out.append('""')
        else:
            out.append(s[i]); i += 1
    return ''.join(out)


def statement(d):
    """a declaration up to its proof: the first `:=`, or the first line that begins with `|`, outside every bracket. The `:=` of a `let` or a `have` in the statement is not
    the proof's, and behind a `match` in it a line with `|` is one of its cases"""
    deep = bound = 0; match = False
    for m in MARK.finditer(d):
        w = m.group()
        if w in ('(', '[', '{', '⟨', ')', ']', '}', '⟩'):
            deep += 1 if w in '([{⟨' else -1
        elif deep == 0 and w in BINDS:
            bound += 1
        elif deep == 0 and w == 'match':
            match = True
        elif deep == 0 and w == ':=' and bound:
            bound -= 1
        elif deep == 0 and (w == ':=' or not match):
            return d[:m.start()]
    return d


def states(s):
    """the statements of the theorems that have both specifications in them, whatever they are called and however they join the two"""
    return [t for d in DECL.split(code(s)) if THEOREM.match(d) and re.search(r'\bproblem_spec\b', t := statement(d)) and re.search(r'\bgenerated_spec\b', t)]


def hole(s):
    """a hole anywhere in the file: a helper above the theorem can have it, or a proof that a word at the beginning of a line cuts in two"""
    return bool(HOLE.search(code(s)))


def stage_b():
    """(root, folder, manifest, class) of every landed episode of stage B"""
    for r in ROOTS:
        for d in sorted(glob.glob('%s/%s/state/ep-*' % (HOME, r))):
            if os.path.exists(d + '/manifest.json') and (m := json.loads(text(d + '/manifest.json'))).get('stage') == 'B' and not m['termination'].startswith(('SMOKE', 'DRY')):
                yield r, d, m, json.loads(text(d + '/check.json'))['class']


def others(d):
    """the Lean files that the episode left beside the task's own, by name, with their text; two of one name are an error"""
    seen = set()
    for root, dirs, files in os.walk(d + '/eptree'):
        dirs[:] = [x for x in dirs if x not in ('.lake', '.git', 'Imports')]
        for f in sorted(files):
            if f.endswith('.lean') and f not in ('task.lean', 'lakefile.lean'):
                assert f not in seen, 'two files of one name: %s in %s' % (f, d)
                seen.add(f); yield f, text(os.path.join(root, f))


def unproven():
    yield 'root episode instance_id arm model termination max_turns calls class first_write_call helpers_chars proof_chars other_files states_the_theorem states_it_without_a_hole manifest_sha256'.split()
    for r, d, m, cls in stage_b():
        if cls == 'PASS':
            continue
        ids, first = [], None
        for line in text(d + '/session.jsonl').splitlines():
            j = json.loads(line)
            if j.get('type') == 'assistant':
                g = j['message']; ids += [g['id']] * (g['id'] not in ids)
                if first is None and any(c.get('type') == 'tool_use' and (c['name'] in ('Edit', 'Write') or c['name'] == 'Bash' and re.search(r'(?:>|\btee\b(?:\s+-\w+)*)\s*["\']?[\w./$~{}-]+\.lean', c['input'].get('command', ''))) for c in g.get('content') or []):
                    first = ids.index(g['id']) + 1
        b, files = json.loads(text(d + '/bodies.json')), list(others(d)); said = [(f, hole(s)) for f, s in files if states(s)]
        yield [word(x) for x in (r, m['episode'], m['instance_id'], m['arm'], m['model_requested'], m['termination'], m['max_turns'], m['calls'], cls, first, len(b['iso_helper_lemmas']), len(b['spec_isomorphism_proof']), len(files),
            ' '.join(f for f, _ in said), ' '.join(f for f, h in said if not h), sha(text(d + '/manifest.json')))]


def both():
    """every file that an unproven episode left beside its task and that holds the two names anywhere, whatever stands around them; a theorem that joins them can be in no other file"""
    yield 'root episode file chars names_outside_comments states_the_theorem a_hole'.split(); n = episodes = 0
    for r, d, m, cls in stage_b():
        if cls != 'PASS':
            episodes += 1
            for f, s in others(d):
                n += 1
                if 'problem_spec' in s and 'generated_spec' in s:
                    yield [word(x) for x in (r, m['episode'], f, len(s), len(re.findall(r'\b(?:problem|generated)_spec\b', code(s))), bool(states(s)), hole(s))]
    yield ['# %d episodes, %d files beside their tasks' % (episodes, n)]


def split(s):
    """the helper lemmas and the proof of a file that states everything itself: the helpers stand between the end of problem_spec and the theorem"""
    t = re.search(r'^theorem spec_isomorphism\b.*?:=[ \t]*', s, re.S | re.M); ends = [m.end() for m in re.compile(r'^[ \t]*spec result[ \t]*\n(?:-- end_def problem_spec[^\n]*\n)?', re.M).finditer(s, s.index('def problem_spec'), t.start())]
    return {'spec_isomorphism_proof': re.split(r'^(?:example|#print|#eval|end)\b', s[t.end():], flags=re.M)[0].strip(), 'iso_helper_lemmas': re.sub(r'-- (?:start|end)_def[^\n]*', '', s[ends[-1]:t.start()]).strip(), '_present': {'spec_isomorphism_proof': True, 'iso_helper_lemmas': True}}


def referee(out):
    """check.py, the referee of record, on what the two hole-free files hold, put where the task wants it; and two controls: what one of the episodes really left, and an episode that passed"""
    yield 'what root episode instance_id arm model published now axioms statements_identical kernel_replay screen helpers_chars proof_chars bodies_sha256 check_py_sha256'.split()
    E = {m['episode']: (r, d, m, cls) for r, d, m, cls in stage_b()}; own = lambda e: json.loads(text(E[e][1] + '/bodies.json')); left = lambda e, f: split(dict(others(E[e][1]))[f]); good = next(e for e in E if E[e][3] == 'PASS')
    for what, e, bodies in (('control: an episode that passed', good, own(good)), ('control: what the episode left', 'ep-f0b0b555', own('ep-f0b0b555')), ('its scratch.lean', 'ep-f0b0b555', left('ep-f0b0b555', 'scratch.lean')), ('its draft.lean', 'ep-2714f8d2', left('ep-2714f8d2', 'draft.lean'))):
        r, d, m, cls = E[e]; b = os.path.join(out, 'bodies.json'); a = next(p for q in ROOTS if os.path.exists(p := '%s/%s/state/%s/bodies.json' % (HOME, q, m['a_episode'])))
        with open(b, 'w', encoding='utf-8') as f:
            json.dump(bodies, f)
        p = subprocess.run([sys.executable, '-B', S2 + '/check.py', 'B', '%s/bench/s2views/%s/frozen.json' % (HOME, m['instance_id']), b, LEAN, os.path.join(out, 'canonical.lean'), '--timeout', '900', '--a-bodies', a], cwd=LEAN, capture_output=True, text=True, env={**os.environ, 'PATH': HOME + '/.elan/bin:' + os.environ['PATH']})
        c = json.loads(p.stdout); ax = (c.get('axioms') or {}).get('spec_isomorphism')
        yield [word(x) for x in (what, r, e, m['instance_id'], m['arm'], m['model_requested'], cls, c['class'], ' '.join(ax or []), c.get('statements_identical'), c.get('replay_ok'), 'clean' if c.get('screen') == [] else c.get('screen'), len(bodies['iso_helper_lemmas']), len(bodies['spec_isomorphism_proof']), sha(json.dumps(bodies, sort_keys=True)), sha(text(S2 + '/check.py')))]


def self_test():
    """shapes of a theorem's statement, each with the number of theorems that have both specifications in it"""
    P, G = 'problem_spec impl x', 'generated_spec impl x'
    A = [('plain', 'theorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('let with := in the statement', 'theorem t : let y := 1; %s ↔ %s := by simp\n' % (P, G), 1),
     ('let on its own lines', 'theorem t (x : Nat) :\n    let y := f x\n    let z : Nat := y\n    %s ↔ %s := by\n  simp\n' % (P, G), 1),
     ('have in the statement', 'theorem t : have h := foo; %s ∧ %s := by simp\n' % (P, G), 1),
     ('let with a pattern', 'theorem t : let ⟨a, b⟩ := q; %s ↔ %s := by simp\n' % (P, G), 1),
     ('letI', 'theorem t : letI := inst; %s ↔ %s := by simp\n' % (P, G), 1),
     ('open in, one line', 'open Nat in theorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('set_option in, one line', 'set_option maxHeartbeats 400000 in theorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('two of them, one line', 'set_option a 1 in open B in private theorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('omit in, one line', 'omit h in lemma t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('open in, two lines', 'open Nat in\ntheorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('two attributes', '@[simp] @[ext] theorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('nonrec', 'nonrec theorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('match in the statement', 'theorem t : match x with\n  | 0 => %s\n  | _ => %s := by simp\n' % (P, G), 1),
     ('by cases', 'theorem t : ∀ x, %s ↔ %s\n  | 0 => by simp\n  | n+1 => by simp\n' % (P, G), 1),
     ('names in the proof alone', 'theorem t : a = b := by\n  let y := 1\n  have : %s ↔ %s := by simp\n  simp\n' % (P, G), 0),
     ('one name in the statement', 'theorem t : %s := by\n  have h : %s := by simp\n  exact h\n' % (P, G), 0),
     ('let in the statement, a name in the proof', 'theorem t : let y := 1; %s := by\n  have : %s := by simp\n  simp\n' % (P, G), 0),
     ('names in the cases alone', 'theorem t : ∀ x, a = b\n  | 0 => foo (%s) (%s)\n' % (P, G), 0),
     ('a def', 'def t := %s ↔ %s\n' % (P, G), 0),
     ('a def that says in theorem', 'def t := 1 -- in theorem\ndef u : Prop := %s ↔ %s\n' % (P, G), 0),
     ('a let outside every theorem before it', 'def a := let y := 1; y\ntheorem t : %s ↔ %s := by simp\n' % (P, G), 1),
     ('open alone, then a theorem', 'open Nat\ntheorem t : %s ↔ %s := by simp\n' % (P, G), 1)]
    A += [(what + ', behind a definition', 'def z := 0\n' + x, n) for what, x, n in A]
    bad = [(what, n, len(states(x))) for what, x, n in A if len(states(x)) != n]; print('self-test: %d texts, not as they should be: %s' % (len(A), bad or 'none')); sys.exit(bool(bad))


if sys.argv[1:] == ['self-test']:
    self_test()
for row in {'unproven': unproven, 'both': both, 'referee': referee}[sys.argv[1]](*sys.argv[2:]):
    print('\t'.join(row), flush=True)
