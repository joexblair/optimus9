"""Chat round 4 (agent06): base at ws60r level and days held for NEW1 = C54 + T5 (turn part on all five lines).
Base rows: agent04's own stored base rows of C1, C16 and C41c (agent04/chat1/preds/*.json 'b<table>') plus every
turn-rule extremum (dp 10) of the five lines (r4/preds_a10t.json BT5). D.base_at_level, level split only; a day is held
when that day's precision is above that day's base at level.
Run: python3 -B r4_base1.py > r4_base1.txt
"""
import glob, json, sys, io
import numpy as np
sys.dont_write_bytecode = True
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ME)
import r1_score as S
_o = sys.stdout; sys.stdout = io.StringIO()
sys.path.insert(1, ROOT)
import data as D
sys.stdout = _o
T = ('1min', '3min')
P = {}
for f in sorted(glob.glob(ME + '/r4/preds_*.json')):
    P.update(json.load(open(f)))
U = lambda *m: {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}
L = U(P['C1'], P['C16'], P['C41c'], P['T5'])
a4 = {c: json.load(open(ROOT + '/agent04/chat1/preds/%s.json' % c)) for c in ('C1', 'C16', 'C41c')}
print('| id | table | C/P | median lead | base rows scored | base C/P | above 50 | below 50 | base at level | days held |')
print('|---|---|---|---|---|---|---|---|---|---|')
for k in T:
    t = S.table(k); d, ei, ek = t['d'], t['ei'], t['ek']
    rows = set().union(*[{tuple(p[:2]) for p in a4[c]['b' + k]} for c in a4]) | {tuple(x) for x in P['BT5'][k]}
    br, bo = [], []
    for s, kind in sorted(rows):
        r = t['row'].get(s)
        if r is None or not d['in_window'][r]:
            continue
        j = int(np.searchsorted(ei, r, side='right'))
        if j < len(ei):
            br.append(r); bo.append(ek[j] == kind)
    sc = S.score(k, L[k]); ir = [r for r, _, _, _ in sc['_rows']]
    lv, per = D.base_at_level(d, br, bo, ir)
    br_a, bo_a = np.array(br), np.array(bo); held = 0
    for day in S.DAYS:
        c, n = sc['per_day'][day]
        if not n:
            continue
        m = np.array([str(d['date'][r]) == day for r in br])
        lvd, _ = D.base_at_level(d, br_a[m].tolist(), bo_a[m].tolist(), [r for r in ir if str(d['date'][r]) == day])
        held += (c / n) > lvd
    print('| NEW1 = C54 + T5 | %s | %d/%d | %s | %d | %d/%d | %d/%d | %d/%d | %.3f | %d/7 |' % (
        k, sc['C'], sc['P'], sc['lead1'], len(br), sum(bo), len(bo), per[1][0], per[1][1], per[0][0], per[0][1], lv, held))
    print('| per day | %s | %s |' % (k, ' '.join('%s %d/%d' % (x, *sc['per_day'][x]) for x in S.DAYS)), '| | | | | | | |')
