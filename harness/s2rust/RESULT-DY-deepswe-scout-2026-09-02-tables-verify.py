"""The counts of RESULT-DY-deepswe-scout-2026-09-02.md (in the root of the repository): the languages of DeepSWE's 113 tasks by two sources, the table of the five Rust tasks, the prediction, and its
ERRATUM, line for line, from evidence/dy-deepswe-2026-12-23/ (counts read from a clone of the public corpus at the pinned revision; the corpus itself is not here).
Quoted, and not made again: the identity of the corpus in §1, and the public leaderboard in §7 (its ratios are computed from the quoted lines). By judgement and not by count: the clause that
each task fails, and that a text without a marker is a functional property. See ../systems-v3/result_blocks.py for what this sees and what it does not.
usage, from any folder: python3 RESULT-DY-deepswe-scout-2026-09-02-tables-verify.py [RESULT.md] [--selftest]"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '../systems-v3'))
from result_blocks import Doc, keyed, main, table, spelt
import reason_notes
N, ROOT = 'RESULT-DY-deepswe-scout-2026-09-02', os.path.join(H, '../..'); E = os.path.join(ROOT, 'evidence/dy-deepswe-2026-12-23')
L, R = table(os.path.join(E, 'languages.tsv')), keyed(table(os.path.join(E, 'rust.tsv')), 'task'); by = lambda s: {r['what']: int(r['n']) for r in L if r['source'] == s}
ENTRY, A, B = by('entries'), by('manifest.json'), by('task.toml'); ALL = ENTRY['directories']; RUST = A['rust']; FLOOR = 8      # the registered threshold
assert A == B and sum(A.values()) == ALL and RUST == len(R) and len(L) == len(ENTRY) + len(A) + len(B)
with open(os.path.join(ROOT, 'SCOUT-DY-deepswe-registration-2026-09-02.md'), encoding='utf-8') as f:
    PLAN = ' '.join(f.read().split())
BAND = re.search(r'\*\*`n_rust` = (\d+–\d+) of (\d+)\*\*.*?\*\*`n_amenable` = (\d+–\d+)\*\*, point estimate \*\*(\d+)\*\*', PLAN).groups(); assert '≥ %d ⇒ proceeds' % FLOOR in PLAN and int(BAND[1]) == ALL
CLAUSE = {'boa-hierarchical-evaluation-cancellation': '**S4**', 'fd-deterministic-multi-key-sorting': '**S5**, S4', 'oxvg-structural-selector-preservation': '**S4**', 'pest-character-class-coalescing': '**S6**', 'wasmi-trap-coredumps': '**S4**'}
boa, fd, oxvg, pest, wasmi = CLAUSE; MARKS = ('async', 'unsafe', 'RefCell', 'Cell', 'Rc', 'SystemTime', 'thread')
PRINTED = {(oxvg, 'crates'): '1', (oxvg, 'added'): R[oxvg]['with_headers'], (oxvg, 'Cell'): R[oxvg]['Cell_anywhere'], (boa, 'Cell'): R[boa]['Cell_anywhere']}      # as the table of §5 has them; ERRATUM 1 has the right ones
assert set(CLAUSE) == set(R) and {t: [k for k in MARKS if R[t][k] != '0'] for t in R} == {boa: list(MARKS[:5]), fd: ['SystemTime', 'thread'], oxvg: ['RefCell'], pest: [], wasmi: ['unsafe']} and R[pest]['crates'] == '4'
for t, r in R.items():
    assert int(r['with_headers']) == int(r['added']) + int(r['files']) and int(r['Cell']) <= int(r['Cell_anywhere']) <= int(r['Cell']) + int(r['RefCell']), t


def check(path):
    D = Doc(path); old = lambda t, k: PRINTED.get((t, k), R[t][k]); of = lambda c: ' · '.join("'%s' %d" % x for x in c.items()); some = lambda t, *ks: ', '.join('`%s` ×%s' % ({'Cell': 'Cell<', 'Rc': 'Rc<'}.get(k, k), old(t, k)) for k in ks)
    D.heading("DeepSWE's RUST SUBSET IS **%d OF %d**" % (RUST, ALL)); D.derived('## §1', ['| dataset id | `deep-swe-1-1`, `manifest.json:task_count = %d` |' % ALL]); D.words('## §1', ['| | |', '|---|---|'])
    D.quoted('## §1', 5, "the corpus's address, revision, licence and keys, and its public leaderboard", 'e46bb374d8cc')
    D.phrase('returns **%d**. The dataset has **%d** tasks.' % (sum(ENTRY.values()), ALL)); D.phrase('would have reported %d tasks and every downstream ratio would have been wrong by %.1f%%.' % (sum(ENTRY.values()), 100 * ENTRY['files'] / ALL)); assert ENTRY['files'] == 4
    D.derived('## §3', ['SOURCE A — manifest.json, keyed on the EXACT field `language`', '%s total %d' % (of(A), sum(A.values())), 'SOURCE B — the %d task.toml files, keyed on the EXACT line language = "..."' % ALL, '%s total %d' % (of(B), sum(B.values())),
        'AGREEMENT A vs B: IDENTICAL n_rust = %d of %d' % (RUST, ALL)]); D.phrase('**n_amenable ≤ n_rust = %d < %d.**' % (RUST, FLOOR)); assert RUST < FLOOR
    # the five tasks
    say = {boa: some(boa, *MARKS[:5]), fd: '%s (mtime/ctime/atime sort keys), %s; `--sort random`' % (some(fd, 'SystemTime'), some(fd, 'thread')), oxvg: '%s; %s added lines over a trait-abstracted AST' % (some(oxvg, 'RefCell', 'Cell'), old(oxvg, 'added')),
           pest: '*no S4/S5 marker at all* — spans `generator`, `grammars`, `meta`, `vm`', wasmi: '%s; %s files across the engine executor' % (some(wasmi, 'unsafe'), old(wasmi, 'files'))}
    D.derived('## §5', ['| `%s` | %s | %s | %s | %s | %s |' % (t, R[t]['repo'], R[t]['files'], '**%s**' % old(t, 'crates') if t == pest else old(t, 'crates'), say[t], CLAUSE[t]) for t in CLAUSE], ['| task | repo | files | crates | disqualifying evidence | clause |', '|---|---|---|---|---|---|'])
    fit = sum(not c for c in CLAUSE.values()); D.heading('**`n_amenable` = %d of %d.**' % (fit, RUST)); D.phrase('The measured distribution is **%s**' % ' / '.join(map(str, A.values()))); D.phrase('%d Rust tasks, none amenable, against a threshold of %d.' % (RUST, FLOOR))
    D.derived('## §6', ['| `n_rust` | **%s** of %s | **%d** | ❌ **FAILED**, far outside the band |' % (BAND[0], BAND[1], RUST), '| `n_amenable` | %s, point %s | **%d** | ❌ **FAILED**, below the band |' % (BAND[2], BAND[3], fit)], ['| | registered | measured | |', '|---|---|---|---|'])
    D.words('## §6', ['| shape | *"the likeliest outcome is the unruled middle"* | a clean NO | ❌ |'])
    # the leaderboard: another party's figures. The ratios are of the lines as they stand
    D.words('## §7', ['| model | Pass@1 | avg cost | output tokens | agent steps |', '|---|---|---|---|---|']); board = [re.findall(r'\d+(?:\.\d+)?', x[2].split('|', 2)[2]) for x in D.lines if '## §7' in x[1] and x[2].startswith('| `claude-')]
    D.quoted('## §7', 2, "DeepSWE's public leaderboard as it stood that day", 'ef02e5a5eb76')
    if len(board) == 2 and all(len(b) == 5 for b in board):
        (p, _, c, _, s), (q, _, d, _, u) = [list(map(float, b)) for b in board]; D.phrase('**The lower tier scores %d points lower AND costs %.1f× more AND takes %.1f× the steps.**' % (p - q, d / c, u / s)); D.phrase('(their %d vs %d;' % (q, p)); D.phrase('DeepSWE lets it run to %d steps' % u)
    # ERRATUM 1
    D.derived('## ⚠️ ERRATUM 1', ['%s crates %s printed, %s are' % (oxvg, old(oxvg, 'crates'), R[oxvg]['crates']), '%s added lines %s printed, %s are' % (oxvg, old(oxvg, 'added'), R[oxvg]['added']), *('%s Cell< %s printed, %s are %s RefCell' % (t, old(t, 'Cell'), R[t]['Cell'], R[t]['RefCell']) for t in (oxvg, boa))])
    # the numbers that the headings have in words
    D.heading('%s INDEPENDENT DERIVATIONS' % spelt(D.points('## §3 ', 'SOURCE [AB] ')).upper()); D.heading('%s figures of the table in §5' % spelt(len(PRINTED)))
    reason_notes.stand(D, N)      # the figures of the erratum of 2026-12-23 on reasons
    return D


main(check, os.path.join(ROOT, N + '.md'), '461827b396d0', '8ab5b5bd724b')
