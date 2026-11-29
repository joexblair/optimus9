"""Sitting-2 conditions (all causal: read rows at or before the known row T).
run_ext(w, L): per row t, L's running max since its last cross over 50 when L[t] > 50, running min since its last
cross under 50 when L[t] < 50 (nan before the first cross)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import numpy as np
import helper as H
_R = {}


def run_ext(w, L='ws30r'):
    if (w, L) not in _R:
        d, _ = H.get(w); x = d[L]; n = len(x)
        out = np.full(n, np.nan); cur = np.nan; side = 0
        for t in range(1, n):
            if x[t - 1] <= 50 < x[t]:
                side, cur = 1, x[t]
            elif x[t - 1] >= 50 > x[t]:
                side, cur = -1, x[t]
            elif side == 1:
                cur = max(cur, x[t])
            elif side == -1:
                cur = min(cur, x[t])
            out[t] = cur
        _R[(w, L)] = out
    return _R[(w, L)]


def near_tr(w, t, X=10, L='ws30r'):
    d, _ = H.get(w); return d[L][t] > 50 and run_ext(w, L)[t] - d[L][t] < X


def near_pk(w, t, X=10, L='ws30r'):
    d, _ = H.get(w); return d[L][t] < 50 and d[L][t] - run_ext(w, L)[t] < X


def side_tr(w, t, L='ws30r'):
    d, _ = H.get(w); return d[L][t] > 50


def side_pk(w, t, L='ws30r'):
    d, _ = H.get(w); return d[L][t] < 50


import cond21 as C  # noqa: E402
SIDE_TR = lambda w, d, j, e, ex: side_tr(w, e['known'])
SIDE_PK = lambda w, d, j, e, ex: side_pk(w, e['known'])
LS4 = ['ws3r', 'ws5r', 'ws10r', 'ws15r']
TXT4 = 'any of ws3r / ws5r / ws10r / ws15r'


def lead_yes(R, lift, held_min, ev_min, lead_min):
    """std_yes + median lead_first >= lead_min[w] on each table."""
    if not H.std_yes(R, lift, held_min, ev_min / 17 - 1e-9):
        return False
    return all(R[w]['median_lead_min'] is not None and R[w]['median_lead_min'] >= lead_min[w] for w in H.TABLES)


LS5 = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
_ST = {}


def st(w, L, X=10):
    """state_arrays of L's rise-rule extremums: per row, the last extremum KNOWN at or before the row."""
    if (w, L, X) not in _ST:
        d, _ = H.get(w); _ST[(w, L, X)] = H.state_arrays(len(d[L]), H.ex_of(w, L, 'rise', X))
    return _ST[(w, L, X)]


def deep_count(w, t, kind, others, lo=23, hi=77):
    """how many lines in `others` have their last known extremum = kind and deep (trough <= lo / peak >= hi) at row t."""
    n = 0
    for L in others:
        s = st(w, L)
        if kind == 'trough' and s['kind'][t] == -1 and s['val'][t] <= lo:
            n += 1
        elif kind == 'peak' and s['kind'][t] == 1 and s['val'][t] >= hi:
            n += 1
    return n


def oob_tr(w, t, L='ws30r'):
    """L > 50 and its running max since its last cross over 50 is > 77."""
    d, _ = H.get(w); return d[L][t] > 50 and run_ext(w, L)[t] > 77


def oob_pk(w, t, L='ws30r'):
    d, _ = H.get(w); return d[L][t] < 50 and run_ext(w, L)[t] < 23


def ctx35_tr(w, t):
    return (C.est_tr_t(w, t) or oob_tr(w, t)) and C.shal_tr_t(w, t) and near_tr(w, t)


def ctx35_pk(w, t):
    return (C.est_pk_t(w, t) or oob_pk(w, t)) and C.shal_pk_t(w, t) and near_pk(w, t)


TR35 = lambda w, d, j, e, ex: ctx35_tr(w, e['known'])
PK35 = lambda w, d, j, e, ex: ctx35_pk(w, e['known'])
TXT35 = (' trough known at T, ws30r[T] > 50, (ws30r last crossed over 50 before T - 2 h OR ws30r running max since that '
         'cross > 77), last ws30r peak known by T < 77, ws30r[T] within 10 points of its running max since that cross -> '
         'over77; mirror for a peak (ws30r[T] < 50, est. 2 h OR running min < 23, last ws30r trough > 23, within 10 points '
         'of the running min) -> under23 (ws30r extremums: rise rule, 10 points, 2 h lookback); each lasts until the next '
         'ws60r-to-oob')


_RA = {}


def run_ext_at(w, L='ws30r'):
    """per row t: the row where L's running extreme since its last cross of 50 was set (the latest row it was reached)."""
    if (w, L) not in _RA:
        d, _ = H.get(w); x = d[L]; n = len(x)
        out = np.full(n, -1); cur = np.nan; side = 0; a = -1
        for t in range(1, n):
            if x[t - 1] <= 50 < x[t]:
                side, cur, a = 1, x[t], t
            elif x[t - 1] >= 50 > x[t]:
                side, cur, a = -1, x[t], t
            elif side == 1 and x[t] >= cur:
                cur, a = x[t], t
            elif side == -1 and x[t] <= cur:
                cur, a = x[t], t
            out[t] = a
        _RA[(w, L)] = out
    return _RA[(w, L)]


_LO = {}


def last_oob_before_cross(w, L='ws30r'):
    """per row t: the value class of L's most recent oob row (-1 if < 23, +1 if > 77, 0 none) strictly before L's
    last cross of 50 at or before t."""
    if (w, L) not in _LO:
        d, _ = H.get(w); x = d[L]; n = len(x)
        lastoob = np.zeros(n, int); cur = 0
        for t in range(n):
            if x[t] < 23:
                cur = -1
            elif x[t] > 77:
                cur = 1
            lastoob[t] = cur
        up, dn = H.last_cross(x)
        out = np.zeros(n, int)
        for t in range(n):
            c = max(up[t], dn[t])
            out[t] = lastoob[c - 1] if c > 0 else 0
        _LO[(w, L)] = out
    return _LO[(w, L)]


def alt_tr(w, t, L='ws30r'):
    d, _ = H.get(w); return d[L][t] > 50 and last_oob_before_cross(w, L)[t] == -1


def alt_pk(w, t, L='ws30r'):
    d, _ = H.get(w); return d[L][t] < 50 and last_oob_before_cross(w, L)[t] == 1


def ctx41_tr(w, t):
    return (C.est_tr_t(w, t) or oob_tr(w, t)) and alt_tr(w, t) and near_tr(w, t)


def ctx41_pk(w, t):
    return (C.est_pk_t(w, t) or oob_pk(w, t)) and alt_pk(w, t) and near_pk(w, t)


TR41 = lambda w, d, j, e, ex: ctx41_tr(w, e['known'])
PK41 = lambda w, d, j, e, ex: ctx41_pk(w, e['known'])
TXT41 = (' trough known at T, ws30r[T] > 50, (ws30r last crossed over 50 before T - 2 h OR ws30r running max since that '
         'cross > 77), ws30r most recent row < 23 or > 77 before that cross was < 23, ws30r[T] within 10 points of its '
         'running max since that cross -> over77; mirror for a peak (ws30r[T] < 50, est. 2 h OR running min < 23, most '
         'recent oob row before the cross under 50 was > 77, within 10 points of the running min) -> under23; each lasts '
         'until the next ws60r-to-oob')


def far_tr(w, t, L='ws30r', h=2):
    """L[t] < 50, L's last known extremum is a trough < 23 known more than h hours before t, and L has made no new low
    below it since (L's running min since its last cross under 50 equals that trough)."""
    d, _ = H.get(w); s = st(w, L)
    return (d[L][t] < 50 and s['kind'][t] == -1 and s['val'][t] < 23 and t - s['known'][t] > H.nrows(w, h)
            and run_ext(w, L)[t] >= s['val'][t])


def far_pk(w, t, L='ws30r', h=2):
    d, _ = H.get(w); s = st(w, L)
    return (d[L][t] > 50 and s['kind'][t] == 1 and s['val'][t] > 77 and t - s['known'][t] > H.nrows(w, h)
            and run_ext(w, L)[t] <= s['val'][t])


TR47 = lambda w, d, j, e, ex: ctx41_tr(w, e['known']) or far_tr(w, e['known'])
PK47 = lambda w, d, j, e, ex: ctx41_pk(w, e['known']) or far_pk(w, e['known'])
TXT47 = (' extremum known at T predicts when EITHER the idea 41 rule holds [' + TXT41 + '] OR the idea 46 rule holds '
         '[trough with ws30r[T] < 50, the last ws30r extremum known by T a trough < 23 known more than 2 h before T, not '
         'undercut since -> over77; mirror for a peak -> under23]')
