"""agent10 helper: the six lines (read only, via data.py, cached to npz in this folder), the extremum finders, the
prediction scorer and the ledger writer.

SCORING (the same for every idea):
  - a prediction is (row i, kind): kind 'over77' (made from a trough) or 'under23' (made from a peak). Row i is the
    row where the prediction is KNOWN (every input is at or before row i).
  - only rows inside the window (2026-09-28 00:00:00 onwards) make predictions; the 2 h before is lookback only.
  - the prediction lasts until the next ws60r-to-oob (the first event at a row > i). It is correct when that event
    is the predicted kind. A prediction with no event after it in the window is pending and is not counted.
  - lead = that event's ts_utc minus the prediction's ts_utc, in minutes.
  - events_predicted = events with at least one correct prediction; median_lead_min = the median, over those events,
    of the lead of the EARLIEST correct prediction (the earliest time that event became predictable).
  - fresh events = events whose previous ws60r-to-oob was the other kind (or the first event in the window).
  - episodes = the distinct (event, predicted kind) pairs the predictions point at (correct / all).
  - per day = by the prediction row's date; a day held = predictions that day > 0 and precision that day >= the
    base precision at the same ws60r level that day (HIS 1129).
  - EVENTS: data.py's events() at its current default (HIS 1129 '50-crossed': a cross counts only when ws60r has
    crossed 50 since the last cross of the same kind; 17 on each table).
"""
import json
import os
import sys

import numpy as np

HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10'
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
LINES6 = LINES5 + ('ws60r',)
LB = {'1min': 120, '3min': 40}            # the 2 hour lookback, in rows
STEP = {'1min': 1, '3min': 3}             # minutes per row
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
OVER, UNDER = 1, -1                       # over77 (from a trough), under23 (from a peak)
_C = {}


def load(k):
    if k in _C:
        return _C[k]
    p = '%s/cache_%s.npz' % (HERE, k)
    if not os.path.exists(p):
        sys.path.insert(0, ROOT)
        import data as D
        np.savez(p, **D.load(k))
    z = np.load(p)
    d = {n: z[n] for n in z.files}
    d['k'] = k
    d['lb'] = LB[k]
    d['step'] = STEP[k]
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
    import data as D                              # the events come from data.py, its current default rule
    EV = D.events(d)
    ei = [e['i'] for e in EV]
    ek = [OVER if e['kind'] == 'over77' else UNDER for e in EV]
    d['ev_i'] = np.array(ei, int)
    d['ev_k'] = np.array(ek, int)
    fresh = np.ones(len(ei), bool)
    fresh[1:] = d['ev_k'][1:] != d['ev_k'][:-1]
    d['ev_fresh'] = fresh
    n = len(d['ws60r'])
    nxt = np.full(n, -1, int)                    # index into ev of the first event at a row > i
    j = 0
    for i in range(n):
        while j < len(ei) and ei[j] <= i:
            j += 1
        nxt[i] = j if j < len(ei) else -1
    d['nxt'] = nxt
    last = np.full(n, 0, int)                    # kind of the last event at a row <= i (0 = none yet)
    j = -1
    for i in range(n):
        while j + 1 < len(ei) and ei[j + 1] <= i:
            j += 1
        last[i] = d['ev_k'][j] if j >= 0 else 0
    d['last_ev'] = last
    _C[k] = d
    return d


# ---------------------------------------------------------------- extremum finders
def crosses50(x):
    """rows where x crosses under 50 (x[i-1] >= 50 > x[i]) and over 50 (x[i-1] <= 50 < x[i])."""
    un = np.flatnonzero((x[:-1] >= 50) & (x[1:] < 50)) + 1
    ov = np.flatnonzero((x[:-1] <= 50) & (x[1:] > 50)) + 1
    return un, ov


def extrema(d, line, rule='cross', dp=10.0, lb=None):
    """one extremum per 50-side stretch. A stretch below 50 runs from a cross under 50 (row a) to the next cross
    over 50 (row b); it finds a trough. A stretch above 50 finds a peak.
      rule 'cross': the extremum is known at row b (the cross back over / under 50); its value is the min (max) of
                    the line over the 2 h lookback ending at b, only rows after the previous extremum's row.
      rule 'turn':  known at the first row t > a where the line is dp points off the running min (max) since a,
                    or at b if b comes first; value = min (max) over the 2 h lookback ending at t, only rows after
                    the previous extremum's row.
    Returns a dict of arrays: kind (OVER for a trough, UNDER for a peak), known (row), row (extremum row),
    val, a (stretch start), b (stretch end)."""
    x = d[line]
    lb = d['lb'] if lb is None else lb
    n = len(x)
    side = np.where(x > 50, 1, np.where(x < 50, -1, 0))
    # stretches: walk the crosses in order
    un, ov = crosses50(x)
    cr = sorted([(i, -1) for i in un] + [(i, 1) for i in ov])
    out = {'kind': [], 'known': [], 'row': [], 'val': [], 'a': [], 'b': []}
    prev_row = 0
    for j, (a, s) in enumerate(cr):
        b = cr[j + 1][0] if j + 1 < len(cr) else n          # the end of this stretch (next cross), n = open
        if s == -1:                                          # below 50 -> trough
            if rule == 'cross':
                if b >= n:
                    continue
                t = b
            else:
                m = np.minimum.accumulate(x[a:b])
                hit = np.flatnonzero(x[a:b] - m >= dp)
                if len(hit):
                    t = a + hit[0]
                elif b < n:
                    t = b
                else:
                    continue
            lo = max(t - lb, prev_row + 1, 0)
            r = lo + int(np.argmin(x[lo:t + 1]))
            kind = OVER
        else:
            if rule == 'cross':
                if b >= n:
                    continue
                t = b
            else:
                m = np.maximum.accumulate(x[a:b])
                hit = np.flatnonzero(m - x[a:b] >= dp)
                if len(hit):
                    t = a + hit[0]
                elif b < n:
                    t = b
                else:
                    continue
            lo = max(t - lb, prev_row + 1, 0)
            r = lo + int(np.argmax(x[lo:t + 1]))
            kind = UNDER
        out['kind'].append(kind); out['known'].append(t); out['row'].append(r); out['val'].append(x[r])
        out['a'].append(a); out['b'].append(b)
        prev_row = r
    return {k: np.array(v) for k, v in out.items()}


def state(d, ex):
    """forward-filled 'latest known extremum' per row: kind, val, row, known. -1/nan before the first."""
    n = len(d['ws60r'])
    K = np.zeros(n, int); V = np.full(n, np.nan); R = np.full(n, -1); KN = np.full(n, -1)
    order = np.argsort(ex['known'], kind='stable')
    for j in order:
        t = ex['known'][j]
        K[t:] = ex['kind'][j]; V[t:] = ex['val'][j]; R[t:] = ex['row'][j]; KN[t:] = t
    return {'kind': K, 'val': V, 'row': R, 'known': KN}


# ---------------------------------------------------------------- scorer
def score(d, pi, pk):
    pi = np.asarray(pi, int); pk = np.asarray(pk, int)
    if len(pi):
        keep = d['in_window'][pi]
        pi, pk = pi[keep], pk[keep]
        u = np.unique(np.stack([pi, pk], 1), axis=0)
        pi, pk = u[:, 0], u[:, 1]
    tgt = d['nxt'][pi] if len(pi) else np.array([], int)
    pend = tgt < 0
    pi, pk, tgt = pi[~pend], pk[~pend], tgt[~pend]
    ok = d['ev_k'][tgt] == pk if len(pi) else np.array([], bool)
    lead = (d['ev_i'][tgt] - pi) * d['step'] if len(pi) else np.array([], int)
    ev_pred = np.unique(tgt[ok])
    earliest = [lead[ok & (tgt == e)].max() for e in ev_pred]
    fr = d['ev_fresh']
    fr_pred = [e for e in ev_pred if fr[e]]
    fr_lead = [lead[ok & (tgt == e)].max() for e in fr_pred]
    per_day = {}
    for day in DAYS:
        m = d['date'][pi] == day if len(pi) else np.array([], bool)
        per_day[day] = [int(ok[m].sum()), int(m.sum())]
    bykind = {}
    for kk, nm in ((OVER, 'over77'), (UNDER, 'under23')):
        m = pk == kk
        bykind[nm] = [int(ok[m].sum()), int(m.sum())]
    res = {'events': int(len(d['ev_i'])), 'events_predicted': int(len(ev_pred)), 'predictions': int(len(pi)),
           'correct': int(ok.sum()), 'pending': int(pend.sum()),
           'median_lead_min': float(np.median(earliest)) if earliest else None,
           'per_day': per_day, 'by_kind': bykind,
           'fresh_events': int(fr.sum()), 'fresh_predicted': len(fr_pred),
           'fresh_median_lead_min': float(np.median(fr_lead)) if fr_lead else None,
           'episodes': [int(len(ev_pred)), int(len(set(zip(tgt.tolist(), pk.tolist()))))]}
    res['precision'] = round(res['correct'] / res['predictions'], 4) if res['predictions'] else None
    res['_pi'], res['_ok'], res['_pk'] = pi, ok, pk
    return res


def at_level(d, base, idea):
    """HIS 1129: the base rate at the same ws60r level (level 1 = ws60r > 50 at the prediction row, 0 = not), read
    with the brief's 'the same kind of extremum': the base rate is taken per cell (extremum kind, ws60r level) and
    weighted by how many of the idea's predictions sit in each cell. Overall and per day (a day uses that day's base
    rate per cell, or the overall cell rate when the day has no base prediction in that cell). Also kept:
    precision_at_level_pooled = data.py's base_at_level on all base rows (kinds pooled)."""
    if ROOT not in sys.path:
        sys.path.insert(0, ROOT)
    import data as D
    bl = (d['ws60r'][base['_pi']] > 50).astype(int); il = (d['ws60r'][idea['_pi']] > 50).astype(int)
    bk, ik, bok = base['_pk'], idea['_pk'], base['_ok']
    cells = [(kk, L) for kk in (OVER, UNDER) for L in (1, 0)]
    rate = {}
    base['level_rates'] = {}
    for kk, L in cells:
        m = (bk == kk) & (bl == L)
        rate[(kk, L)] = bok[m].mean() if m.any() else np.nan
        base['level_rates']['%s_%s' % ('over77' if kk == OVER else 'under23', 'above50' if L else 'not_above50')] = \
            [int(bok[m].sum()), int(m.sum())]
    n = len(il)
    if n:
        tot = 0.0
        for kk, L in cells:
            ni = int(((ik == kk) & (il == L)).sum())
            if ni:
                tot += ni * rate[(kk, L)]
        base['precision_at_level'] = round(float(tot / n), 4) if not np.isnan(tot) else None
        pooled, _ = D.base_at_level(d, base['_pi'], bok, idea['_pi'])
        base['precision_at_level_pooled'] = round(float(pooled), 4) if not np.isnan(pooled) else None
    else:
        base['precision_at_level'] = base['precision_at_level_pooled'] = None
    bd = d['date'][base['_pi']]; idd = d['date'][idea['_pi']]
    pdl = {}
    for day in DAYS:
        mi = idd == day
        if not mi.any():
            pdl[day] = None
            continue
        tot = 0.0
        for kk, L in cells:
            ni = int((mi & (ik == kk) & (il == L)).sum())
            if ni:
                mb = (bd == day) & (bk == kk) & (bl == L)
                tot += ni * (bok[mb].mean() if mb.any() else rate[(kk, L)])
        pdl[day] = round(float(tot / int(mi.sum())), 4)
    base['per_day_at_level'] = pdl


def prior(d, pk_mix=None):
    """the row prior: every in-window row predicting over77 (and every row predicting under23)."""
    iw = np.flatnonzero(d['in_window'])
    return score(d, np.r_[iw, iw], np.r_[np.full(len(iw), OVER), np.full(len(iw), UNDER)])


def held(res, base):
    """a day held = the idea made predictions that day and its precision that day >= the base at level that day."""
    n = 0
    for day in DAYS:
        c, p = res['per_day'][day]; b = base.get('per_day_at_level', {}).get(day)
        if p > 0 and b is not None and not np.isnan(b) and c / p >= b:
            n += 1
    return n


def std_yes(R, lift=0.10, min_ev=8, min_days=5):
    """the standard yes_if: on BOTH tables precision >= base precision at the same ws60r level (per kind) + lift,
    events_predicted >= min_ev (of 17), held >= min_days of 7."""
    for k in ('1min', '3min'):
        r, b = R[k], R['base'][k]
        if r['precision'] is None or b.get('precision_at_level') is None:
            return False
        if not (r['precision'] >= b['precision_at_level'] + lift and r['events_predicted'] >= min_ev
                and r['days_held'] >= min_days):
            return False
    return True


def fmt(r):
    return ('%d/%d=%s ev %d/%d lead %s | fresh %d/%d lead %s | ep %d/%d | kinds o %s u %s | pend %d'
            % (r['correct'], r['predictions'], r['precision'], r['events_predicted'], r['events'],
               r['median_lead_min'], r['fresh_predicted'], r['fresh_events'], r['fresh_median_lead_min'],
               r['episodes'][0], r['episodes'][1], r['by_kind']['over77'], r['by_kind']['under23'], r['pending']))


def days_str(r):
    return ' '.join('%s:%d/%d' % (k[3:] if k.startswith('10') else k[3:], *v) for k, v in r['per_day'].items())


KEYS = ('events', 'events_predicted', 'predictions', 'correct', 'pending', 'precision', 'median_lead_min', 'per_day',
        'by_kind', 'fresh_events', 'fresh_predicted', 'fresh_median_lead_min', 'episodes')


def evaluate(gen, base_gen):
    """both tables: the idea, its base, the base at the same ws60r level, days held."""
    R = {'base': {}}
    for k in ('1min', '3min'):
        d = load(k)
        r = score(d, *gen(d)); b = score(d, *base_gen(d))
        at_level(d, b, r)
        r['days_held'] = held(r, b)
        R[k], R['base'][k] = r, b
    return R


def entry(n, idea, lines, extremum_rule, condition, yes_if, R, yes, script):
    ent = {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
           'yes_if': yes_if, 'events_rule': '50-crossed', 'events_rule_note': "data.py events() default '50-crossed' (HIS 1129), 17 per table",
           'base': {k: dict({kk: R['base'][k][kk] for kk in KEYS},
                            precision_at_level=R['base'][k]['precision_at_level'],
                            precision_at_level_pooled=R['base'][k]['precision_at_level_pooled'],
                            level_rates=R['base'][k]['level_rates'],
                            per_day_at_level=R['base'][k]['per_day_at_level']) for k in ('1min', '3min')}}
    for k in ('1min', '3min'):
        ent[k] = dict({kk: R[k][kk] for kk in KEYS}, days_held=R[k]['days_held'])
    ent['result'] = 'yes' if yes else 'no'
    ent['script'] = script
    ent['learned'] = ''
    return ent


def run(n, idea, lines, extremum_rule, condition, yes_if, gen, base_gen, script, yes_fn=None, write=True):
    """gen(d) / base_gen(d) -> (rows, kinds). yes_fn(R) is written before the run. Prints a short summary and
    appends the ledger entry (one call = one idea; do not re-run an idea file, it would append again)."""
    R = evaluate(gen, base_gen)
    yes = (yes_fn or std_yes)(R)
    for k in ('1min', '3min'):
        r, b = R[k], R['base'][k]
        print('%s idea: %s' % (k, fmt(r)))
        print('%s base: %s | at level %s' % (k, fmt(b), b['precision_at_level']))
        print('%s days idea %s | base %s | held %d' % (k, days_str(r), days_str(b), r['days_held']))
    print('RESULT', 'yes' if yes else 'no')
    ent = entry(n, idea, lines, extremum_rule, condition, yes_if, R, yes, script)
    if write:
        with open(HERE + '/ledger.jsonl', 'a') as f:
            f.write(json.dumps(ent) + '\n')
    return R, ent


def set_learned(n, text):
    """fill the 'learned' line of ledger entry n (written after reading its numbers)."""
    p = HERE + '/ledger.jsonl'
    L = [json.loads(s) for s in open(p)]
    for e in L:
        if e['n'] == n:
            e['learned'] = text
    with open(p, 'w') as f:
        for e in L:
            f.write(json.dumps(e) + '\n')
