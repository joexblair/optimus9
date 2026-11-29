"""The idea 21 conditions as reusable functions (ws30r context), all causal (read rows at or before the known row T):
  est_tr : ws30r[T] > 50 and ws30r's last cross over 50 is more than 2 h before T
  est_pk : ws30r[T] < 50 and ws30r's last cross under 50 is more than 2 h before T
  shal_tr: the last ws30r peak known by T has val < 77      (ws30r extremums: rise rule, 10 points, 2 h lookback)
  shal_pk: the last ws30r trough known by T has val > 23
Each takes (w, d, j, e, ex) like helper.both's conditions; e['known'] is T."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np
import helper as H
_C, _S = {}, {}
CTX = 'ws30r'


def lc(w, L=CTX):
    if (w, L) not in _C:
        d, _ = H.get(w); _C[(w, L)] = H.last_cross(d[L])
    return _C[(w, L)]


def last_of(w, kind, L=CTX):
    if (w, kind, L) not in _S:
        d, _ = H.get(w); v = np.full(len(d[L]), np.nan)
        for e in H.ex_of(w, L, 'rise', 10):
            if e['kind'] == kind:
                v[e['known']:] = e['val']
        _S[(w, kind, L)] = v
    return _S[(w, kind, L)]


def est_tr_t(w, t, L=CTX, h=2):
    d, _ = H.get(w); return d[L][t] > 50 and t - lc(w, L)[0][t] > H.nrows(w, h)


def est_pk_t(w, t, L=CTX, h=2):
    d, _ = H.get(w); return d[L][t] < 50 and t - lc(w, L)[1][t] > H.nrows(w, h)


def shal_tr_t(w, t, L=CTX):
    return last_of(w, 'peak', L)[t] < 77


def shal_pk_t(w, t, L=CTX):
    return last_of(w, 'trough', L)[t] > 23


est_tr = lambda w, d, j, e, ex: est_tr_t(w, e['known'])
est_pk = lambda w, d, j, e, ex: est_pk_t(w, e['known'])
full_tr = lambda w, d, j, e, ex: est_tr_t(w, e['known']) and shal_tr_t(w, e['known'])
full_pk = lambda w, d, j, e, ex: est_pk_t(w, e['known']) and shal_pk_t(w, e['known'])
TXT = ('{L} trough known at T, ws30r[T] > 50, ws30r last crossed over 50 before T - 2 h, and the last ws30r peak known by T < 77 '
       '-> over77; {L} peak known at T, ws30r[T] < 50, ws30r last crossed under 50 before T - 2 h, and the last ws30r trough '
       'known by T > 23 -> under23 (ws30r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next ws60r-to-oob')
