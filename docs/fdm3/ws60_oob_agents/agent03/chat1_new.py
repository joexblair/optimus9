"""agent03 chat round 1: the new candidates.
NEW1 = C11 (my idea 48) with test S1's I filter: a C11 prediction made while 23 <= ws60r[T] <= 77 is kept only when
       ws60r's latest known 5-10 min post-seam direction (ws60r at the last row read <= 10 min after the hh:00 seam minus
       ws60r at the last row read <= 5 min after it, known at the first of those rows) is > 0 for a trough (over77) and
       < 0 for a peak (under23). Predictions made while ws60r < 23 (trough) or > 77 (peak) are kept.
NEW2 = NEW1 OR C1 (every prediction of either; a (row, kind) pair counts once).
Writes chat1/mine_NEW1.json, mine_NEW2.json. python3 chat1_new.py"""
import json, sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat1_score as S
import chat1_seam as Q

if __name__ == '__main__':
    A11, _ = S.load_preds('C11'); A1, _ = S.load_preds('C1')
    P1, P2 = {}, {}
    for k in ('1min', '3min'):
        d = H.get(k)
        n1 = Q.filt(d, S.preds_rows(d, A11[k]), Q.intent(d))
        n2 = sorted(set(n1) | set(S.preds_rows(d, A1[k])))
        P1[k] = [(int(d['ts_ms'][t]), kk) for t, kk in n1]
        P2[k] = [(int(d['ts_ms'][t]), kk) for t, kk in n2]
    P1['_trig'] = S.L5; P2['_trig'] = S.L5
    json.dump(P1, open(S.DIR + '/mine_NEW1.json', 'w')); json.dump(P2, open(S.DIR + '/mine_NEW2.json', 'w'))
    S.TRIG['NEW1'] = S.L5; S.TRIG['NEW2'] = S.L5
    for c in ('C11', 'NEW1', 'C1', 'NEW2'):
        o = S.run(c); print(S.fmt(c, o))
        for k in ('1min', '3min'):
            print('   ', k, 'per day', o[k]['per_day'], 'lead/event', [None if j not in o[k]['first'] else round(o[k]['first'][j]) for j in range(17)])
