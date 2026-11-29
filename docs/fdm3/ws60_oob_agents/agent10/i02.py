"""idea 2: depth. A deep trough (<= 10) / high peak (>= 90) of any of the five lines."""
import numpy as np
import h10 as H

N = 2
IDEA = 'a deep extremum (trough value <= 10, peak value >= 90) of any of ws3r..ws30r predicts better than every extremum'
RULE = 'cross rule (as idea 1): known at the cross back over / under 50, value from the 2 h lookback'
COND = 'trough value <= 10 -> over77; peak value >= 90 -> under23 (5 lines pooled)'
YES = ('on BOTH tables: precision >= base (every extremum of the 5 lines, idea 1) + 0.10, events_predicted >= 8, '
       'held on >= 5 of 7 days')


def all_ex(d, rule='cross'):
    I, K, V, L = [], [], [], []
    for j, ln in enumerate(H.LINES5):
        e = H.extrema(d, ln, rule)
        I.append(e['known']); K.append(e['kind']); V.append(e['val']); L.append(np.full(len(e['kind']), j))
    return np.concatenate(I), np.concatenate(K), np.concatenate(V), np.concatenate(L)


def gen(d):
    i, k, v, _ = all_ex(d)
    m = ((k == H.OVER) & (v <= 10)) | ((k == H.UNDER) & (v >= 90))
    return i[m], k[m]


def base(d):
    i, k, v, _ = all_ex(d)
    return i, k


if __name__ == '__main__':
    H.run(N, IDEA, list(H.LINES5), RULE, COND, YES, gen, base, 'agent10/i02.py')
    # steering print: precision by line x depth bin (depth = distance from 50: trough 50-v, peak v-50)
    for kk in ('1min', '3min'):
        d = H.load(kk)
        i, k, v, l = all_ex(d)
        dep = np.where(k == H.OVER, 50 - v, v - 50)
        out = []
        for j, ln in enumerate(H.LINES5):
            cells = []
            for lo, hi in ((0, 20), (20, 35), (35, 45), (45, 51)):
                m = (l == j) & (dep >= lo) & (dep < hi)
                r = H.score(d, i[m], k[m])
                cells.append('%d-%d:%d/%d' % (lo, hi, r['correct'], r['predictions']))
            out.append(ln + ' ' + ' '.join(cells))
        print(kk, ' || '.join(out))
