#!/usr/bin/env python3
"""neon_ctl.py <workdir> [--fetch HOST] (bench r269) - the NCN block's ctl_census.tsv "by the tracked ctl_census.py --join, as NCA did"
(the NCN RESULT frame, input 2). NCA's OWN functions run unchanged: saltbench origin/main's nca_cells_gen.py (join_input, fetch_ctl,
derive_ctl) is loaded from its git blob, and only two module globals are re-bound: HERE (the workdir) and population() (NCN's 36
manifest rows from neon_cells_gen.py's population(), as NCA's row dicts). The tracked ctl_census.py is main's blob, placed where NCA's
fetch_ctl looks for it (<workdir>/../o37-agy-ctl-read-census-2026-11-25/). <workdir> must hold the CHAIN-END cell_facts.json.
Every Neon cell is FRESH, so each is read in its own standing root. NCA's printed '(of 96)' is its own text; the population here is 36.
Steps: (1) join_input → ctl_census_join_input.tsv; (2) with --fetch HOST: fetch_ctl (the tool's --selftest on HOST first, then --join),
then derive_ctl → ctl_census.tsv. Read-only on the cells; it writes only in <workdir> and a ~/bench-dry/nca-wca-ctl-<pid> dir on HOST."""
import importlib.util, os, subprocess, sys
SB = os.path.expanduser('~/projects/claude/saltbench')
R = os.environ.get('NEON_GEN_DIR') or sys.exit('REFUSE: NEON_GEN_DIR is not set (the dir holding neon_cells_gen.py and manifests/)')
PINS = {'evidence/blockNCA-WCA-result-2026-11-24/nca_cells_gen.py': 'b0b8f846236c',
        'evidence/o37-agy-ctl-read-census-2026-11-25/ctl_census.py': '3c9cb8366f7e'}
W = os.path.abspath(sys.argv[1]); fetch = sys.argv[3] if sys.argv[2:3] == ['--fetch'] else None
os.makedirs(os.path.join(W, '..', 'o37-agy-ctl-read-census-2026-11-25'), exist_ok=True)
for path, pin in PINS.items():
    b = subprocess.run(['git', '-C', SB, 'rev-parse', 'origin/main:' + path], capture_output=True, text=True).stdout.strip()
    if b[:12] != pin:
        sys.exit('REFUSE: origin/main:%s is %s, not the pin %s' % (path, b[:12] or 'ABSENT', pin))
    body = subprocess.run(['git', '-C', SB, 'show', 'origin/main:' + path], capture_output=True, text=True, check=True).stdout
    dest = os.path.join(W, os.path.basename(path)) if 'nca_cells_gen' in path else os.path.join(W, '..', 'o37-agy-ctl-read-census-2026-11-25', 'ctl_census.py')
    open(dest, 'w').write(body)
    got = subprocess.run(['git', 'hash-object', dest], capture_output=True, text=True).stdout[:12]
    if got != pin:
        sys.exit('REFUSE: %s written reads %s, not %s' % (dest, got, pin))
    print('PIN %s %s (origin/main) -> %s' % (pin, path, os.path.relpath(dest, W)))
sys.path.insert(0, R); import neon_cells_gen as neon
ncn = [dict(block=p['block'], root=p['root'], problem=p['problem'], arm=p['arm']) for p in neon.population() if p['block'] == 'NCN']
if len(ncn) != 36:
    sys.exit('REFUSE: NCN reads %d rows, not 36' % len(ncn))
spec = importlib.util.spec_from_file_location('nca_cells_gen', os.path.join(W, 'nca_cells_gen.py'))
nca = importlib.util.module_from_spec(spec); spec.loader.exec_module(nca)
nca.HERE = W; nca.population = lambda: ncn
nca.join_input()
if fetch:
    nca.fetch_ctl(fetch)
    nca.derive_ctl()
