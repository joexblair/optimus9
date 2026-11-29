"""agent05 helper: the six lines (from the local cache of data.py's read), the ws60r-to-oob events, the extremum
finders, the scoring, and the ledger writer.

Scoring (the same for every idea unless the idea says otherwise):
  - a prediction is (k, kind): made at row k (it may use rows <= k only), kind 'over77' (from a trough) or
    'under23' (from a peak). Only predictions with k inside the window count.
  - it lasts until the next ws60r-to-oob event after row k (rows > k). It is correct when that next event is the kind
    it names. A prediction with no event after it on the tape is unscored (counted in 'open').
  - an event is predicted when at least one correct prediction has it as its next event. Its lead = the event's
    ts_utc minus the EARLIEST such prediction's ts_utc, in minutes. median_lead_min = median over predicted events.
"""
import json
import os
import sys

import numpy as np

HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
STEP = {'1min': 1, '3min': 3}
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
_C = {}


def load(which):
    if which in _C:
        return _C[which]
    p = os.path.join(HERE, 'cache_%s.npz' % which)
    if not os.path.exists(p):
        sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
        import data as D
        np.savez(p, **D.load(which))
    z = np.load(p)
    d = {k: z[k] for k in z.files}
    d['which'] = which
    d['step'] = STEP[which]
    d['L'] = 120 // STEP[which]          # the 2 hour lookback, in rows
    d['w0'] = int(np.flatnonzero(d['in_window'])[0])
    ev = events(d)
    d['ev'] = ev
    n = len(d['ws60r'])
    nxt = np.full(n, -1, int)
    j = len(ev) - 1
    nxt_i = -1
    for t in range(n - 1, -1, -1):          # next event strictly after row t
        nxt[t] = nxt_i
        while j >= 0 and ev[j][0] == t:
            nxt_i = j
            j -= 1
    d['nxt'] = nxt                           # index into ev, -1 = none
    _C[which] = d
    return d


def events(d):
    w, out = d['ws60r'], []
    for i in np.flatnonzero(d['in_window']):
        if i == 0:
            continue
        if w[i - 1] <= 77 < w[i]:
            out.append((int(i), 'over77'))
        elif w[i - 1] >= 23 > w[i]:
            out.append((int(i), 'under23'))
    return out


def stretches(x, side):
    """side 'lo': below-50 stretches [s, e): s = row of the cross under 50 (x[s-1] >= 50 > x[s]), e = row of the next
    cross over 50 (x[e-1] <= 50 < x[e]) or len(x). side 'hi' mirrors it (cross over 50 ... cross under 50)."""
    n = len(x)
    out = []
    s = None
    for i in range(1, n):
        if side == 'lo':
            if s is None and x[i - 1] >= 50 > x[i]:
                s = i
            elif s is not None and x[i - 1] <= 50 < x[i]:
                out.append((s, i)); s = None
        else:
            if s is None and x[i - 1] <= 50 < x[i]:
                s = i
            elif s is not None and x[i - 1] >= 50 > x[i]:
                out.append((s, i)); s = None
    if s is not None:
        out.append((s, n))
    return out


def extrema(d, line, rule='close50', D=None, m=None, dedup=True):
    """Every trough and peak of `line`. A trough belongs to a below-50 stretch (started by the cross under 50); a peak
    to an above-50 stretch (started by the cross over 50). The extremum is the min (trough) / max (peak) of the line over
    the 2 hour lookback [k-L, k] ending at its known row k. The known row k:
      close50: k = the row where the line crosses back over 50 (trough) / under 50 (peak), the stretch's end
      rise:    k = the first row in the stretch where the line is D points off the 2 h min (trough: x - min >= D;
               peak: max - x >= D); if none, the stretch's end
      hold:    k = the first row in the stretch where the 2 h min (max) sits at least m rows back; if none, the end
    dedup: a stretch whose extremum is at the same row as the previous one of that kind is not a new extremum.
    Returns a list of dicts: kind ('trough'/'peak'), k, pos, val, s, e, line."""
    x = d[line]
    L = d['L']
    n = len(x)
    out = []
    for side, kind in (('lo', 'trough'), ('hi', 'peak')):
        last_pos = -1
        for s, e in stretches(x, side):
            k = None
            if rule == 'close50':
                k = e if e < n else None
            else:
                for t in range(s, e):
                    a = max(0, t - L)
                    seg = x[a:t + 1]
                    if kind == 'trough':
                        p = a + int(np.argmin(seg)); v = x[p]
                        ok = (x[t] - v >= D) if rule == 'rise' else (t - p >= m)
                    else:
                        p = a + int(np.argmax(seg)); v = x[p]
                        ok = (v - x[t] >= D) if rule == 'rise' else (t - p >= m)
                    if ok:
                        k = t; break
                if k is None and e < n:
                    k = e
            if k is None:
                continue
            a = max(0, k - L)
            seg = x[a:k + 1]
            p = a + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
            if dedup and p == last_pos:
                continue
            last_pos = p
            out.append({'kind': kind, 'k': int(k), 'pos': int(p), 'val': float(x[p]), 's': int(s), 'e': int(e),
                        'line': line})
    out.sort(key=lambda r: r['k'])
    return out


def to_preds(exs):
    return [(r['k'], 'over77' if r['kind'] == 'trough' else 'under23') for r in exs]


def state(d, exs):
    """Per row: the latest extremum known at or before the row (index into exs, -1 none)."""
    n = len(d['ws60r'])
    st = np.full(n, -1, int)
    j = -1
    ks = [r['k'] for r in exs]
    pi = 0
    for t in range(n):
        while pi < len(ks) and ks[pi] <= t:
            j = pi; pi += 1
        st[t] = j
    return st


def score(d, preds):
    ev, nxt, ts_ms, step = d['ev'], d['nxt'], d['ts_ms'], d['step']
    w0 = d['w0']
    P = C = op = 0
    per_day = {dd: [0, 0] for dd in DAYS}
    by_kind = {'over77': [0, 0], 'under23': [0, 0]}
    earliest = {}
    leads_all = []
    for k, kind in preds:
        if k < w0:
            continue
        j = nxt[k]
        if j < 0:
            op += 1; continue
        P += 1
        dd = str(d['date'][k])
        per_day[dd][1] += 1
        by_kind[kind][1] += 1
        if ev[j][1] == kind:
            C += 1; per_day[dd][0] += 1; by_kind[kind][0] += 1
            lead = (ts_ms[ev[j][0]] - ts_ms[k]) / 60000.0
            leads_all.append(lead)
            if j not in earliest or lead > earliest[j]:
                earliest[j] = lead
    el = list(earliest.values())
    return {'events': len(ev), 'events_predicted': len(earliest), 'predictions': P, 'correct': C,
            'precision': round(C / P, 3) if P else None,
            'median_lead_min': float(np.median(el)) if el else None,
            'median_lead_correct_min': float(np.median(leads_all)) if leads_all else None,
            'per_day': per_day, 'by_kind': by_kind, 'open': op,
            'days_held': None}


def days_held(r, base_prec):
    """a day holds when it has predictions and its precision beats the base precision"""
    if base_prec is None:
        return 0
    return sum(1 for c, p in r['per_day'].values() if p and c / p > base_prec)


def fmt(r):
    pd_ = ' '.join('%s:%d/%d' % (k[-2:], c, p) for k, (c, p) in r['per_day'].items())
    bk = r['by_kind']
    return ('P=%d C=%d prec=%s ev=%d/%d lead=%s | O %d/%d U %d/%d | %s' %
            (r['predictions'], r['correct'], r['precision'], r['events_predicted'], r['events'],
             r['median_lead_min'], bk['over77'][0], bk['over77'][1], bk['under23'][0], bk['under23'][1], pd_))


def run(name, fn_preds, fn_base, verbose=True):
    """fn_preds(d) -> preds, fn_base(d) -> preds. Returns {'1min': {'res', 'base'}, '3min': ...}."""
    out = {}
    for w in ('1min', '3min'):
        d = load(w)
        r = score(d, fn_preds(d))
        b = score(d, fn_base(d))
        r['days_held'] = days_held(r, b['precision'])
        out[w] = {'res': r, 'base': b}
        if verbose:
            print('%s %s  RES  %s' % (name, w, fmt(r)))
            print('%s %s  BASE %s' % (name, w, fmt(b)))
    return out


def slim(r):
    return {k: r[k] for k in ('events', 'events_predicted', 'predictions', 'correct', 'precision', 'median_lead_min',
                              'median_lead_correct_min', 'per_day', 'by_kind', 'open', 'days_held')}


def ledger_n():
    p = os.path.join(HERE, 'ledger.jsonl')
    if not os.path.exists(p):
        return 0
    return sum(1 for _ in open(p))


def append(entry, out, result, learned):
    e = dict(entry)
    e['base'] = {w: slim(out[w]['base']) for w in out}
    for w in out:
        e[w] = slim(out[w]['res'])
    e['result'] = result
    e['learned'] = learned
    with open(os.path.join(HERE, 'ledger.jsonl'), 'a') as f:
        f.write(json.dumps(e) + '\n')
    print('ledger n=%d result=%s' % (e['n'], result))
