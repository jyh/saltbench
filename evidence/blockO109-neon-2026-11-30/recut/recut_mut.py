import os, subprocess, sys, tempfile
SRC = open(sys.argv[1]).read()
M = {"R1 UNREAD reads as 0": [("        return float(s)\n    except (TypeError, ValueError):\n        return None", "        return float(s)\n    except (TypeError, ValueError):\n        return 0.0")],
     "R2 mean for median (walls)": [("        med[arm] = statistics.median(xs)", "        med[arm] = statistics.mean(xs)")],
     "R3 gap left out of the pace": [("    pace = statistics.median([s for _, s, _ in lane]) + (statistics.median(gaps) if gaps else 0)", "    pace = statistics.median([s for _, s, _ in lane])")],
     "R4 pool per cell over all cells": [("        ppc = (before - after) / cells_between", "        ppc = (before - after) / max(1, remaining)")],
     "R5 a gap across chains counted": [("            if chain.get(lane[i][2]) == chain.get(lane[i + 1][2])]", "            ]")],
     "R6 WCN left out of projection A": [("(NCN|WCN) (\\S+)", "(NCN) (\\S+)")]}
for n, subs in M.items():
    s = SRC
    for a, b in subs:
        assert s.count(a) == 1, (n, s.count(a)); s = s.replace(a, b)
    d = tempfile.mkdtemp(); p = os.path.join(d, 'm.py'); open(p, 'w').write(s)
    r = subprocess.run([sys.executable, '-I', p, '--selftest'], capture_output=True, text=True)
    print('%-34s rc=%d %s · FAIL arms %d' % (n, r.returncode, 'KILLED' if r.returncode else 'SURVIVED', r.stdout.count('  FAIL')))
