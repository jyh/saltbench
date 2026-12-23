"""episode_manifests.py: the S2-Lean episodes' manifests as rows, for the RESULT-*-tables-verify.py files. A path ends in .tar (every */manifest.json in
it), in .json (one object, an episode to a key), or is a pattern of manifest files. An episode that comes twice is an error, and so is a path that gives none.
`gov` and `tok` are two meters: metered_sum_governing and metered_sum. They are about a thousand tokens apart, so a figure has to say which it is."""
import glob, json, os, re, tarfile

EVIDENCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../evidence')


def episodes(*paths):
    out = []
    for path in paths:
        path = os.path.join(EVIDENCE, path); had = len(out)
        if path.endswith('.tar'):
            with tarfile.open(path) as t:
                out += [json.load(t.extractfile(m)) for m in t.getmembers() if m.name.endswith('/manifest.json')]
        elif '*' in path:
            for name in sorted(glob.glob(path)):
                with open(name, encoding='utf-8') as f:
                    out.append(json.load(f))
        else:
            with open(path, encoding='utf-8') as f:
                out += json.load(f).values()
        assert len(out) > had, 'no episode in %s' % path
    assert len({m['episode'] for m in out}) == len(out), 'an episode comes twice'
    return [dict(ep=m['episode'], arm=m['arm'], stage=m['stage'], pid=int(re.fullmatch(r'problem_(\d+)', m['instance_id'])[1]), cls=m['check']['class'], term=m['termination'], tok=m['metered_sum'],
                 gov=m['metered_sum_governing'], calls=m['calls'], cap=m['max_turns'], wall=m['wall_s'], start=m['start_utc'], end=m['end_utc'], axioms=m['check'].get('axioms') or {},
                 regime=(m['max_turns'], m['wall_ceiling_s'], m['token_ceiling'], m['model_requested'], m['effort']), models=set(m['models']), raw=m) for m in out]


def pick(rows, arm, stage):
    """the rows of one arm and one stage, one to a problem"""
    got = [r for r in rows if (r['arm'], r['stage']) == (arm, stage)]
    assert got and len({r['pid'] for r in got}) == len(got), 'no row, or two for a problem: %s %s' % (arm, stage)
    return got


def floor90(values):
    """the value nine tenths of the way up, counted from 0 and rounded down: the p90 of these results. The instrument's own line takes the one above it."""
    return sorted(values)[int(.9 * (len(values) - 1))]
