"""chat round 2 (agent02): the in-sample reads of C54 and NEW1 (C52 + C41c) removed one at a time, with the wrong calls
listed by gap (#j = the gap before event j). C3_r1 = C1 without the seam jump (agent01 idea 99, round-1 extraction from
agent01's code); C52nj = C52 without the seam jump; C41core = C41 without its two seam-step blocks; C11 = C53 without
agent03's 5-10 min post-seam filter. run: python3 ablate2.py"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, HERE)
import score_all as S  # noqa: E402
import detail2  # noqa: E402
import score2 as S2  # noqa: E402

S2.UNIONS.update({'C54_nojump': ['C3_r1', 'C16', 'C41c'], 'C54_core': ['C1', 'C16', 'C41core'],
                  'C54_none': ['C3_r1', 'C16', 'C41core']})
if __name__ == '__main__':
    print('| id | members | C/P 1min | C/P 3min | lead17 1min / 3min | wrong calls by gap 1min | wrong calls by gap 3min |')
    print('|---|---|---|---|---|---|---|')
    for c in ('C54', 'C54_nojump', 'C54_core', 'C54_none', 'NEW1', 'N2_nojump', 'N2_core', 'N2_none', 'C53', 'C11',
              'U53c', 'N1_noI', 'N1_core', 'N1_none'):
        p = S2.preds(c); cells = []; sc = {}
        for k in ('1min', '3min'):
            d = S.load(k); x = S.score(k, p[k]); sc[k] = x
            g = {}
            for T, kd, o in detail2.ok_of(k, detail2.rows(k, p[k])):
                if not o:
                    j = int(np.searchsorted(d['evi'], T, side='right')); g[j] = g.get(j, 0) + 1
            cells.append(', '.join('#%d: %d' % (j, n) for j, n in sorted(g.items())) or 'none')
        print('| %s | %s | %d/%d | %d/%d | %s / %s | %s | %s |' % (
            c, ' + '.join(S2.UNIONS.get(c, [c])), sc['1min']['C'], sc['1min']['P'], sc['3min']['C'], sc['3min']['P'],
            sc['1min']['lead17'], sc['3min']['lead17'], cells[0], cells[1]))
