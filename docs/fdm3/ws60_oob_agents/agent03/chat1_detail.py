"""agent03 chat round 1: per-event detail of candidates (earliest correct lead per event, the wrong rows), and the
armed filter (agent01's h5.armed rule, re-implemented here from its text): over77 is armed at T when ws60r has been
under 50 at some row since its last cross over 77 (or no cross over 77 yet); under23 is armed when ws60r has been over
50 since its last cross under 23 (every cross, rows at or before T). python3 chat1_detail.py CID ..."""
import json, sys
import numpy as np
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat1_score as S


def armed(d):
    w = d['ws60r']; n = len(w)
    ao, au = np.zeros(n, bool), np.zeros(n, bool); o, u = True, True
    for t in range(n):
        if t and w[t - 1] <= 77 < w[t]:
            o = False
        if t and w[t - 1] >= 23 > w[t]:
            u = False
        if w[t] < 50:
            o = True
        if w[t] > 50:
            u = True
        ao[t], au[t] = o, u
    return {'over77': ao, 'under23': au}


def wrong_rows(d, preds):
    r = H.score_x(d, preds)
    return [(d['ts_utc'][p], k, round(float(d['ws60r'][p]), 2)) for p, k, ok in r['_rows'] if not ok]


if __name__ == '__main__':
    for cid in sys.argv[1:]:
        P, _ = S.load_preds(cid)
        for k in ('1min', '3min'):
            d = H.get(k)
            pr = S.preds_rows(d, P[k])
            a = armed(d)
            pa = [(p, kk) for p, kk in pr if a[kk][p]]
            o, oa = S.score(d, pr, S.trig_of(cid)), S.score(d, pa, S.trig_of(cid))
            print(cid, k, 'wrong rows:', wrong_rows(d, pr))
            print('   first-correct lead per event:', [None if j not in o['first'] else round(o['first'][j]) for j in range(17)])
            print('   + armed: %d/%d ev%d clean%d lead%s cov %.2f | removed %d rows, wrong left %s' % (
                oa['C'], oa['P'], oa['ev'], oa['clean'], oa['lead'], oa['cover'], len(pr) - len(pa), wrong_rows(d, pa)))
