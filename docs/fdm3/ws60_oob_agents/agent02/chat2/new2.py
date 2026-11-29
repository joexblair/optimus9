"""chat round 2 (agent02): NEW1a (a sensitivity row, not proposed) = C52 (agent01 r1 NEW2) OR C41c (C41 with agent04's causal running-median seam-step
thresholds), every call kept only when its kind is armed at T (armed2.armed: over77 armed when ws60r has been under 50
at some row since its last cross over 77; under23 the mirror). C52's own calls are all armed by its rule, so the filter
removes one C41c call per table (the proposed NEW1 is C52 + C41c WITHOUT this filter): 2026-09-28 18:48:00 over77 (ws60r 74.6, 12 min before the uncounted over77 cross of
2026-09-28 19:00:00). Lines: ws3r ws10r ws15r ws30r ws60r (C1's set).
Base = every agent01 xback extremum of ws3r, ws10r, ws15r, ws30r (C52's base) OR every agent09 stretch extremum of
ws3r, ws10r (C41's base), per kind at ws60r level (detail2.level_base). Writes preds/NEW1a.json. run: python3 new2.py"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, HERE)
import score_all as S  # noqa: E402
import detail2 as DT  # noqa: E402
import armed2 as AR  # noqa: E402
import score2 as S2  # noqa: E402

if __name__ == '__main__':
    raw = S2.preds('NEW1')                       # C52 + C41c, as is (detail2's union table; my round-2 NEW1)
    out = {}
    for k in ('1min', '3min'):
        d = S.load(k); ao, au = AR.armed(k)
        out[k] = [[t, kd] for t, kd in raw[k] if (ao if kd == 'over77' else au)[d['row'][t]]]
        dropped = [(t, kd) for t, kd in raw[k] if [t, kd] not in out[k] and d['in_window'][d['row'][t]]]
        print(k, 'dropped (unarmed, in window):', dropped)
    json.dump(out, open(os.path.join(HERE, 'preds', 'NEW1a.json'), 'w'))
    S2.UNIONS.pop('NEW1a', None)
    DT.BASE['NEW1a'] = ['B_C52', 'B_C41']
    bb = DT.base_block('NEW1a')
    print('| table | C/P | base at level | events | median lead | stable lead (median) | lead17 | gaps w/ wrong | held | ' + ' | '.join(S.DAYS) + ' |')
    print('|---|---|---|---|---|---|---|---|---|' + '---|' * 7)
    for k in ('1min', '3min'):
        x = S.score(k, [tuple(p) for p in out[k]])
        print('| %s | %d/%d | %.4f | %d/17 | %s | %s | %s | %d | %d/7 | %s |' % (
            k, x['C'], x['P'], bb[k]['base'], x['ev'], x['lead'], x['stable'], x['lead17'], x['gap_wrong'], bb[k]['held'],
            ' | '.join('%d/%d' % tuple(x['per_day'][dd]) for dd in S.DAYS)))
        print('   lead by event', [x['lead_by_event'][j] for j in range(17)])
