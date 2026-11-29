"""agent02 helper, sitting 4 (ledger 76-100). Reuses h2 (scoring, base at level, ledger) and h3 (states, combo, seam,
armed, runner). Adds x-axis order reads (his note on positioning), the ws60r follow read at a line's extremum row
(entry 32), margin / cascade order reads, and a union / per-kind router. READ ONLY on the data (npz cache of data.py).
Scoring is h2.score (see the h2 docstring)."""
import numpy as np

import h2
import h3
from h3 import combo, side_t, side_p, h2read_p

L3 = ['ws3r', 'ws15r', 'ws30r']
L5 = h3.L5
STD2 = h3.STD2


def ok_xi(S, *lines):
    m = None
    for L in lines:
        v = S[L]['xi'] >= 0
        m = v if m is None else (m & v)
    return m


def xb(a, b, margin_min=0):
    """a's last extremum row earlier than b's last extremum row by MORE than margin_min minutes (0: strictly earlier)."""
    def f(d, S):
        step = h2.STEP_MIN[d['k']]
        return ok_xi(S, a, b) & ((S[b]['xi'] - S[a]['xi']) * step > margin_min)
    return f


def cascade(*lines):
    """the last extremum rows ordered as listed: lines[0] earliest, each next one strictly later."""
    def f(d, S):
        m = ok_xi(S, *lines)
        for a, b in zip(lines[:-1], lines[1:]):
            m = m & (S[a]['xi'] < S[b]['xi'])
        return m
    return f


def w60_follow_t(line):
    """ws60r at the row higher than ws60r at `line`'s last extremum row (entry 32 read, over77 side)."""
    def f(d, S):
        xi = S[line]['xi']; w = d['ws60r']; ok = xi >= 0
        return ok & (w > w[np.where(ok, xi, 0)])
    return f


def w60_follow_p(line):
    def f(d, S):
        xi = S[line]['xi']; w = d['ws60r']; ok = xi >= 0
        return ok & (w < w[np.where(ok, xi, 0)])
    return f


def AND(*fs):
    def f(d, S):
        m = None
        for g in fs:
            v = g(d, S)
            m = v if m is None else (m & v)
        return m
    return f


def armed_t(d, S):
    return h3.armed(d)[0]


def armed_p(d, S):
    return h3.armed(d)[1]


def both_ge(r, key, v1, v3):
    return r['1min'][key] is not None and r['3min'][key] is not None and r['1min'][key] >= v1 and r['3min'][key] >= v3


def yes(extra):
    return h3.yes_and(extra)


def miss_report(d, preds):
    """events with no correct prediction: their ts_utc and kind (short)."""
    ev = d['ev']
    evi = np.array([e['i'] for e in ev])
    hit = set()
    for T, kind in preds:
        if not d['in_window'][T]:
            continue
        j = int(np.searchsorted(evi, T, side='right'))
        if j < len(ev) and ev[j]['kind'] == kind:
            hit.add(j)
    return [(str(ev[j]['ts_utc'])[5:16], ev[j]['kind'][:3]) for j in range(len(ev)) if j not in hit]
