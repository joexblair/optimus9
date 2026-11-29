"""idea 21: idea 20 + idea 17: ws10r extremum, ws30r side established > 2 h, and ws30r's last far-side extremum shallow (last ws30r peak < 77 for over77 / last ws30r trough > 23 for under23). Base = idea 20's set."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
import numpy as np
C, S = {}, {}
def lc(w):
    if w not in C:
        d, _ = H.get(w); C[w] = H.last_cross(d['ws30r'])
    return C[w]
def last_of(w, kind):
    if (w, kind) not in S:
        d, _ = H.get(w); n = len(d['ws30r']); v = np.full(n, np.nan)
        for e in H.ex_of(w, 'ws30r', 'rise', 10):
            if e['kind'] == kind:
                v[e['known']:] = e['val']
        S[(w, kind)] = v
    return S[(w, kind)]
est_tr = lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and e['known'] - lc(w)[0][e['known']] > H.nrows(w, 2)
est_pk = lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and e['known'] - lc(w)[1][e['known']] > H.nrows(w, 2)
H.both(21, 'ws10r extremums on an established ws30r side predict better when ws30r\'s last far-side extremum was shallow (last ws30r peak < 77 for an over77, last ws30r trough > 23 for an under23).', 'ws10r',
       lambda w, d, j, e, ex: est_tr(w, d, j, e, ex) and last_of(w, 'peak')[e['known']] < 77,
       lambda w, d, j, e, ex: est_pk(w, d, j, e, ex) and last_of(w, 'trough')[e['known']] > 23,
       'ws10r trough known at T, ws30r[T] > 50, ws30r last crossed over 50 before T - 2 h, and the last ws30r peak known by T < 77 -> over77; ws10r peak known at T, ws30r[T] < 50, ws30r last crossed under 50 before T - 2 h, and the last ws30r trough known by T > 23 -> under23 (ws30r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next ws60r-to-oob',
       'yes if precision >= base (idea 20 set: ws10r extremum on an established ws30r side) + 5 points on both tables, days_held >= 5 on both, events_predicted >= 15% of events on both',
       __file__, lines=['ws10r', 'ws30r'], base_tr=est_tr, base_pk=est_pk, yes=lambda R: H.std_yes(R, 5, 5, 0.15))
