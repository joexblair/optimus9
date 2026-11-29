"""agent07 helper - the extremum finders, the scorer and the ledger writer for the ws60r-to-oob research (READ ONLY on
the db; every file written lives in agent07/).

Scoring (the same for every idea):
  - a prediction is (row T, kind) with kind 'over77' (from a trough) or 'under23' (from a peak); T is the row where the
    prediction is KNOWN; only rows in the window count.
  - a prediction lasts until the next ws60r-to-oob (the first event row > T). It is correct when that event is its kind.
    A prediction after the last event has no next event and is left out (unresolved).
  - an event is predicted when at least one correct prediction points at it.
  - lead_first = event ts - the earliest correct prediction that points at it (minutes).
  - lead_stable = event ts - the first correct prediction after the last wrong one that points at it (minutes).
  - flip event = an event whose kind differs from the event before it (the first event in the window counts as a flip).
  - per day = by the prediction row's date.  days_held = days where the idea's precision > the base's precision that day
    (a day with no idea prediction does not hold). From idea 22 on, a day where the idea is perfect (correct == predictions)
    also holds even when the base is perfect that day (ideas 1-21 used the strict > only).
"""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D  # noqa: E402

HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07'
LEDGER = os.path.join(HERE, 'ledger.jsonl')
LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
STEP = {'1min': 1, '3min': 3}
TABLES = ('1min', '3min')


def get(which):
    d = D.load(which)
    return d, D.events(d)


def nrows(which, hours):
    return int(round(hours * 60 / STEP[which]))


# ----------------------------------------------------------------------------------------------------------- extrema
def extrema(x, LB, known='close', X=None, K=None):
    """The peaks and troughs of one line.
    A cross under 50 (x[t-1] >= 50 > x[t]) starts a trough search; a cross over 50 (x[t-1] <= 50 < x[t]) starts a peak
    search. A new extremum per search. The extremum is the lowest (trough) / highest (peak) value over the 2 hour lookback
    [t-LB, t], never earlier than the row after the previous extremum (so troughs and peaks alternate).
    known='close' : known at the row the line crosses back over (trough) / under (peak) 50.
    known='rise'  : known at the first row of the search where the line is >= X points off the candidate (trough: x >=
                    min + X; peak: x <= max - X); if that never happens, known at the closing cross.
    known='hold'  : known at the first row where the candidate is K rows old with no new low / high since (and the line
                    is off it); if that never happens, known at the closing cross.
    Returns a list of dicts: kind ('trough'/'peak'), at (row of the extremum), val, known (row), start (row of the cross
    that started the search), closed (row of the closing cross or None if the tape ends)."""
    n = len(x)
    out = []
    state, start, prev_at, found = None, None, -1, False

    def cand(t):
        lo = max(t - LB, prev_at + 1, 0)
        seg = x[lo:t + 1]
        a = lo + (int(np.argmin(seg)) if state == 'trough' else int(np.argmax(seg)))
        return a

    for t in range(1, n):
        up = x[t - 1] <= 50 < x[t]
        dn = x[t - 1] >= 50 > x[t]
        closing = (state == 'trough' and up) or (state == 'peak' and dn)
        if state is not None and not found and not closing and known in ('rise', 'hold'):
            a = cand(t)
            ok = False
            if known == 'rise':
                ok = (x[t] >= x[a] + X) if state == 'trough' else (x[t] <= x[a] - X)
            else:
                ok = (t - a >= K) and x[t] != x[a]
            if ok:
                out.append({'kind': state, 'at': a, 'val': float(x[a]), 'known': t, 'start': start, 'closed': None})
                prev_at, found = a, True
        if closing:
            if not found:
                a = cand(t - 1) if t - 1 >= 0 else t
                out.append({'kind': state, 'at': a, 'val': float(x[a]), 'known': t, 'start': start, 'closed': t})
                prev_at = a
            else:
                out[-1]['closed'] = t
            state = 'peak' if state == 'trough' else 'trough'
            start, found = t, False
        elif state is None:
            if up:
                state, start = 'peak', t
            elif dn:
                state, start = 'trough', t
    return out


def state_arrays(n, ex):
    """Per row t: the last extremum KNOWN at or before t -> kind (+1 peak, -1 trough, 0 none), val, at, known, idx."""
    kind = np.zeros(n, int); val = np.full(n, np.nan); at = np.full(n, -1); kn = np.full(n, -1); idx = np.full(n, -1)
    for j, e in enumerate(ex):
        t = e['known']
        kind[t:] = 1 if e['kind'] == 'peak' else -1
        val[t:] = e['val']; at[t:] = e['at']; kn[t:] = t; idx[t:] = j
    return {'kind': kind, 'val': val, 'at': at, 'known': kn, 'idx': idx}


def to_preds(ex, keep=None):
    """Extremum list -> predictions (known row, 'over77' for a trough / 'under23' for a peak)."""
    out = []
    for j, e in enumerate(ex):
        if keep is None or keep(j, e):
            out.append((e['known'], 'over77' if e['kind'] == 'trough' else 'under23'))
    return out


def rising_edges(mask_over, mask_under):
    """Boolean per-row conditions -> predictions at the rows where a condition turns true."""
    out = []
    for m, k in ((mask_over, 'over77'), (mask_under, 'under23')):
        if m is None:
            continue
        m = np.asarray(m, bool)
        e = np.flatnonzero(m & ~np.r_[False, m[:-1]])
        out += [(int(i), k) for i in e]
    return out


# ----------------------------------------------------------------------------------------------------------- scoring
def score(which, preds):
    d, ev = get(which)
    step = STEP[which]
    inw = d['in_window']
    evi = np.array([e['i'] for e in ev]); evk = np.array([e['kind'] for e in ev])
    flip = np.array([j == 0 or evk[j] != evk[j - 1] for j in range(len(ev))])
    P = sorted(set((int(i), k) for i, k in preds if inw[int(i)]))
    per_day = {dd: [0, 0] for dd in DAYS}
    n_pred = n_cor = 0
    by_ev = {}
    flip_pred, rep_pred = [0, 0], [0, 0]
    resolved = []
    for i, k in P:
        j = int(np.searchsorted(evi, i, side='right'))
        if j >= len(evi):
            continue
        ok = evk[j] == k
        resolved.append((i, k, bool(ok)))
        n_pred += 1; n_cor += int(ok)
        dd = d['date'][i]
        per_day[dd][0] += int(ok); per_day[dd][1] += 1
        by_ev.setdefault(j, []).append((i, ok))
        fp = j == 0 or evk[j - 1] != k          # the prediction's kind differs from the last event at or before T
        fl = flip_pred if fp else rep_pred
        fl[0] += int(ok); fl[1] += 1
    lf, ls, pred_ev, pred_flip = [], [], 0, 0
    lead_of = {}
    for j, L in by_ev.items():
        cor = [i for i, ok in L if ok]
        if not cor:
            continue
        pred_ev += 1; pred_flip += int(flip[j])
        wrong = [i for i, ok in L if not ok]
        lf.append((evi[j] - min(cor)) * step)
        w = max(wrong) if wrong else -1
        after = [i for i in cor if i > w]
        ls.append((evi[j] - min(after)) * step if after else 0)
        lead_of[j] = lf[-1]
    return {'events': len(ev), 'events_predicted': pred_ev, 'predictions': n_pred, 'correct': n_cor,
            'precision': round(100.0 * n_cor / n_pred, 1) if n_pred else None,
            'median_lead_min': float(np.median(lf)) if lf else None,
            'median_lead_stable_min': float(np.median(ls)) if ls else None,
            'flip_events': int(flip.sum()), 'flip_events_predicted': pred_flip,
            'flip_pred': flip_pred, 'repeat_pred': rep_pred,
            'per_day': per_day, '_lead_of': lead_of, '_resolved': resolved}


def held(res, base):
    h = 0
    for dd in DAYS:
        c, p = res['per_day'][dd]; bc, bp = base['per_day'][dd]
        if p and (c == p or (bp and c / p > bc / bp)):    # from idea 22: a perfect day holds even when the base is perfect
            h += 1
        elif p and not bp:
            h += 1
    return h


def row_base(which, kinds=('over77', 'under23')):
    """Every in-window row predicts the given kind(s): the no-extremum base."""
    d, ev = get(which)
    return [(int(i), k) for i in np.flatnonzero(d['in_window']) for k in kinds]


def fmt(which, r, b):
    pd = ' '.join('%s %d/%d' % (dd[3:] if dd[:2] == '10' else dd, *r['per_day'][dd]) for dd in DAYS)
    return ('%s ev %d pred_ev %d (flip %d/%d) | preds %d cor %d = %s%% | base %d/%d = %s%% | lead med first %s stable %s'
            ' | held %d/7 | flip-pred %d/%d rep-pred %d/%d (base flip %d/%d rep %d/%d) | %s' % (
                which, r['events'], r['events_predicted'], r['flip_events_predicted'],
                r['flip_events'], r['predictions'], r['correct'], r['precision'], b['correct'],
                b['predictions'], b['precision'], r['median_lead_min'], r['median_lead_stable_min'],
                r['days_held'], *r['flip_pred'], *r['repeat_pred'], *b['flip_pred'], *b['repeat_pred'], pd))


def level_base(which, r, b):
    """HIS 1129 base: the same kind of extremum without the condition, taken at ws60r's own level (above / below 50 at
    the known row). Cells = kind (over77 / under23 prediction) x level; each cell's base rate is weighted by the idea's
    own predictions in that cell. Per day: the same with that day's base predictions (a cell with no base prediction
    that day takes the whole-window cell rate). Returns (rate %, at_level dict, per-day rate dict)."""
    d, _ = get(which)
    lv = lambda i: int(d['ws60r'][i] > 50.0)
    def cells(res):
        c = {}
        for i, k, ok in res:
            c.setdefault((k, lv(i)), [0, 0]); c[(k, lv(i))][0] += int(ok); c[(k, lv(i))][1] += 1
        return c
    def wrate(bc, ic, fall):
        tot = n = 0
        for key, (_, ni) in ic.items():
            if key in bc and bc[key][1]:
                rr = bc[key][0] / bc[key][1]
            elif fall is not None and key in fall and fall[key][1]:
                rr = fall[key][0] / fall[key][1]
            else:
                continue
            tot += ni * rr; n += ni
        return 100.0 * tot / n if n else None
    bc, ic = cells(b['_resolved']), cells(r['_resolved'])
    at = {'above50': [0, 0], 'below50': [0, 0]}
    for (k, L), (c, p) in bc.items():
        a = at['above50' if L else 'below50']; a[0] += c; a[1] += p
    for (k, L), (c, p) in bc.items():
        at['%s_%s' % ('trough' if k == 'over77' else 'peak', 'above50' if L else 'below50')] = [c, p]
    pdr = {}
    for dd in DAYS:
        bcd = cells([x for x in b['_resolved'] if d['date'][x[0]] == dd])
        icd = cells([x for x in r['_resolved'] if d['date'][x[0]] == dd])
        pdr[dd] = wrate(bcd, icd, bc)
    rate = wrate(bc, ic, None)
    return (round(rate, 1) if rate is not None else None), at, pdr


def held_level(res, pdr, strict):
    h = 0
    for dd in DAYS:
        c, p = res['per_day'][dd]
        if not p:
            continue
        if (not strict and c == p) or (pdr[dd] is not None and 100.0 * c / p > pdr[dd]):
            h += 1
    return h


def run(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn):
    if os.environ.get('AG7_RERUN') == '1' or not os.path.exists(os.path.join(HERE, 'OLD_RULES')):
        return run_new(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn)
    return run_old(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn)


LAST = {}


def run_new(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn):
    """HIS 1129 rules: D.events 50-crossed (17 / 17) and the base at ws60r's level. With AG7_RERUN=1 the entry goes
    to rerun_50crossed.jsonl (a re-run of ledger entry n); otherwise to pending/<n>.json for commit()."""
    R = {}
    rerun = os.environ.get('AG7_RERUN') == '1'
    for w in TABLES:
        LAST[w] = pred_fn(w)
        r = score(w, LAST[w]); b = score(w, base_fn(w))
        rate, at, pdr = level_base(w, r, b)
        r['days_held'] = held_level(r, pdr, strict=(n <= 21))
        r['base'] = {k: b[k] for k in ('predictions', 'correct', 'precision', 'events_predicted',
                                       'median_lead_min', 'median_lead_stable_min')}
        r['base']['precision_at_level'] = rate
        r['base']['at_level'] = at
        r['base']['per_day_at_level'] = {k: (round(v, 1) if v is not None else None) for k, v in pdr.items()}
        r['base']['per_day'] = b['per_day']
        r['base_precision'] = rate
        R[w] = r
        bb = dict(b); bb['precision'] = rate
        print(fmt(w, r, bb).split(' | flip-pred')[0], '| base(no level) %s%%' % b['precision'],
              '| at_level', ' '.join('%s %d/%d' % (k, *v) for k, v in at.items() if '_' in k))
    res = 'yes' if yes_fn(R) else 'no'
    print('RESULT', res, '(re-run of ledger %d)' % n if rerun else '')
    ent = {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
           'yes_if': yes_if, 'events_rule': '50-crossed', 'base': {w: R[w].pop('base') for w in TABLES}}
    for w in TABLES:
        R[w].pop('_lead_of', None); R[w].pop('_resolved', None)
        ent[w] = R[w]
    ent['result'] = res
    ent['script'] = 'agent07/' + os.path.basename(script)
    if os.environ.get('AG7_PROBE') == '1':
        return R
    if rerun:
        ent['rerun_of'] = n
        with open(os.path.join(HERE, 'rerun_50crossed.jsonl'), 'a') as f:
            f.write(json.dumps(ent) + '\n')
    else:
        os.makedirs(os.path.join(HERE, 'pending'), exist_ok=True)
        with open(os.path.join(HERE, 'pending', '%d.json' % n), 'w') as f:
            json.dump(ent, f)
    return R


def run_old(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, base_fn, yes_fn):
    """pred_fn(which) -> preds; base_fn(which) -> base preds; yes_fn(R) -> bool where R[which] = result dict with
    'base' inside. Writes pending/<n>.json; commit(n, learned) appends it to the ledger."""
    R = {}
    for w in TABLES:
        r = score(w, pred_fn(w)); b = score(w, base_fn(w))
        r['days_held'] = held(r, b)
        r['base'] = {k: b[k] for k in ('predictions', 'correct', 'precision', 'events_predicted',
                                       'median_lead_min', 'median_lead_stable_min', 'flip_pred', 'repeat_pred')}
        r['base']['per_day'] = b['per_day']
        r['base_precision'] = b['precision']
        R[w] = r
        print(fmt(w, r, b))
    res = 'yes' if yes_fn(R) else 'no'
    print('RESULT', res)
    ent = {'n': n, 'idea': idea, 'lines': lines, 'extremum_rule': extremum_rule, 'condition': condition,
           'yes_if': yes_if, 'base': {w: R[w].pop('base') for w in TABLES}}
    for w in TABLES:
        R[w].pop('_lead_of', None); R[w].pop('_resolved', None)
        ent[w] = R[w]
    ent['result'] = res
    ent['script'] = 'agent07/' + os.path.basename(script)
    os.makedirs(os.path.join(HERE, 'pending'), exist_ok=True)
    with open(os.path.join(HERE, 'pending', '%d.json' % n), 'w') as f:
        json.dump(ent, f)
    return R


def commit(n, learned):
    p = os.path.join(HERE, 'pending', '%d.json' % n)
    ent = json.load(open(p))
    ent['learned'] = learned
    have = [json.loads(l)['n'] for l in open(LEDGER)] if os.path.exists(LEDGER) else []
    assert n not in have, 'entry %d already in the ledger' % n
    with open(LEDGER, 'a') as f:
        f.write(json.dumps(ent) + '\n')
    os.remove(p)
    print('ledger now', len(have) + 1)


# ---- yes_if helpers
def std_yes(R, lift=10.0, held_min=5, ev_frac=0.25):
    """precision >= base + lift points AND days_held >= held_min AND events_predicted >= ev_frac of events, on BOTH."""
    for w in TABLES:
        r = R[w]
        if r['precision'] is None or r['base_precision'] is None:
            return False
        if r['precision'] < r['base_precision'] + lift or r['days_held'] < held_min:
            return False
        if r['events_predicted'] < ev_frac * r['events']:
            return False
    return True


# ----------------------------------------------------------------------------------------------------------- one-line ideas
RULE_TXT = {
    'close': '{a} starts a {k} search; {k} = {ext} {L} over the 2 h lookback (not before the row after the previous {o}); known at the row {L} crosses back {b} 50',
    'rise': '{a} starts a {k} search; candidate = {ext} {L} over the 2 h lookback (not before the row after the previous {o}); known at the first row {L} is {X} points off the candidate (else at the cross back {b} 50); one {k} per search',
    'hold': '{a} starts a {k} search; candidate = {ext} {L} over the 2 h lookback (not before the row after the previous {o}); known at the first row the candidate is {K} rows old with no new {ext2} (else at the cross back {b} 50); one {k} per search',
}


def rule_text(L, kind, rule, X=None, K=None):
    t = kind == 'trough'
    return RULE_TXT[rule].format(a='cross under 50' if t else 'cross over 50', k=kind, ext='lowest' if t else 'highest',
                                 L=L, o='peak' if t else 'trough', b='over' if t else 'under', X=X, K=K,
                                 ext2='low' if t else 'high')


def ex_of(w, L, rule='rise', X=10, K=None, LBh=2):
    d, _ = get(w)
    key = (w, L, rule, X, K, LBh)
    if key not in _EXC:
        _EXC[key] = extrema(d[L], nrows(w, LBh), rule, X=X, K=K)
    return _EXC[key]


_EXC = {}


def single(n, idea, L, kind, cond, cond_txt, yes_if, script, lines=None, rule='rise', X=10, K=None, yes=None,
           base_cond=None, LBh=2):
    """One line's extremum of `kind` (trough -> over77, peak -> under23) filtered by cond(w, d, j, e, ex).
    Base = the same line, kind and rule with no condition (or base_cond)."""
    def pr(w):
        d, _ = get(w); ex = ex_of(w, L, rule, X, K, LBh)
        return to_preds(ex, keep=lambda j, e: e['kind'] == kind and cond(w, d, j, e, ex))

    def bs(w):
        d, _ = get(w); ex = ex_of(w, L, rule, X, K, LBh)
        return to_preds(ex, keep=lambda j, e: e['kind'] == kind and (base_cond is None or base_cond(w, d, j, e, ex)))
    return run(n, idea, lines or [L], rule_text(L, kind, rule, X, K) + ('' if LBh == 2 else ' [lookback %s h]' % LBh),
               cond_txt, yes_if, script, pr, bs, yes or (lambda R: std_yes(R, 10, 5, 0.15)))


STD_YES = ('yes if precision >= base ({b}) + 10 points on both tables, days_held >= 5 on both, '
           'events_predicted >= 15% of events on both')


def both(n, idea, L, cond_tr, cond_pk, cond_txt, yes_if, script, lines=None, rule='rise', X=10, K=None, yes=None,
         LBh=2, base_tr=None, base_pk=None):
    """Both kinds on one line: troughs passing cond_tr -> over77, peaks passing cond_pk -> under23.
    Base = every trough and peak of the same line and rule."""
    def pr(w):
        d, _ = get(w); ex = ex_of(w, L, rule, X, K, LBh)
        return to_preds(ex, keep=lambda j, e: (cond_tr(w, d, j, e, ex) if e['kind'] == 'trough'
                                               else cond_pk(w, d, j, e, ex)))

    def bs(w):
        d, _ = get(w); ex = ex_of(w, L, rule, X, K, LBh)
        if base_tr is None:
            return to_preds(ex)
        return to_preds(ex, keep=lambda j, e: (base_tr(w, d, j, e, ex) if e['kind'] == 'trough'
                                               else base_pk(w, d, j, e, ex)))
    rt = rule_text(L, 'trough', rule, X, K) + ' | ' + rule_text(L, 'peak', rule, X, K)
    return run(n, idea, lines or [L], rt + ('' if LBh == 2 else ' [lookback %s h]' % LBh), cond_txt, yes_if, script,
               pr, bs, yes or (lambda R: std_yes(R, 10, 5, 0.25)))


STD_YES2 = ('yes if precision >= base ({b}) + 10 points on both tables, days_held >= 5 on both, '
            'events_predicted >= 25% of events on both')


def last_cross(x):
    """per row t: (row of the last cross over 50 at or before t, row of the last cross under 50 at or before t), -1 if none."""
    n = len(x); up = np.full(n, -1); dn = np.full(n, -1)
    lu = ld = -1
    for t in range(1, n):
        if x[t - 1] <= 50 < x[t]:
            lu = t
        elif x[t - 1] >= 50 > x[t]:
            ld = t
        up[t] = lu; dn[t] = ld
    return up, dn


def union(n, idea, Ls, cond_tr, cond_pk, cond_txt, yes_if, script, lines=None, rule='rise', X=10, K=None, yes=None,
          LBh=2, base_tr=None, base_pk=None):
    """Several lines' extremums in one prediction stream (same-row same-kind predictions count once).
    Base = the same lines' extremums under base_tr / base_pk (or every extremum)."""
    def mk(ct, cp):
        def f(w):
            d, _ = get(w); out = []
            for L in Ls:
                ex = ex_of(w, L, rule, X, K, LBh)
                out += to_preds(ex, keep=lambda j, e: True if ct is None else
                                (ct(w, d, j, e, ex) if e['kind'] == 'trough' else cp(w, d, j, e, ex)))
            return out
        return f
    rt = 'for each of %s: ' % ', '.join(Ls) + rule_text('the line', 'trough', rule, X, K) + ' | ' + \
        rule_text('the line', 'peak', rule, X, K)
    return run(n, idea, lines or list(Ls), rt, cond_txt, yes_if, script, mk(cond_tr, cond_pk), mk(base_tr, base_pk),
               yes or (lambda R: std_yes(R, 10, 5, 0.25)))


# ----------------------------------------------------------------------------------------------------------- sitting 2
def ev_table(which, preds=None):
    """Per event: kind, correct / wrong predictions pointing at it, lead_first, lead_stable (min). Steering print only."""
    r = score(which, LAST[which] if preds is None else preds)
    d, ev = get(which)
    evi = np.array([e['i'] for e in ev])
    by = {}
    for i, k, ok in r['_resolved']:
        j = int(np.searchsorted(evi, i, side='right'))
        by.setdefault(j, [0, 0, None, -1])
        b = by[j]; b[0] += int(ok); b[1] += int(not ok)
        if ok and b[2] is None:
            b[2] = i
        if not ok:
            b[3] = max(b[3], i)
    out = []
    for j, e in enumerate(ev):
        c, wr, first, lw = by.get(j, [0, 0, None, -1])
        out.append('%s %s c%d w%d lead %s' % (e['ts_utc'][5:16], e['kind'][:2], c, wr,
                                             (e['i'] - first) * STEP[which] if first is not None else '-'))
    return out
