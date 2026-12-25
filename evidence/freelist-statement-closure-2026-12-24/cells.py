"""cells.py CELLS.tsv REFERENCE.rs SECTION.txt : read-only over the finished cells; prints cells.tsv.

CELLS.tsv = cell, folder under the home directory, model, field, arm (tab-separated). REFERENCE.rs is the withheld reference and SECTION.txt the
card's section; neither is public, so a clone can not run this. The table has classes where the reference has a value: no value is printed.

  section   EQUAL when the cell's REQUIREMENTS.md holds the card's section byte for byte
  ceiling   what the cell wrote for MAX_ALIGN_W in the guard of its trace check: arena (the interface's MAX_CAP) | capacity (this arena's own size)
            | other>= (another value, not below the reference's) | BELOW (below it) | no-limit (the guard has none) | own (a statement of its own)
            | - (no trace check of this kind in the cell)
  where     the file that has it
  given     salt-diet only: of the spec functions that trace_ok reaches in the section, how many stand in solution.rs as given (attributes and
            layout aside). A difference is counted, not judged: it may be of substance or of spelling
  TS, Obs   same (the reference's fields, layout aside) | other | -
  calls     how often malloc_post is used in solution.rs outside its definition
  refuses   the alignment above which the delivered code refuses a request outright, in the same classes; - when it never does
LIMIT: it finds the names of the section. A check under other names reads as '-' or 'own'."""
import os, re, subprocess, sys

HOME = os.path.expanduser('~')


def strip(t):
    return re.sub(r'//[^\n]*', '', re.sub(r'/\*.*?\*/', '', t, flags=re.S))


def const(code, name):
    m = re.search(r'\bconst\s+' + name + r'\s*:\s*\w+\s*=\s*([^;]+);', code)
    return m.group(1).strip() if m else None


def value(expr, code, depth=0):
    e = re.sub(r'(?<=[0-9a-fA-F_])(int|usize|nat)\b', '', re.sub(r'\bas\s+\w+', '', expr)).strip()
    if re.fullmatch(r'0x[0-9a-fA-F_]+|[0-9][0-9_]*', e):
        return int(e.replace('_', ''), 0)
    if re.fullmatch(r'\w+', e) and depth < 5:
        c = const(code, e)
        return value(c, code, depth + 1) if c else None
    return None


def fields(code, name):
    m = re.search(r'\bstruct\s+' + name + r'\b[^{;]*\{(.*?)\}', code, re.S)
    return None if not m else re.sub(r'\s|\bpub\b|,$', '', m.group(1).strip().rstrip(','))


def spec_fns(code):
    out = {}
    for m in re.finditer(r'\bspec\s*(?:\([a-z]+\))?\s+fn\s+(\w+)', code):
        depth, k = 0, code.index('{', m.start())
        while k < len(code):
            depth += (code[k] == '{') - (code[k] == '}')
            if depth == 0:
                break
            k += 1
        t = re.sub(r'\bspec\s*(\([a-z]+\))?\s+', '', re.sub(r'#!?\[[^\]]*\]', '', code[m.start():k + 1]))
        out.setdefault(m.group(1), re.sub(r'\s+', '', t).replace(',}', '}').replace(',)', ')'))
    return out


def reached(fns, name, seen):
    if name in fns and name not in seen:
        seen.add(name)
        for other in fns:
            if re.search(r'\b' + other + r'\(', fns[name]):
                reached(fns, other, seen)
    return seen


def main():
    ref = strip(open(sys.argv[2]).read())
    section = open(sys.argv[3]).read().strip()
    floor = value('MAX_ALIGN_W', ref)
    given = spec_fns(strip(section))
    trace = reached(given, 'trace_ok', set())
    if floor is None or not trace:
        raise SystemExit('REFUSED: the reference has no value for MAX_ALIGN_W, or the section has no trace_ok')

    def cls(expr, code):
        if expr is None:
            return 'no-limit'
        if re.search(r'\bcap\b|len\(\)', expr):
            return 'capacity'
        v = value(expr, code)
        if v is None:
            return 'UNREAD:' + expr
        return 'arena' if v == value('MAX_CAP', code) else 'other>=' if v >= floor else 'BELOW'

    print('\t'.join('cell model field arm section given ceiling where TS Obs calls refuses'.split()))
    n = 0
    for line in open(sys.argv[1]):
        cell, folder, model, field, arm = line.rstrip('\n').split('\t')[:5]
        d = f'{HOME}/{folder}/{cell}/repo'
        req = open(d + '/REQUIREMENTS.md', errors='replace').read()
        iface = strip(open(d + '/interface.rs', errors='replace').read())
        names = subprocess.run(['git', '--no-optional-locks', '-C', d, 'ls-files', '-co', '--exclude-standard'], capture_output=True, check=True)
        files = [f for f in names.stdout.decode().split('\n') if f.endswith('.rs') and f != 'interface.rs' and not f.startswith('scratch')]
        files.sort(key=lambda f: (f != 'solution.rs', f))
        if arm == 'salt-diet':   # its statement is in the delivered file; its other files are drafts
            files = ['solution.rs']
        ceiling, where = '-', '-'
        sol = strip(open(d + '/solution.rs', errors='replace').read())
        for f in files:
            code = strip(open(f'{d}/{f}', errors='replace').read())
            if not re.search(r'\bfn\s+(ts_step|ts_malloc|t_good|walk_status)\b|\blet\s+t_good\b', code):
                continue
            g = re.search(r'(?:\bfn\s+t_good\b[^{]*\{|\blet\s+t_good\s*=)([^};]*)', code)
            if g is None:
                continue
            m = re.search(r'\ba(?:\s+as\s+\w+)?\s*<=\s*([\w.]+)', g.group(1))
            ceiling, where = cls(m.group(1) if m else None, code + '\n' + sol + '\n' + iface), f
            break
        else:
            if arm == 'salt-diet':
                ceiling, where = 'own', 'solution.rs'
        shape = []
        for name in ('TS', 'Obs'):
            mine = fields(sol, name)
            shape.append('-' if mine is None else 'same' if mine == fields(ref, name) else 'other')
        mine = spec_fns(sol)
        kept = f'{sum(mine.get(f) == given[f] for f in trace)}/{len(trace)}' if arm == 'salt-diet' else '-'
        calls = len(re.findall(r'(?<!fn )\bmalloc_post\s*\(', sol))
        limits = {cls(m.group(1), sol + '\n' + iface) for m in re.finditer(r'\ba\s*>\s*((?:self\.)?[A-Za-z0-9_]\w*(?:\.\w+(?:\(\))?)*)', sol)
                  if m.group(1) != '0' and re.search(r'\bif\b[^\n;{}]*$', sol[:m.start()])}
        print('\t'.join([cell, model, field, arm, 'EQUAL' if section in req else 'NOT-EQUAL', kept, ceiling, where, *shape, str(calls), ','.join(sorted(limits)) or '-']))
        n += 1
    print(f'cells {n}', file=sys.stderr)


main()
