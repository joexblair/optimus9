"""round 4: does C78 / C79 keep growing? Add each causal candidate's calls (one at a time) to C78 and to C79 and
score the union with the same scorer. Only candidates whose lines fit the slot are added to C79 (no ws5r). Candidates
that read rows after T (C41, C48 and the unions holding them) are left out. Parts: round-1 dumps (agent07/r1/preds,
each from its author's code, reproduced in round 1) and the fresh round-4 dumps. Read only; prints markdown.
python3 -B grow4.py"""
import json, sys
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r4')
import score4 as S4
S = S4.S
FIVE = {'ws3r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'}
LINES = {}
import re
for c in range(1, 51):
    if c in (41, 48):
        continue
    LINES['r1:C%d' % c] = None
# lines per candidate id (from the candidate list)
L = {1: 'ws3r ws10r ws15r ws30r ws60r', 2: 'ws3r ws10r ws15r ws30r ws60r', 3: 'ws3r ws10r ws15r ws30r ws60r',
     4: 'ws3r ws60r', 5: 'ws3r ws10r ws15r ws30r ws60r', 6: 'ws3r ws15r ws30r ws60r', 7: 'ws3r ws15r ws30r ws60r',
     8: 'ws3r ws15r ws30r ws60r', 9: 'ws3r ws60r', 10: 'ws3r ws15r ws30r ws60r', 11: 'ws3r ws5r ws10r ws15r ws30r ws60r',
     12: 'ws3r ws15r ws30r ws60r', 13: 'ws3r ws30r ws60r', 14: 'ws3r ws60r', 15: 'ws5r ws15r ws30r ws60r',
     16: 'ws3r ws5r ws10r ws15r ws30r ws60r', 17: 'ws3r ws5r ws30r ws60r', 18: 'ws3r ws30r ws60r', 19: 'ws3r ws5r ws60r',
     20: 'ws5r ws30r ws60r', 21: 'ws3r ws5r ws10r ws15r ws30r', 22: 'ws30r', 23: 'ws3r ws5r ws10r ws15r ws30r',
     24: 'ws3r ws5r ws10r ws15r ws30r', 25: 'ws3r ws5r ws10r ws15r ws30r', 26: 'ws10r ws60r', 27: 'ws10r ws30r ws60r',
     28: 'ws10r ws30r ws60r', 29: 'ws10r ws15r ws30r ws60r', 30: 'ws10r ws30r ws60r', 31: 'ws3r ws10r ws15r ws30r',
     32: 'ws3r ws10r ws15r ws30r', 33: 'ws3r ws10r ws15r ws30r', 34: 'ws15r ws30r', 35: 'ws3r ws5r ws10r ws15r ws30r',
     36: 'ws3r ws60r', 37: 'ws10r ws30r ws60r', 38: 'ws3r ws5r ws10r ws15r ws30r ws60r', 39: 'ws5r ws60r',
     40: 'ws3r ws10r ws30r ws60r', 42: 'ws3r ws10r ws30r', 43: 'ws3r ws5r ws10r ws15r ws30r', 44: 'ws10r ws30r',
     45: 'ws10r ws15r ws30r', 46: 'ws3r ws5r ws10r ws15r ws30r ws60r', 47: 'ws3r ws5r ws10r ws60r', 49: 'ws3r ws5r ws10r ws30r ws60r',
     50: 'ws5r ws60r'}
ADD = {'r1:C%d' % c: set(v.split()) for c, v in L.items()}
ADD['A03NEW1'] = set('ws3r ws5r ws10r ws15r ws30r ws60r'.split())
ADD['T5'] = set('ws3r ws5r ws10r ws15r ws30r ws60r'.split())
ADD['C12'] = set('ws3r ws15r ws30r ws60r'.split())
ADD['C47'] = set('ws3r ws5r ws10r ws60r'.split())
ADD['C48c'] = set('ws3r ws60r'.split())
HZ = {26, 27, 28, 29, 30}   # agent06's W60 / S1 windows: scored here with the common window (until the next event)


def sc(P, k):
    d, ev, idx, evi, evk = S.get(k)
    r = S.score(k, P, sub=False)
    lf = r['per_event_lead_first']
    return r['C'], r['P'], r['ev'], r['dirty'], float(np.mean([lf.get(j, 0) for j in range(len(evi))]))


rows = []
for base in ('C78', 'C79'):
    B0 = {k: S4.preds(base, k) for k in ('1min', '3min')}
    b0 = {k: sc(B0[k], k) for k in B0}
    for m, ln in ADD.items():
        if base == 'C79' and not ln <= FIVE:
            continue
        out = {}
        for k in ('1min', '3min'):
            P = sorted(set(B0[k]) | set(S4.part(m, k)))
            out[k] = sc(P, k)
        gain = min(out[k][4] for k in out) - min(b0[k][4] for k in b0)
        rows.append((base, m, out, gain))
    rows.append((base, '(none)', b0, 0.0))
print('| base | added part | 1min C/P | 3min C/P | events | gaps with a wrong 1min / 3min | lead17 1min / 3min | lower-table lead17 gain |')
print('|---|---|---|---|---|---|---|---|')
for base, m, o, g in sorted(rows, key=lambda r: (r[0], -(r[3] if r[2]['1min'][3] + r[2]['3min'][3] == 0 else -999))):
    if m != '(none)' and g <= 0.05 and o['1min'][3] + o['3min'][3] == 0:
        continue
    print('| %s | %s | %d/%d | %d/%d | %d / %d | %d / %d | %.1f / %.1f | %+.1f |' % (
        base, m, o['1min'][0], o['1min'][1], o['3min'][0], o['3min'][1], o['1min'][2], o['3min'][2], o['1min'][3],
        o['3min'][3], o['1min'][4], o['3min'][4], g))
print('parts tried: C78 %d, C79 %d; rows not shown = 0 wrong and no lower-table gain' % (
    sum(1 for r in rows if r[0] == 'C78') - 1, sum(1 for r in rows if r[0] == 'C79') - 1))
