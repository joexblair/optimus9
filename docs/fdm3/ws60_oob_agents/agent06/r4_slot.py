"""Chat round 4 (agent06): the two splits in this round's messages, and the ws60r-only fence control beside the vote.

 1. slot 1: C78 (C54 + i52 as written, ws3r ws5r ws10r) against C54 + T5 (turn part on all five fence lines; agent05's
    U2 = agent01's round-4 NEW1)
 2. slot 5: C12 + T1 (turn part on ws3r only; agent10's round-4 NEW2) against C12 + T3a (turn part on ws3r ws15r ws30r;
    agent01's round-4 NEW3)
 3. fence control (reads no line but ws60r): at every in-window row, ws60r < 23 calls over77 and ws60r > 77 calls
    under23. Per event, its earliest-correct lead, beside each voted rule's.
Run: python3 -B r4_slot.py > r4_slot.txt
"""
import glob
import json
import sys

sys.dont_write_bytecode = True
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
sys.path.insert(0, ME)
import r1_score as S  # noqa: E402

T = ('1min', '3min')
P = {}
for f in sorted(glob.glob(ME + '/r4/preds_*.json')):
    P.update(json.load(open(f)))
U = lambda *m: {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}  # noqa: E731
C54 = U(P['C1'], P['C16'], P['C41c'])
R = {'C78': U(C54, P['T52']), 'C54+T5': U(C54, P['T5']), 'C79': U(P['C65'], P['T4']), 'C47': P['C47'],
     'C56+T1': U(P['C56'], P['T1']), 'C12+T1': U(P['C12'], P['T1']), 'C12+T3a': U(P['C12'], P['T3a'])}
FC = {}
for k in T:
    t = S.table(k)
    d = t['d']
    w = d['ws60r']
    FC[k] = [(str(d['ts_utc'][i]), 'over77' if w[i] < 23 else 'under23') for i in range(len(w))
             if d['in_window'][i] and (w[i] < 23 or w[i] > 77)]
R['fence control'] = FC
SC = {(c, k): S.score(k, R[c][k]) for c in R for k in T}

print('## 1-2. Per event, earliest-correct lead (min), 1min / 3min, where a pair differs')
print()
print('| pair | event (1min row) | kind | A | B |')
print('|---|---|---|---|---|')
t1 = S.table('1min')
for a, b in (('C78', 'C54+T5'), ('C12+T1', 'C12+T3a')):
    for j in range(17):
        va = tuple(SC[(a, k)]['_lead1'].get(j, 0) for k in T)
        vb = tuple(SC[(b, k)]['_lead1'].get(j, 0) for k in T)
        if va != vb:
            print('| %s vs %s | %s | %s | %d / %d | %d / %d |' % (a, b, t1['d']['ts_utc'][t1['ei'][j]], t1['ek'][j], *va,
                                                                   *vb))
print()
print('| id | 1min C/P | 3min C/P | events | gaps with a wrong 1m / 3m | lead17 1m / 3m |')
print('|---|---|---|---|---|---|')
for c in R:
    s1, s3 = SC[(c, '1min')], SC[(c, '3min')]
    l1, l3 = (sum(s['_lead1'].values()) / 17.0 for s in (s1, s3))
    print('| %s | %d/%d | %d/%d | %d / %d | %d / %d | %.1f / %.1f |' % (
        c, s1['C'], s1['P'], s3['C'], s3['P'], s1['ev'], s3['ev'], s1['gaps'] - s1['clean'], s3['gaps'] - s3['clean'],
        l1, l3))

print()
print('## 3. Each voted rule against the fence control, earliest-correct lead per event (min), 1min / 3min')
print()
COLS = ('fence control', 'C54+T5', 'C79', 'C47', 'C56+T1', 'C12+T3a')
print('| # | event (1min row) | kind | ' + ' | '.join(COLS) + ' |')
print('|---|---|---|' + '---|' * len(COLS))
for j in range(17):
    cells = ['%d / %d' % tuple(SC[(c, k)]['_lead1'].get(j, 0) for k in T) for c in COLS]
    print('| %d | %s | %s | %s |' % (j, t1['d']['ts_utc'][t1['ei'][j]], t1['ek'][j], ' | '.join(cells)))
print()
print('| id | events longer than the fence control 1m / 3m | events shorter 1m / 3m | lead17 minus the control\'s, 1m / 3m |')
print('|---|---|---|---|')
for c in COLS[1:]:
    cells = []
    for k in T:
        a, f = SC[(c, k)]['_lead1'], SC[('fence control', k)]['_lead1']
        cells.append((sum(1 for j in range(17) if a.get(j, 0) > f.get(j, 0)),
                      sum(1 for j in range(17) if a.get(j, 0) < f.get(j, 0)),
                      (sum(a.values()) - sum(f.values())) / 17.0))
    print('| %s | %d / %d | %d / %d | %.1f / %.1f |' % (c, cells[0][0], cells[1][0], cells[0][1], cells[1][1],
                                                        cells[0][2], cells[1][2]))
