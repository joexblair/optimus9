"""chat round 1 (agent02): split each candidate's predictions by ws60r at the prediction row: beyond the fence
(ws60r < 23 or > 77) / inside (23 <= ws60r <= 77). Per part: C/P, the order control at the same rows (the kind opposite
to the last ws60r-to-oob at or before T), events predicted, and the events where that part holds the earliest correct
prediction. run: python3 inside.py C11 C46 ..."""
import json
import sys

import numpy as np

import score_all as S


def part(k, preds, inside):
    d = S.load(k)
    w = d['ws60r']
    keep = [p for p in preds if (23 <= w[d['row'][p[0]]] <= 77) == inside]
    return S.score(k, keep)


if __name__ == '__main__':
    print('| id | table | part | C/P | order ctrl C/P | events | median lead | events where this part is earliest |')
    print('|---|---|---|---|---|---|---|---|')
    for c in sys.argv[1:]:
        p = json.load(open('%s/preds/%s.json' % (S.HERE, c)))
        for k in ('1min', '3min'):
            full = S.score(k, p[k])
            for nm, ins in (('beyond', False), ('inside', True)):
                x = part(k, p[k], ins)
                first = [j for j, v in x['lead_by_event'].items() if v is not None and v == full['lead_by_event'][j]]
                o = x['order']
                print('| %s | %s | %s | %d/%d | %d/%d | %d/17 | %s | %d: %s |' % (
                    c, k, nm, x['C'], x['P'], o[0], o[1], x['ev'], x['lead'], len(first),
                    ','.join('#%d' % j for j in first)))
