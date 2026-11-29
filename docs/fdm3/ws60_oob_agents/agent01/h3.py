"""agent01 helper, sitting 3 - extra readers on top of h.py / h2.py (scoring, base and ledger stay in h2.py).

  opp_last(d, P)       keep a prediction whose kind is the opposite of the last 50-crossed ws60r-to-oob at or before
                       row T (a trough after an under23, a peak after an over77); no last event -> dropped
  same_last(d, P)      the other half: kind equal to the last event's kind
  seam_intent(d, L, tf) HIS 1129 seam jump: for each seam of line L's own TF (tf minutes, midnight grid), the post-jump
                       direction = L at the row 9 minutes after the seam's first row minus L at that first row
                       (1-minute table rows hh:00 -> hh:09, 3-minute rows hh:00 -> hh:09). KNOWN at the hh:09 row.
                       Returns (known rows, direction values). Only tf 15, 30, 60 (the 9 minutes stay inside the bar).
  last_intent(d, L, tf) per row T: the last KNOWN post-jump direction (nan before the first)
  seamturn(d, L, tf)   an extremum rule: after L crosses under 50 the trough is KNOWN at the first post-jump read (hh:09
                       row) whose direction is up (> 0) while L is still under 50; the trough = min of the 2 h lookback
                       after the last peak, up to that row; if no up read comes before the cross back over 50, known at
                       the cross back over 50 (xback). One trough per under-50 stretch. Peak mirrored.
  by_kind(res)         print correct / predictions per predicted kind on both tables
"""
import numpy as np

import h
import h2

D = h2.D


def opp_last(d, P):
    ev = d['ev_all']
    out = []
    for t, k in P:
        q = d['lst'][t]
        if q >= 0 and ev[q][1] != k:
            out.append((t, k))
    return out


def same_last(d, P):
    ev = d['ev_all']
    return [(t, k) for t, k in P if d['lst'][t] >= 0 and ev[d['lst'][t]][1] == k]


def seam_intent(d, L, tf):
    assert tf in (15, 30, 60)
    key = ('_si', L, tf)
    if key in d:
        return d[key]
    mss = D.minutes_since_seam(d, tf)
    first = np.flatnonzero(mss < d['step'])          # the first row whose read is after the seam
    off = 9 // d['step']
    first = first[first + off < len(mss)]
    kn = first + off
    assert (mss[kn] < 10).all()
    v = d[L][kn] - d[L][first]
    d[key] = (kn, v)
    return d[key]


def last_intent(d, L, tf):
    key = ('_li', L, tf)
    if key in d:
        return d[key]
    kn, v = seam_intent(d, L, tf)
    out = np.full(len(d[L]), np.nan)
    j = -1
    for t in range(len(out)):
        while j + 1 < len(kn) and kn[j + 1] <= t:
            j += 1
        if j >= 0:
            out[t] = v[j]
    d[key] = out
    return out


def seamturn(d, L, tf):
    key = ('_st', L, tf)
    if key in d:
        return d[key]
    x = d[L]
    kn, v = seam_intent(d, L, tf)
    up = np.zeros(len(x), int)
    up[kn] = np.sign(v).astype(int)
    lb = d['LB']
    out = []
    state, done = 0, False
    last_row = {'trough': -10 ** 9, 'peak': -10 ** 9}
    for t in range(1, len(x)):
        new = 0
        if x[t - 1] <= 50 < x[t] and state != 1:
            new = 1
        elif x[t - 1] >= 50 > x[t] and state != -1:
            new = -1
        if new:
            if state != 0 and not done:
                h._emit(out, x, t, lb, state, last_row)
            state, done = new, False
            continue
        if state != 0 and not done and ((state == -1 and up[t] > 0) or (state == 1 and up[t] < 0)):
            done = h._emit(out, x, t, lb, state, last_row)
    d[key] = out
    return out


def by_kind(res):
    for k in res:
        S = res[k][0]['_S']
        txt = []
        for kind in h2.KINDS:
            z = [o for t, kk, o, q in S if kk == kind]
            txt.append('%s %d/%d' % (kind, sum(z), len(z)))
        print('     %s by kind: %s' % (k, ' | '.join(txt)))


def gap_table(k, P):
    """per event: last event, earliest correct lead, n predictions in the gap, n wrong."""
    d = h2.load(k)
    s = h2.evaluate(d, P(d))
    ev, ts = d['ev_all'], d['ts_ms']
    byq = {}
    for t, kind, ok, q in s['_S']:
        byq.setdefault(q, []).append((t, ok))
    rows = []
    for q, (i, kd) in enumerate(ev):
        L = byq.get(q, [])
        oks = [t for t, o in L if o]
        lead = (ts[i] - ts[oks[0]]) / 60000 if oks else None
        rows.append((d['ts_utc'][i], kd, len(L), sum(1 for t, o in L if not o), lead))
    return rows
