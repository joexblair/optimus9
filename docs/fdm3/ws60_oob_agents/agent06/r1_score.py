"""Chat round 1: ONE scorer for every candidate, from the predictions its author's code made (r1_capture.py).

Scoring (the S1 window every candidate states): a prediction (row T where it is KNOWN, kind) lasts until the next
ws60r-to-oob (D.events, 50-crossed); it is correct when that event is its kind. Only rows in the window with a next
event are scored.

Per candidate and table:
  C/P            correct / predictions
  ev             events with at least one correct prediction pointing at them, of 17
  lead1          median over those events of (event ts - EARLIEST correct prediction ts), minutes (the authors' lead)
  stab           events whose LAST prediction before them is correct; stable lead = event ts - the first row of the
                 unbroken run of correct predictions that ends at the event (agent04's / agent02's 'stable' lead)
  m17            mean over all 17 events of the stable lead (0 for an event with no stable lead)
  gaps           gaps (one per event) with a prediction / of those, gaps with no wrong prediction
  order          the event-order control at the SAME rows: the kind opposite to the last ws60r-to-oob at or before T
                 (rows before the first event: no control); C/P, and how many of the candidate's predictions equal it
  armed          the armed control at the same rows: the only kind whose next cross would count (HIS 1129 50-crossed
                 rule read forward from ws60r's rows at or before T); C/P where exactly one kind is armed
  ceil           per event, the minutes from the previous event (the window open for the first) - the longest lead
                 any S1 prediction can have
Run: python3 r1_score.py [cid ...]
"""
import glob
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import io  # noqa: E402
_o = sys.stdout; sys.stdout = io.StringIO()
import data as D  # noqa: E402
sys.stdout = _o

R1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/r1'
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
_C = {}


def table(k):
    if k in _C:
        return _C[k]
    o = sys.stdout; sys.stdout = io.StringIO()
    d = D.load(k)
    sys.stdout = o
    ev = D.events(d)
    t = {'d': d, 'ev': ev, 'ei': np.array([e['i'] for e in ev]), 'ek': [e['kind'] for e in ev],
         'row': {s: i for i, s in enumerate(d['ts_utc'])}, 'step': 1 if k == '1min' else 3}
    w0 = int(np.flatnonzero(d['in_window'])[0])
    t['prev'] = np.r_[w0, t['ei'][:-1]]
    t['ceil'] = (t['ei'] - t['prev']) * t['step']
    t['arm'] = armed(d['ws60r'])
    _C[k] = t
    return t


def armed(w):
    """per row: (over77 armed, under23 armed) from ws60r's own crosses at or before the row (every cross)."""
    n = len(w)
    ao, au = np.ones(n, bool), np.ones(n, bool)
    o_ok = u_ok = True
    for i in range(n):
        if i > 0 and w[i - 1] <= 77 < w[i]:
            o_ok = False
        if i > 0 and w[i - 1] >= 23 > w[i]:
            u_ok = False
        if w[i] < 50:
            o_ok = True
        if w[i] > 50:
            u_ok = True
        ao[i], au[i] = o_ok, u_ok
    return ao, au


def score(k, preds):
    t = table(k)
    d, ei, ek = t['d'], t['ei'], t['ek']
    P = sorted({(t['row'][s], kind) for s, kind in preds if s in t['row'] and d['in_window'][t['row'][s]]})
    rows = []
    for r, kind in P:
        j = int(np.searchsorted(ei, r, side='right'))
        if j < len(ei):
            rows.append((r, kind, j, ek[j] == kind))
    by = {}
    for r, kind, j, ok in rows:
        by.setdefault(j, []).append((r, ok))
    lead1, stab = {}, {}
    for j, L in by.items():
        oks = [r for r, ok in L if ok]
        if oks:
            lead1[j] = (ei[j] - oks[0]) * t['step']
        if L[-1][1]:
            q = len(L) - 1
            while q > 0 and L[q - 1][1]:
                q -= 1
            stab[j] = (ei[j] - L[q][0]) * t['step']
    pd = {x: [0, 0] for x in DAYS}
    for r, kind, j, ok in rows:
        pd[str(d['date'][r])][0] += ok
        pd[str(d['date'][r])][1] += 1
    # controls at the same rows
    oc = on = agree = 0
    ac = an = 0
    ao, au = t['arm']
    for r, kind, j, ok in rows:
        if j >= 1:
            ctl = 'over77' if ek[j - 1] == 'under23' else 'under23'
            on += 1; oc += ctl == ek[j]; agree += ctl == kind
        if ao[r] != au[r]:
            ctl = 'over77' if ao[r] else 'under23'
            an += 1; ac += ctl == ek[j]
    C = sum(x[3] for x in rows)
    return {'P': len(rows), 'C': C, 'prec': C / len(rows) if rows else None, 'ev': len(lead1),
            'lead1': float(np.median(list(lead1.values()))) if lead1 else None,
            'stab_ev': len(stab), 'stab': float(np.median(list(stab.values()))) if stab else None,
            'm17': float(sum(stab.values()) / 17.0), 'gaps': len(by),
            'clean': sum(1 for L in by.values() if all(ok for _, ok in L)),
            'first_ok': sum(1 for L in by.values() if L[0][1]),
            'order': (oc, on, agree), 'armed': (ac, an), 'per_day': pd,
            'days_clean': sum(1 for x in DAYS if pd[x][1] and pd[x][0] == pd[x][1]),
            'days_with': sum(1 for x in DAYS if pd[x][1]),
            'ceil_share': float(np.median([stab[j] / t['ceil'][j] for j in stab])) if stab else None,
            '_lead1': lead1, '_stab': stab, '_rows': rows}


def load_all():
    P = {}
    for f in sorted(glob.glob(R1 + '/preds_*.json')):
        P.update(json.load(open(f)))
    return P


def fmt(cid, k, s):
    return ('%-5s %s C/P %3d/%3d=%.3f ev %2d/17 lead1 %5s | stab %2d med %5s m17 %5.1f share %s | gaps %2d clean %2d '
            '1st %2d | order %d/%d agree %d | armed %d/%d | days clean %d/%d' % (
                cid, k, s['C'], s['P'], s['prec'] or 0, s['ev'], s['lead1'], s['stab_ev'], s['stab'], s['m17'],
                None if s['ceil_share'] is None else round(s['ceil_share'], 3), s['gaps'], s['clean'], s['first_ok'],
                *s['order'], *s['armed'], s['days_clean'], s['days_with']))


if __name__ == '__main__':
    P = load_all()
    ids = sys.argv[1:] or sorted(P, key=lambda c: int(c[1:]) if c[1:].isdigit() else 999)
    for cid in ids:
        for k in ('1min', '3min'):
            print(fmt(cid, k, score(k, P[cid][k])))
