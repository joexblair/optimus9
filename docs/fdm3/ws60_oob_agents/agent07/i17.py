"""idea 17: depth of ws30r's last SAME-side extremum: ws10r trough, ws30r>50 and ws30r's last known PEAK < 77 -> over77; ws10r peak, ws30r<50 and ws30r's last known TROUGH > 23 -> under23. Base = ideas 5+6."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H
import numpy as np
S = {}
def last_of(w, kind):
    if (w, kind) not in S:
        d, _ = H.get(w); n = len(d['ws30r']); v = np.full(n, np.nan)
        for e in H.ex_of(w, 'ws30r', 'rise', 10):
            if e['kind'] == kind:
                v[e['known']:] = e['val']
        S[(w, kind)] = v
    return S[(w, kind)]
H.both(17, 'ws10r extremums on the ws30r side predict better when ws30r\'s last extremum on the far side was shallow (last ws30r peak < 77 for an over77, last ws30r trough > 23 for an under23).', 'ws10r',
       lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50 and last_of(w, 'peak')[e['known']] < 77,
       lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50 and last_of(w, 'trough')[e['known']] > 23,
       'ws10r trough known at T, ws30r[T] > 50 and the last ws30r peak known by T has val < 77 -> over77; ws10r peak known at T, ws30r[T] < 50 and the last ws30r trough known by T has val > 23 -> under23 (ws30r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next ws60r-to-oob',
       H.STD_YES2.format(b='ws10r troughs with ws30r>50 and peaks with ws30r<50').replace('+ 10 points', '+ 5 points').replace('25%', '20%'),
       __file__, lines=['ws10r', 'ws30r'], base_tr=lambda w, d, j, e, ex: d['ws30r'][e['known']] > 50,
       base_pk=lambda w, d, j, e, ex: d['ws30r'][e['known']] < 50, yes=lambda R: H.std_yes(R, 5, 5, 0.20))
