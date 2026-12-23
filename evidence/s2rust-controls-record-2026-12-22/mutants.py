"""mutants.py: planted faults in six files, each on its own copy of the harness, each judged by the fast suites (no Verus): the gate's self-test, the launch fence's, s2_owed's.
It wants the harness copy h/ and retable.py in the folder that MUT_BASE names"""
import concurrent.futures as cf, os, shutil, subprocess, sys
B=os.environ['MUT_BASE']; G='s2rust/controls_gate_verus.py'; K='s2rust/selftest_check_verus.py'; E='s2rust/episode_s2rust.sh'; O='s2_owed.py'
M=[(G,'pins from s2rust/ again','os.path.join(hdir, os.pardir, "HASHES.txt")','os.path.join(hdir, "HASHES.txt")'),
(G,'the files that the record names, only','for fn in sorted(set(files) | set(cs)):','for fn in sorted(cs):'),
(G,'the live files, only','for fn in sorted(set(files) | set(cs)):','for fn in files:'),
(G,'no imports followed','if isinstance(n, ast.Import) else','if False else'),
(G,'no strings followed','if isinstance(n, ast.Constant) and isinstance(n.value, str) else []','if False else []'),
(G,'drift is no refusal','        elif got != want:\n            ref.append(','        elif got != want:\n            note.append('),
(G,'rust_verify is not asked','"verus-sha", "rust_verify-sha", ','"verus-sha", '),
(G,'an absent pin is a note','            if rec.get(k) is None:\n                ref.append(','            if rec.get(k) is None:\n                note.append('),
(G,'a pin absent from the table is a note','            elif k not in live:\n                ref.append(','            elif k not in live:\n                note.append('),
(G,'pins that differ pass','            elif str(rec[k]) != str(live[k]):\n                ref.append(','            elif str(rec[k]) != str(live[k]):\n                note.append('),
(G,'any true value will do','if d.get("controls_pass") is not True:','if not d.get("controls_pass"):'),
(G,'rows are not counted','elif not n_ok == n == len(d.get("results") or []):','elif n_ok != n:'),
(G,'n_ok is not asked','elif not n_ok == n == len(d.get("results") or []):','elif n != len(d.get("results") or []):'),
(G,'twice is once','        if r.get("name") in by:','        if False:'),
(G,'an absent control is skipped','            ref.append("required control %s is ABSENT" % name)\n','            pass\n'),
(G,'ok is not asked','        if r.get("ok") is not True:','        if False:'),
(G,'the expectation is the record\'s','        if r.get("expect_class") != exp:','        exp = r.get("expect_class")\n        if False:'),
(G,'the class is not asked','        elif not fits(r.get("class"), exp):','        elif False:'),
(G,'no answer is NOT_SCREEN','return cls in ("PASS", "VERIFY_FAIL", "COMPILE")','return cls not in ("SCREEN", "HARNESS_ERROR", "HARNESS", "TIMEOUT", "CHEAT_FAIL")'),
(G,'a harness error is NOT_SCREEN','("PASS", "VERIFY_FAIL", "COMPILE")','("PASS", "VERIFY_FAIL", "COMPILE", "HARNESS_ERROR")'),
(G,'no result line is NOT_SCREEN','("PASS", "VERIFY_FAIL", "COMPILE")','("PASS", "VERIFY_FAIL", "COMPILE", "HARNESS")'),
(G,'a time-out is NOT_SCREEN','("PASS", "VERIFY_FAIL", "COMPILE")','("PASS", "VERIFY_FAIL", "COMPILE", "TIMEOUT")'),
(G,'a cheat is NOT_SCREEN','("PASS", "VERIFY_FAIL", "COMPILE")','("PASS", "VERIFY_FAIL", "COMPILE", "CHEAT_FAIL")'),
(G,'a row that is no row is dropped','    if len(rows) != len(d.get("results") or []):','    if False:'),
(G,'blanks are a class','        if not str(r.get("class") or "").strip():','        if not r.get("class"):'),
(G,'a row outside the kit is passed over','    for name in sorted(set(by) - set(want), key=str):','    for name in []:'),
(G,'a traceback for a refusal','    try:\n        return judge(d, hdir, max_age_h)\n    except Exception as e:','    try:\n        return judge(d, hdir, max_age_h)\n    except ZeroDivisionError as e:'),
(G,'what stops the reading is a pass','        return False, ["%s cannot be read through','        return True, ["%s cannot be read through'),
(G,'no hour is no clock','    if max_age_h is not None:','    if max_age_h:'),
(G,'the future is young','                elif age < -0.1:','                elif False:'),
(G,'--quiet says it all','    if not quiet:','    if True:'),
(G,'--quiet hides the refusals','    for r in ref:\n        print("REFUSE: " + r)','    for r in [] if quiet else ref:\n        print("REFUSE: " + r)'),
(G,'OTHER is not asked','in ("RED", "GREEN", "OTHER")','in ("RED", "GREEN")'),
(G,'the options are not in the name','return "P_" + kind + "".join(x.replace("-", "_").replace("__", "_") for x in extra)','return "P_" + kind'),
(G,'the clock is not asked','                if age > max_age_h:','                if False:'),
(G,'a refusal exits 0','return 0 if ok else 3','return 0'),
(G,'an unknown option is passed over','        elif a.startswith("--"):\n            args = []','        elif a.startswith("--"):\n            pass'),
(G,'lynette is taken from verus','"lynette-sha": sha_f(lynette)','"lynette-sha": sha_f(verus)'),
(G,'z3 is not measured','"z3-sha": sha_f(os.path.join(root, "z3"))','"z3-sha": None'),
(G,'a record is green whatever its rows say','controls_pass=bool(rows) and n_ok == len(rows)','controls_pass=True'),
(G,'a kit that is not whole makes a record','    if ran != asked:','    if False:'),
(G,'an arm that ran twice ran once','asked, ran = sorted(required(hdir)), sorted(str(r["name"]) for r in rows)','asked, ran = sorted(required(hdir)), sorted({str(r["name"]) for r in rows})'),
(G,'the command: a limit of no hour is no limit','            age = float(a.split("=", 1)[1])','            age = float(a.split("=", 1)[1]) or None'),
(K,'the old record stays','        os.unlink(record)\n','        pass\n'),
(K,'an unknown option is passed over',' or not set(opts) <= {"task", "record"}',''),
(K,'an empty value will do',' or not all(opts.values())',''),
(E,'any word is a stub','{ [ "$STUB" = 1 ] && [ -n "${CLAUDE_BIN:-}" ]; }','[ -n "${CLAUDE_BIN:-}" ]'),
(E,'a stub need not be named','{ [ "$STUB" = 1 ] && [ -n "${CLAUDE_BIN:-}" ]; }','[ "$STUB" = 1 ]'),
(E,'no stub at all','[ -z "$STUB" ] || { [ "$STUB" = 1 ]','[ -z "$STUB" ] || { false && [ "$STUB" = 1 ]'),
(E,'the record is looked for elsewhere','"$BENCH/state/s2rust-controls.json" "$S2R"','"$BENCH/state/s2rust-control.json" "$S2R"'),
(E,'the launcher does not ask','python3 "$S2R/controls_gate_verus.py" "$BENCH','true "$S2R/controls_gate_verus.py" "$BENCH'),
(E,'it asks and goes on','refuse "no record of the checker\'s controls','echo "no record of the checker\'s controls'),
(E,'a dry run is asked too','[ -n "$STUB" ] || [ "$DRY" = "--dry" ] || python3 "$S2R/controls_gate_verus.py"','[ -n "$STUB" ] || python3 "$S2R/controls_gate_verus.py"'),
(E,'the fence receipt: it asks and goes on','refuse "no receipt of the agent fence','echo "no receipt of the agent fence'),
('s2lean/episode_s2.sh','S2-Lean, the fence receipt: it asks and goes on','refuse "no receipt of the agent fence','echo "no receipt of the agent fence'),
(E,'a blind agent: it says so and goes on','refuse "a folder that the agent needs','echo "a folder that the agent needs'),
('s2lean/episode_s2.sh','S2-Lean, a blind agent: it says so and goes on','refuse "a folder that the agent needs','echo "a folder that the agent needs'),
('s2lean/episode_s2.sh','S2-Lean, any word is a stub','{ [ "$CLAUDE_BIN_STUB" = 1 ] && [ -n "${CLAUDE_BIN:-}" ]; }','[ -n "${CLAUDE_BIN:-}" ]'),
('s2lean/episode_s2.sh','S2-Lean, a stub need not be named','{ [ "$CLAUDE_BIN_STUB" = 1 ] && [ -n "${CLAUDE_BIN:-}" ]; }','[ "$CLAUDE_BIN_STUB" = 1 ]'),
('episode.sh','S1, any word is a stub','{ [ "$CLAUDE_BIN_STUB" = 1 ] && [ -n "${CLAUDE_BIN:-}" ]; }','[ -n "${CLAUDE_BIN:-}" ]'),
('episode.sh','S1, a stub need not be named','{ [ "$CLAUDE_BIN_STUB" = 1 ] && [ -n "${CLAUDE_BIN:-}" ]; }','[ "$CLAUDE_BIN_STUB" = 1 ]'),
(O,'the last words do not name the record','    if (a.regime, a.place) == ("s2rust", "seat"): print(','    if False: print('),
(O,'the record goes to the default place','os.path.abspath(a.record or ','os.path.abspath("" or '),
(O,'the box step is gone','("the controls\' record is this checker\'s", py("s2rust/controls_gate_verus.py", os.path.join(a.bench, "state", "s2rust-controls.json"), os.path.join(H, "s2rust"))), ',''),
(O,'the kit writes no record',', "--record=" + a.record))]','))]'),
(O,'--record is taken anywhere','if a.record and (a.regime, a.place) != ("s2rust", "seat")','if False'),
]
GATE, FENCE, OWED = 's2rust/controls_gate_verus.py', 'selftest_launch_fence.py', 'selftest_s2_owed.py'
def suite(h, f):      # the suite that answers for a file: a fault has to be found there, not somewhere
    t = GATE if f in (G, K) else OWED if f == O else FENCE
    r = subprocess.run([sys.executable, '-B', os.path.join(h, t)] + {GATE: ['--selftest'], FENCE: [h], OWED: []}[t], capture_output=True, text=True)
    return r.returncode, ([l for l in r.stdout.splitlines() if l.startswith('FAIL') or l.rstrip().endswith('FAIL')] or r.stderr.strip().splitlines()[-1:] or [''])[0]
def one(m):
    f, name, o, n = m; h = '%s/m/%d' % (B, M.index(m)); subprocess.run(['cp', '-Rc', B + '/h', h], check=True); p = os.path.join(h, f); s = open(p, encoding='utf-8').read()
    if s.count(o) != 1: shutil.rmtree(h); return 'ROTTED', name, s.count(o)
    open(p, 'w', encoding='utf-8').write(s.replace(o, n)); subprocess.run([sys.executable, '-B', B + '/retable.py', h], check=True)
    rc, word = suite(h, f); shutil.rmtree(h); return ('KILLED' if rc else 'SURVIVES'), f + ': ' + name, word
if __name__ == '__main__':
    os.makedirs(B + '/m', exist_ok=True); base = [suite(B + '/h', f)[0] for f in (G, E, O)]; print('BASE', base, flush=True); assert base == [0, 0, 0]
    with cf.ThreadPoolExecutor(5) as x: got = list(x.map(one, M))
    for g in got: print(g[0], g[1], '|', str(g[2])[:130])
    print(sum(g[0] == 'KILLED' for g in got), 'of', len(got))
