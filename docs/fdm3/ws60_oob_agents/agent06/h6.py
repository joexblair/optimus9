"""agent06 helper - read the six lines (cached copy of data.py's read), find peaks / troughs, score predictions.

Scoring rule (used by every idea unless the idea says otherwise):
  - a prediction is (row T where it is KNOWN, side): side +1 = a trough -> predicts over77, side -1 = a peak -> under23.
  - only predictions at rows inside the window count.
  - the prediction lasts until the next ws60r-to-oob event: it is CORRECT when the first ws60r-to-oob strictly after
    row T is the predicted kind. A prediction with no event after it (end of the tape) is unresolved and not counted.
  - an event is PREDICTED when at least one correct prediction points to it; its lead = event ts_utc minus the
    EARLIEST correct prediction's ts_utc (minutes).
  - base rate = the same extremum kind (same line, same extremum rule) without the idea's condition.
  - a day HOLDS when the idea's precision that day > the base precision that day (both from predictions known that day).
"""
import sys
import numpy as np

AG = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
LINES = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r')
FAST = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
STEP = {'1min': 1, '3min': 3}
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
_C = {}


def load(k):
    if k in _C:
        return _C[k]
    try:
        z = np.load('%s/agent06/cache_%s.npz' % (AG, k))
        d = {n: z[n] for n in z.files}
    except Exception:
        sys.path.insert(0, AG)
        import data as D
        d = D.load(k)
    d['k'] = k
    d['step'] = STEP[k]
    d['lb'] = 120 // STEP[k]                      # the 2 hour lookback, in rows
    w = d['ws60r']
    ev_i, ev_s = [], []
    for i in np.flatnonzero(d['in_window']):
        if i == 0:
            continue
        if w[i - 1] <= 77 < w[i]:
            ev_i.append(i); ev_s.append(1)
        elif w[i - 1] >= 23 > w[i]:
            ev_i.append(i); ev_s.append(-1)
    d['ev_i'] = np.array(ev_i, int)
    d['ev_s'] = np.array(ev_s, int)
    n = len(w)
    nxt = np.full(n, -1, int)                     # index into ev_i of the first event strictly after row T
    j = 0
    for t in range(n):
        while j < len(ev_i) and ev_i[j] <= t:
            j += 1
        nxt[t] = j if j < len(ev_i) else -1
    d['nxt'] = nxt
    _C[k] = d
    return d


def cross50(x):
    """rows where the line crosses under 50 (prev >= 50 > this) and over 50 (prev <= 50 < this)."""
    dn = np.flatnonzero((x[:-1] >= 50) & (x[1:] < 50)) + 1
    up = np.flatnonzero((x[:-1] <= 50) & (x[1:] > 50)) + 1
    return dn, up


def phase(x):
    """per row: -1 while the latest 50-cross was under (trough-seeking), +1 when over (peak-seeking), 0 before any."""
    ph = np.zeros(len(x), int)
    cur = 0
    for t in range(1, len(x)):
        if x[t - 1] >= 50 > x[t]:
            cur = -1
        elif x[t - 1] <= 50 < x[t]:
            cur = 1
        ph[t] = cur
    return ph


def ext_close(d, line):
    """E1: the extremum is found when the line crosses back through 50. On a cross over 50 at row b the trough is the
    minimum of the line over the 2 hour lookback rows [b-lb, b]; on a cross under 50 the peak is the maximum over the
    same lookback. Known at row b. A new extremum only when its row differs from the previous extremum of that kind.
    returns list of dicts: known, side (+1 trough / -1 peak), at (row it sits on), val."""
    x = d[line]; lb = d['lb']
    dn, up = cross50(x)
    out, last = [], {1: -1, -1: -1}
    for b, side in sorted([(int(b), 1) for b in up] + [(int(b), -1) for b in dn]):
        lo = max(0, b - lb)
        seg = x[lo:b + 1]
        at = lo + int(np.argmin(seg) if side == 1 else np.argmax(seg))
        if at == last[side]:
            continue
        last[side] = at
        out.append({'known': b, 'side': side, 'at': at, 'val': float(x[at])})
    return out


def ext_turn(d, line, delta, rearm=False):
    """E2: in a trough-seeking phase (latest 50-cross was under), the trough is the minimum of the line over the 2 hour
    lookback; it is KNOWN at the first row t where x[t] >= that minimum + delta and the minimum sits inside the
    current phase. One trough per phase (rearm=False) or a new one each time the line makes a new lower minimum and
    rises delta again (rearm=True). Peaks mirror it (x[t] <= max - delta)."""
    x = d[line]; lb = d['lb']
    ph = phase(x)
    out = []
    pstart = 0; done = False; last_at = -1
    for t in range(1, len(x)):
        if ph[t] != ph[t - 1]:
            pstart = t; done = False; last_at = -1
        if ph[t] == 0 or (done and not rearm):
            continue
        lo = max(pstart, t - lb)
        seg = x[lo:t + 1]
        if ph[t] == -1:
            at = lo + int(np.argmin(seg)); v = x[at]
            if x[t] >= v + delta and at != last_at:
                out.append({'known': t, 'side': 1, 'at': at, 'val': float(v)}); done = True; last_at = at
        else:
            at = lo + int(np.argmax(seg)); v = x[at]
            if x[t] <= v - delta and at != last_at:
                out.append({'known': t, 'side': -1, 'at': at, 'val': float(v)}); done = True; last_at = at
    return out


def ext_pivot(d, line, k):
    """E3: a trough sits at row s when x[s] is the minimum of rows [s-lb, s+k] and the line is in a trough-seeking
    phase at s; known at row s+k. Peaks mirror it. Only the deepest such row per phase-run of candidates is not
    enforced: each qualifying row is a new extremum."""
    x = d[line]; lb = d['lb']
    ph = phase(x)
    out = []
    n = len(x)
    for s in range(lb, n - k):
        if ph[s] == -1:
            if x[s] <= x[s - lb:s + k + 1].min() and (x[s - lb:s] > x[s]).all():
                out.append({'known': s + k, 'side': 1, 'at': s, 'val': float(x[s])})
        elif ph[s] == 1:
            if x[s] >= x[s - lb:s + k + 1].max() and (x[s - lb:s] < x[s]).all():
                out.append({'known': s + k, 'side': -1, 'at': s, 'val': float(x[s])})
    return out


def score(d, preds):
    """preds: iterable of (T, side). Returns the ledger dict for one table."""
    ev_i, ev_s, nxt, st = d['ev_i'], d['ev_s'], d['nxt'], d['step']
    iw, dt = d['in_window'], d['date']
    pd = {x: [0, 0] for x in DAYS}
    earliest = {}
    n = c = unres = 0
    seen = set()
    for T, side in preds:
        T = int(T)
        if (T, side) in seen or not iw[T]:
            continue
        seen.add((T, side))
        j = nxt[T]
        if j < 0:
            unres += 1
            continue
        n += 1
        ok = ev_s[j] == side
        pd[dt[T]][1] += 1
        if ok:
            c += 1
            pd[dt[T]][0] += 1
            if j not in earliest or T < earliest[j]:
                earliest[j] = T
    leads = [(ev_i[j] - T) * st for j, T in earliest.items()]
    fr = d.get('fresh')
    if fr is None:
        w = d['ws60r']; fr = []
        for jj in range(len(ev_i)):
            p = ev_i[jj - 1] if jj else 0
            seg = w[p:ev_i[jj] + 1]
            fr.append(bool(seg.min() < 50 < seg.max()))
        fr = d['fresh'] = np.array(fr)
    fl = [(ev_i[j] - T) * st for j, T in earliest.items() if fr[j]]
    return {'events': int(len(ev_i)), 'events_predicted': len(earliest), 'predictions': n, 'correct': c,
            'precision': round(c / n, 4) if n else None,
            'median_lead_min': float(np.median(leads)) if leads else None,
            'unresolved': unres, 'per_day': pd,
            'ev_pred_over77': sum(1 for j in earliest if ev_s[j] == 1),
            'ev_pred_under23': sum(1 for j in earliest if ev_s[j] == -1),
            'fresh_events': int(fr.sum()), 'fresh_predicted': len(fl),
            'fresh_median_lead_min': float(np.median(fl)) if fl else None}


def days_held(r, b):
    h = 0
    for x in DAYS:
        c, n = r['per_day'][x]
        bc, bn = b['per_day'][x]
        if n and bn and c / n > bc / bn:
            h += 1
    return h


def line_s(name, r, b):
    """one short summary line."""
    p = '%d/%d=%.3f' % (r['correct'], r['predictions'], r['precision']) if r['predictions'] else '0/0'
    bp = '%d/%d=%.3f' % (b['correct'], b['predictions'], b['precision']) if b['predictions'] else '0/0'
    pdx = ' '.join('%d/%d' % tuple(r['per_day'][x]) for x in DAYS)
    return '%s idea %s base %s ev %d/%d lead %s fresh %d/%d lead %s held %d | %s' % (
        name, p, bp, r['events_predicted'], r['events'], r['median_lead_min'], r['fresh_predicted'],
        r['fresh_events'], r['fresh_median_lead_min'], days_held(r, b), pdx)


def entry(d1, d3, r1, b1, r3, b3):
    def pack(r, b):
        o = dict(r)
        o['days_held'] = days_held(r, b)
        o['base_precision'] = b['precision'] if b['precision'] is not None else -1
        return o
    return {'1min': pack(r1, b1), '3min': pack(r3, b3),
            'base': {'1min': {k: b1[k] for k in ('predictions', 'correct', 'precision', 'events_predicted',
                                                 'median_lead_min', 'per_day')},
                     '3min': {k: b3[k] for k in ('predictions', 'correct', 'precision', 'events_predicted',
                                                 'median_lead_min', 'per_day')}}}


def append(rec):
    import json
    with open('%s/agent06/ledger.jsonl' % AG, 'a') as f:
        f.write(json.dumps(rec) + '\n')


def ledger_n():
    try:
        return sum(1 for _ in open('%s/agent06/ledger.jsonl' % AG))
    except FileNotFoundError:
        return 0


def set_learned(n, text):
    import json
    p = '%s/agent06/ledger.jsonl' % AG
    L = [json.loads(l) for l in open(p)]
    for r in L:
        if r['n'] == n:
            r['learned'] = text
    with open(p, 'w') as f:
        for r in L:
            f.write(json.dumps(r) + '\n')


if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == 'learn':
    set_learned(int(sys.argv[2]), sys.argv[3])
