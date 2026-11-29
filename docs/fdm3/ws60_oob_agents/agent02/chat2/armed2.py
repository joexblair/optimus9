"""chat round 2 (agent02): which calls are made while the called kind is NOT armed, and what the leads are without them.
armed (agent01's h5 arming, as C1 / C51 / C52 state it): over77 is armed at T when ws60r has been under 50 at some row
since its last cross over 77 (every cross, rows at or before T), or has never crossed over 77 on the loaded rows;
under23 is the mirror (over 50 since its last cross under 23). With the 50-crossed event rule, a ws60r-to-oob of a kind
can only happen while that kind is armed, so an unarmed call names an event that needs a ws60r 50 cross first.
run: python3 armed2.py"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, HERE)
import score_all as S  # noqa: E402
import detail2  # noqa: E402,F401  (registers NEW1 / U53c in the union table)
import score2 as S2  # noqa: E402


def armed(k):
    d = S.load(k)
    w = d['ws60r']; n = len(w)
    a_o, a_u = np.ones(n, bool), np.ones(n, bool)
    lo_since_o, hi_since_u = True, True
    for t in range(1, n):
        if w[t - 1] <= 77 < w[t]:
            lo_since_o = False
        if w[t - 1] >= 23 > w[t]:
            hi_since_u = False
        if w[t] < 50:
            lo_since_o = True
        if w[t] > 50:
            hi_since_u = True
        a_o[t], a_u[t] = lo_since_o, hi_since_u
    return a_o, a_u


if __name__ == '__main__':
    SET = ['U53c', 'C54', 'C53', 'C51', 'NEW1', 'C55', 'C52', 'C47', 'C56', 'C12', 'C41c']
    A = {k: armed(k) for k in ('1min', '3min')}
    print('| id | unarmed calls right/all 1min ; 3min | the unarmed calls that set an event lead (event: lead) | lead17 as is 1min / 3min | lead17 armed calls only | C/P armed only 1min ; 3min | events armed only |')
    print('|---|---|---|---|---|---|---|')
    for c in SET:
        p = S2.preds(c)
        row = [c]
        cells, l_as, l_ar, cp, ev = [], [], [], [], []
        sets = []
        for k in ('1min', '3min'):
            d = S.load(k); ao, au = A[k]
            P = [(t, kd) for t, kd in p[k]]
            un = [(t, kd) for t, kd in P if not (ao if kd == 'over77' else au)[d['row'][t]]]
            ar = [(t, kd) for t, kd in P if (ao if kd == 'over77' else au)[d['row'][t]]]
            s_un, s_all, s_ar = S.score(k, un), S.score(k, P), S.score(k, ar)
            cells.append('%d/%d' % (s_un['C'], s_un['P']))
            l_as.append(s_all['lead17']); l_ar.append(s_ar['lead17'])
            cp.append('%d/%d' % (s_ar['C'], s_ar['P'])); ev.append(s_ar['ev'])
            st = []
            for j in range(17):
                a, b = s_all['lead_by_event'][j], s_ar['lead_by_event'][j]
                if a is not None and (b is None or b < a):
                    st.append('#%d %s->%s' % (j, a, b if b is not None else '-'))
            sets.append(', '.join(st) or 'none')
        print('| %s | %s | 1min: %s; 3min: %s | %s / %s | %s / %s | %s | %d / %d |' % (
            c, ' ; '.join(cells), sets[0], sets[1], l_as[0], l_as[1], l_ar[0], l_ar[1], ' ; '.join(cp), ev[0], ev[1]))
