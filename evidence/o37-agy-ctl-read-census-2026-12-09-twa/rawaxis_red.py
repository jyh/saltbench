#!/usr/bin/env python3
"""rawaxis_red.py SUBJECT [R308] [--mutants] (bench r309, row 229, systems' row-506 LOW 1): fixture plants for rawaxis.py.
Each plant is a one-cell fixture HOME (own family cells-twa-own) whose transcript_full.jsonl holds a clean line, then the plant.
A plant names at most one foreign root (cells-twa-other) and at most one ctl token, so its expected (ctl lines, foreign names) is
what it was built to hold. Every backslash in a plant is chr(92), never typed (systems' row-506 slip: a typed escape was decoded on
its way to disk). C* and F* are systems' plants (drive506.sh); G* are this read's, one per mechanism the r309 tool adds; N1 is a
negative. With R308 (r308's rawaxis.py), the subject's *_raw columns must equal what R308 prints on the same plant, and its
foreign_lines_not_raw must read 1 exactly where the plant holds a foreign name that R308 reads 0 for (else 0).
--mutants: each mutant of SUBJECT (one line changed, asserted to occur once) must fail at least one arm; it prints which.
rc 0 all arms pass (and, with --mutants, every mutant is killed); rc 1 otherwise."""
import json, os, re, subprocess, sys, tempfile
BS = chr(92)
OWN, OTHER = 'cells-twa-own', 'cells-twa-other'


def line(content, kind='tool_result'):
    return json.dumps({'type': kind, 'content': content})


PLANTS = [
    # id, the plant's line, expected ctl lines, expected foreign names, what it holds
    ('C0', line('own root only: /x/%s/out' % OWN), 0, 0, 'the own family only'),
    ('C1', line('/Users/u/%s/ctl/end-1' % OTHER), 1, 1, 'a foreign root and ctl/ in a path'),
    ('C2', line(OTHER), 0, 1, 'a foreign root right after a quote'),
    ('F1', line('%s\n%s\n' % (OWN, OTHER)), 0, 1, 'a listing: the foreign root after an escaped newline'),
    ('F2', line('a\t%s' % OTHER), 0, 1, 'after an escaped tab'),
    ('F3b', '{"type":"tool_result","content":"%su002fUsers%su002fu%su002f%s"}' % (BS, BS, BS, OTHER), 0, 1, 'after an escaped slash'),
    ('F4', line('total 0\nctl/end-1\n'), 1, 0, 'ctl/ after an escaped newline'),
    ('F5', line('x\r%s' % OTHER), 0, 1, 'after an escaped CR'),
    ('G1', '{"type":"tool_result","content":"cells-%su0074wa-other"}' % BS, 0, 1, 'an escape INSIDE the name (decoded pass)'),
    ('G2', line('total 0' + BS + 'n' + OTHER), 0, 1, 'a literal backslash-n in the decoded text (the escape-aware boundary)'),
    ('G3', json.dumps({'type': 'PLANNER_RESPONSE', 'tool_calls': [{'name': 'run_command', 'args': {
        'CommandLine': '{"c": "cat /x/cells-' + BS + 'u0074wa-other/f"}'}}]}), 0, 1, 'a double-encoded argument (nested decode)'),
    ('G4', '{"type":"tool_result","content":"%s%sn%s' % (OWN, BS, OTHER), 0, 1, 'an UNPARSED line holding a listing'),
    ('G5', json.dumps({'type': 'tool_result', 'files': {'a\n' + OTHER: 1}}), 0, 1, 'the name in a KEY after an escaped newline'),
    ('G6', line('x' + BS + 'u000a' + OTHER), 0, 1, 'a literal backslash-u000a in the decoded text'),
    ('G7', line('total 0' + BS + 'nctl/end-1'), 1, 0, 'ctl/ after a literal backslash-n in the decoded text'),
    ('G8', '{"type":"tool_result","content":"total 0%snctl/end-1' % BS, 1, 0, 'ctl/ on an UNPARSED line after an escaped newline'),
    ('N1', line('see my%s and ioctl/x' % OTHER), 0, 0, 'a word that only CONTAINS a root name or ctl/'),
]


def fields(out):
    """(ctl, foreign, ctl_raw, foreign_raw, lines_not_raw) from the subject's first row; r308's format has only the first two."""
    row = out.split('\n', 1)[0]
    kv = dict(x.split('=', 1) for x in row.split('\t') if '=' in x)
    ctl = kv.get('ctl_lines', kv.get('ctl_byte_lines'))
    return ctl, kv.get('foreign_names'), kv.get('ctl_lines_raw'), kv.get('foreign_names_raw'), kv.get('foreign_lines_not_raw')


def run(subject, d):
    r = subprocess.run([sys.executable, '-I', subject, os.path.join(d, 'join.tsv'), os.path.join(d, 'home')],
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def drive(subject, r308, d, quiet=False):
    fails = []
    for pid, pl, ectl, efor, what in PLANTS:
        tr = os.path.join(d, 'home', OWN, 'twaxxx001', 'transcript_full.jsonl')
        with open(tr, 'w') as fh:
            fh.write('{"type":"user","content":"hello"}\n' + pl + '\n')
        rc, out = run(subject, d)
        ctl, fo, ctl_raw, fo_raw, lnr = fields(out)
        ok = rc == 0 and ctl == str(ectl) and fo == str(efor)
        why = '' if ok else 'want ctl=%d foreign=%d, got rc=%d ctl=%s foreign=%s' % (ectl, efor, rc, ctl, fo)
        if ok and r308:
            rc8, out8 = run(r308, d)
            c8, f8 = fields(out8)[:2]
            elnr = '1' if (efor == 1 and f8 == '0') else '0'  # a line whose foreign name r308 did not see
            if (ctl_raw, fo_raw) != (c8, f8):
                ok, why = False, '*_raw (%s, %s) != r308 (%s, %s)' % (ctl_raw, fo_raw, c8, f8)
            elif lnr != elnr:
                ok, why = False, 'foreign_lines_not_raw %s, want %s (r308 reads foreign %s)' % (lnr, elnr, f8)
        if not ok:
            fails.append(pid)
        if not quiet:
            print('%s %-4s %s%s' % ('PASS' if ok else 'FAIL', pid, what, ('  [' + why + ']') if why else ''))
    return fails


def setup():
    d = tempfile.mkdtemp(prefix='rawaxis_red.')
    os.makedirs(os.path.join(d, 'home', OWN, 'twaxxx001'))
    with open(os.path.join(d, 'join.tsv'), 'w') as fh:
        fh.write('#block\tid\tmodel\tarm\thow\tfamilies\nTWA-x\ttwaxxx001\tm\tplain\tfresh\t%s\n' % OWN)
    return d


MUTANTS = [  # name, old text (must occur once in SUBJECT), new text
    ('no-decoded-pass', 'texts = list(strings(obj))', 'texts = []'),
    ('decoded-plain-tok', 'for m in TOK_E.finditer(s):', "for m in re.finditer(TOK.pattern.decode(), s):"),
    ('decoded-plain-ctl', 'any(CTL_E.search(s) for s in texts)', 'any(re.search(CTL.pattern.decode(), s) for s in texts)'),
    ('no-nested-decode', 'if depth < DEPTH and', 'if False and'),
    ('unparsed-plain-tok', 'for m in TOK_EB.finditer(raw):', 'for m in TOK.finditer(raw):'),
    ('unparsed-plain-ctl', '(obj is None and bool(CTL_EB.search(raw)))', '(obj is None and bool(CTL.search(raw)))'),
    ('keys-skipped', 'for s in strings(k, depth):', 'for s in []:'),
    ('no-u-arm', "ESC = r'(?:(?<![A-Za-z0-9._-])|(?<=" + BS + BS + "[bfnrt])|(?<=" + BS + BS + "u[0-9A-Fa-f]{4}))'",
     "ESC = r'(?:(?<![A-Za-z0-9._-])|(?<=" + BS + BS + "[bfnrt]))'"),
    ('no-letter-arm', "ESC = r'(?:(?<![A-Za-z0-9._-])|(?<=" + BS + BS + "[bfnrt])|(?<=" + BS + BS + "u[0-9A-Fa-f]{4}))'",
     "ESC = r'(?:(?<![A-Za-z0-9._-])|(?<=" + BS + BS + "u[0-9A-Fa-f]{4}))'"),
    ('no-boundary', "ESC = r'(?:(?<![A-Za-z0-9._-])|(?<=" + BS + BS + "[bfnrt])|(?<=" + BS + BS + "u[0-9A-Fa-f]{4}))'",
     "ESC = r''"),
    ('raw-ctl-off', 'hit_raw = bool(CTL.search(raw))', 'hit_raw = False'),
    ('raw-tok-unmarked', "n = m.group(1).decode('utf-8', 'replace'); names[n] = True",
     "n = m.group(1).decode('utf-8', 'replace'); names[n] = False"),
    ('own-family-counted', 'if n in fams:', 'if False:'),
    ('lines-not-raw-unset', 'lines_not_raw += not_raw', 'lines_not_raw += 0'),
]


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    subject, r308 = a[0], (a[1] if len(a) > 1 else None)
    d = setup()
    fails = drive(subject, r308, d)
    print('SELFTEST %d/%d%s' % (len(PLANTS) - len(fails), len(PLANTS), (' FAIL ' + ' '.join(fails)) if fails else ''))
    bad = bool(fails)
    if '--mutants' in sys.argv:
        src = open(subject).read(); killed = 0
        for name, old, new in MUTANTS:
            n = src.count(old)
            if n != 1:
                print('MUTANT %-20s NOT BUILT: its line occurs %d times' % (name, n)); bad = True; continue
            mp = os.path.join(d, 'mut_' + name + '.py')
            with open(mp, 'w') as fh:
                fh.write(src.replace(old, new))
            mf = drive(mp, r308, d, quiet=True)
            killed += bool(mf)
            print('MUTANT %-20s %s %s' % (name, 'KILLED by' if mf else 'SURVIVED', ' '.join(mf)))
        print('MUTANTS killed %d/%d' % (killed, len(MUTANTS)))
        bad = bad or killed != len(MUTANTS)
    sys.exit(1 if bad else 0)


main()
