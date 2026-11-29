"""round 5: row-for-row check of my fresh builds against the files the other agents stored (read only).
Compares in-window (ts_utc, kind) sets. python3 -B cross5.py"""
import json, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r5')
import score5 as S5
R = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'


def mine(cid_or_part, k):
    d, ev, idx, evi, evk = S5.S.get(k)
    ts = d['ts_utc']
    if cid_or_part in S5.SETS:
        P = S5.preds(cid_or_part, k)
    else:
        P = S5.part(cid_or_part, k)
    return set((ts[i], kd) for i, kd in P if d['in_window'][i])


def theirs(f, k):
    d, ev, idx, evi, evk = S5.S.get(k)
    ts = d['ts_utc']
    x = json.load(open(R + f))[k]
    if isinstance(x, dict) and 'rows' in x:
        rows = list(zip(x['rows'], x['kinds']))
        return set((ts[int(i)], kd if isinstance(kd, str) else {1: 'over77', -1: 'under23'}[int(kd)]) for i, kd in rows
                   if d['in_window'][int(i)])
    return set((r[0], r[1]) for r in x if d['in_window'][idx[r[0]]])


CHECKS = [('T1', 'agent01/r4/preds/MYTL:ws3r.json'), ('T1', 'agent02/chat4/preds/T3.json'), ('T1', 'agent10/xc/T3.json'),
          ('T3a', 'agent01/r4/preds/MYTL:ws3r,ws15r,ws30r.json'), ('T3a', 'agent02/chat4/preds/T3_15_30.json'),
          ('T3a', 'agent10/xc/T3_15_30.json'),
          ('T5', 'agent01/r4/preds/MYTL:ws3r,ws5r,ws10r,ws15r,ws30r.json'), ('T5', 'agent02/chat4/preds/T5.json'),
          ('T5', 'agent10/xc/T5.json'), ('T4', 'agent10/xc/T4.json'), ('T52', 'agent10/xc/T52.json'),
          ('C80', 'agent10/xc/U2.json'), ('C81', 'agent10/xc/C56T.json'), ('C89', 'agent10/xc/C12T3.json'),
          ('C82', 'agent10/xc/C12T.json')]
if __name__ == '__main__':
    print('| my build | their file | rows mine 1m / 3m | rows theirs 1m / 3m | rows different 1m / 3m |')
    print('|---|---|---|---|---|')
    for a, f in CHECKS:
        try:
            m = [mine(a, k) for k in ('1min', '3min')]; t = [theirs(f, k) for k in ('1min', '3min')]
        except Exception as e:
            print('|', a, '|', f, '| error', e, '| | |'); continue
        print('| %s | %s | %d / %d | %d / %d | %d / %d |' % (a, f, len(m[0]), len(m[1]), len(t[0]), len(t[1]),
                                                           len(m[0] ^ t[0]), len(m[1] ^ t[1])))
