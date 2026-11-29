"""agent03 helper: extremum finders, scoring, ledger writer. READ ONLY on the db (through data.py).

Scoring rule used by every idea unless the idea says otherwise (the prediction lasts until the next ws60r-to-oob):
  a prediction made at row p (p in the window) names a kind: a trough names over77, a peak names under23.
  it is CORRECT when the next ws60r-to-oob after row p (event row > p) is that kind. A prediction with no event after
  it (end of tape) is unresolved and not counted.
  events_predicted = events with at least one correct prediction made after the previous event (rows in
  [prev event row, event row) ).
  lead of an event = event ts - the EARLIEST correct prediction for it (minutes); median_lead_min = median over the
  predicted events.
  base = the same extremum kind(s) with no condition, same scoring.
  day held = that day's correct/predictions > that day's base correct/predictions (base itself: > 0.5).
"""
import sys, json
import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
import data as D

LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
DAYS = ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04')
LEDGER = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/ledger.jsonl'
_G = {}


RULE = '50-crossed'     # HIS 1129 change (READ FIRST item 1); entries 1-25 were scored on 'every-cross'


def get(k, rule=None):
    rule = rule or RULE
    if (k, rule) in _G:
        return _G[(k, rule)]
    d = dict(D.load(k))
    ev = D.events(d, rule)
    d['rule'] = rule
    d['ev'] = ev
    d['step'] = 1 if k == '1min' else 3
    d['L2h'] = 120 // d['step']
    d['ev_row'] = np.array([e['i'] for e in ev])
    d['ev_kind'] = np.array([e['kind'] for e in ev])
    d['n'] = len(d['ws60r'])
    _G[(k, rule)] = d
    return d


def mins(d, minutes):
    return int(round(minutes / d['step']))


# ---------------------------------------------------------------- 50-cross stretches
def stretches(x):
    """list of (side, a, b): side 'lo' (below 50) or 'hi'; a = first row of the stretch (row of the cross, or 0),
    b = row of the cross that ends it (None if still open at tape end). over 50 = prev <= 50 < this; under = prev >= 50 > this."""
    out, n = [], len(x)
    side = 'lo' if x[0] < 50 else 'hi'
    a = 0
    for i in range(1, n):
        if side == 'lo' and x[i - 1] <= 50 < x[i]:
            out.append(('lo', a, i)); side, a = 'hi', i
        elif side == 'hi' and x[i - 1] >= 50 > x[i]:
            out.append(('hi', a, i)); side, a = 'lo', i
    out.append((side, a, None))
    return out


def ext_stretch(d, line, L=None):
    """R1: trough = min of the line over its below-50 stretch (cross under 50 .. cross back over 50); peak mirror.
    known at the row of the cross that ends the stretch. L (rows): if given, the extremum is the min/max over
    [end-L, end] instead (R2: the 2 hour lookback from the cross back)."""
    x = d[line]; out = []
    for side, a, b in stretches(x):
        if b is None:
            continue
        lo = a if L is None else max(0, b - L)
        seg = x[lo:b]
        if side == 'lo':
            m = lo + int(np.argmin(seg)); out.append(dict(kind='trough', known=b, at=m, val=float(x[m]), start=a))
        else:
            m = lo + int(np.argmax(seg)); out.append(dict(kind='peak', known=b, at=m, val=float(x[m]), start=a))
    return out


def ext_turn(d, line, D_pts, L=None, once=True):
    """R3: after the cross under 50 (row a), running min since a (or over the last L rows if L) ; the trough is known
    at the first row t (still in the below-50 stretch OR after it, until the next cross under) where
    x[t] - running_min >= D_pts. once=True: one trough per below-50 stretch. Peak mirror."""
    x = d[line]; out = []
    for side, a, b in stretches(x):
        end = (b if b is not None else len(x) - 1)
        sgn = 1 if side == 'lo' else -1
        best = None; bi = None
        for t in range(a, end + 1):
            v = x[t]
            if t < end or b is None:
                if best is None or sgn * v < sgn * best:
                    best, bi = v, t
            if sgn * (v - best) >= D_pts:
                out.append(dict(kind='trough' if side == 'lo' else 'peak', known=t, at=bi, val=float(best), start=a))
                if once:
                    break
                best, bi = v, t
    return out


def ext_2h_new(d, line):
    """R2-new: at the cross that ends a below-50 stretch (row b), trough = lowest value over the 2 hour lookback
    [b - 2h, b) ; known at b. Kept only when that trough row is NEW (differs from the previous R2 trough's row), so one
    extremum per trough. Peak mirror at the cross that ends an above-50 stretch."""
    E = ext_stretch(d, line, L=d['L2h'])
    last = {}; out = []
    for e in E:
        if last.get(e['kind']) != e['at']:
            out.append(e)
        last[e['kind']] = e['at']
    return out


def ext_early(d, line, D_pts):
    """R1-early: same stretches as R1, one extremum per stretch; known at the FIRST row t of the below-50 stretch where
    x[t] - (lowest value since the cross under 50) >= D_pts, or at the cross back over 50 if that comes first.
    trough row = the lowest row up to the known row. Peak mirror."""
    x = d[line]; out = []
    for side, a, b in stretches(x):
        if b is None:
            continue
        sgn = 1 if side == 'lo' else -1
        best, bi, kn = None, None, b
        for t in range(a, b):
            v = x[t]
            if best is None or sgn * v < sgn * best:
                best, bi = v, t
            if sgn * (v - best) >= D_pts:
                kn = t; break
        out.append(dict(kind='trough' if side == 'lo' else 'peak', known=kn, at=bi, val=float(x[bi]), start=a))
    return out


# ---------------------------------------------------------------- scoring
def score(d, preds, base_preds=None):
    """preds: list of (row, kind) kind in {'over77','under23'}. returns dict with counts, per day, leads."""
    ev_row, ev_kind, ts = d['ev_row'], d['ev_kind'], d['ts_ms']
    res = dict(events=int(len(ev_row)), predictions=0, correct=0, per_day={k: [0, 0] for k in DAYS},
               by_kind={'over77': [0, 0], 'under23': [0, 0]})
    first_ok = {}
    leads_all = []
    wrong_ev = set()
    rows_ok = []
    for p, kind in preds:
        if not d['in_window'][p]:
            continue
        j = int(np.searchsorted(ev_row, p, side='right'))
        if j >= len(ev_row):
            continue
        ok = ev_kind[j] == kind
        rows_ok.append((int(p), kind, bool(ok)))
        res['predictions'] += 1; res['correct'] += int(ok)
        dd = d['date'][p]
        res['per_day'][dd][1] += 1; res['per_day'][dd][0] += int(ok)
        res['by_kind'][kind][1] += 1; res['by_kind'][kind][0] += int(ok)
        if not ok:
            wrong_ev.add(j)
        if ok:
            lead = (ts[ev_row[j]] - ts[p]) / 60000.0
            leads_all.append(lead)
            if j not in first_ok or lead > first_ok[j]:
                first_ok[j] = lead
    res['events_predicted'] = len(first_ok)
    res['events_clean'] = int(sum(1 for j in first_ok if j not in wrong_ev))
    res['events_with_wrong'] = len(wrong_ev)
    res['turn_leads'] = sorted(round(first_ok[j], 1) for j in first_ok if (j == 0 or ev_kind[j] != ev_kind[j - 1]))
    res['ev_pred_by_kind'] = {k: int(sum(1 for j in first_ok if ev_kind[j] == k)) for k in ('over77', 'under23')}
    res['ev_by_kind'] = {k: int((ev_kind == k).sum()) for k in ('over77', 'under23')}
    turn = np.array([j == 0 or ev_kind[j] != ev_kind[j - 1] for j in range(len(ev_kind))])
    res['turn_events'] = int(turn.sum())
    res['turn_events_predicted'] = int(sum(1 for j in first_ok if turn[j]))
    tl = [first_ok[j] for j in first_ok if turn[j]]
    res['turn_median_lead_min'] = float(np.median(tl)) if tl else None
    L = sorted(first_ok.values())
    res['median_lead_min'] = float(np.median(L)) if L else None
    res['median_lead_all_correct'] = float(np.median(leads_all)) if leads_all else None
    res['precision'] = round(res['correct'] / res['predictions'], 4) if res['predictions'] else None
    res['_rows'] = rows_ok
    return res


def base_at_level_kind(d, base_res, res):
    """HIS 1129 base: the base predictions' correct rate per (kind, ws60r above / below 50 at the known row), weighted by
    the idea's own predictions per (kind, level). Returns (rate, per-day rates, at_level counts, D.base_at_level mixed)."""
    w = d['ws60r']
    tab = {}
    for p, k, ok in base_res['_rows']:
        key = (k, int(w[p] > 50)); tab.setdefault(key, [0, 0]); tab[key][0] += ok; tab[key][1] += 1

    def rate(rows):
        t, n = 0.0, 0
        for p, k, ok in rows:
            c = tab.get((k, int(w[p] > 50)))
            if c and c[1]:
                t += c[0] / c[1]; n += 1
        return t / n if n else None
    per_day = {dd: rate([r for r in res['_rows'] if d['date'][r[0]] == dd]) for dd in DAYS}
    at_level = {'above50': [0, 0], 'below50': [0, 0]}
    for (k, L), (c, n) in tab.items():
        a = at_level['above50' if L else 'below50']; a[0] += c; a[1] += n
    by_kind_level = {'%s_%s' % (k, 'above50' if L else 'below50'): v for (k, L), v in sorted(tab.items())}
    mixed = None
    if res['_rows'] and base_res['_rows']:
        mixed, _ = D.base_at_level(d, [r[0] for r in base_res['_rows']], [r[2] for r in base_res['_rows']],
                                   [r[0] for r in res['_rows']])
        mixed = float(mixed)
    return rate(res['_rows']), per_day, at_level, by_kind_level, mixed


def held_level(res, per_day_base):
    n = 0
    for k in DAYS:
        c, p = res['per_day'][k]
        if p == 0 or per_day_base.get(k) is None:
            continue
        if c / p > per_day_base[k]:
            n += 1
    return n


def held(res, base):
    n = 0
    for k in DAYS:
        c, p = res['per_day'][k]
        if p == 0:
            continue
        bc, bp = base['per_day'][k] if base else (0, 0)
        bprec = bc / bp if bp else 0.5
        if base is None:
            bprec = 0.5
        if c / p > bprec:
            n += 1
    return n


def ext_preds(exts, cond=None, d=None):
    """trough -> over77, peak -> under23; cond(e) filters."""
    out = []
    for e in exts:
        if cond is not None and not cond(e):
            continue
        out.append((e['known'], 'over77' if e['kind'] == 'trough' else 'under23'))
    return out


def brief(res, base=None, tag=''):
    s = '%s pred %d corr %d prec %s | ev %d/%d (o77 %d/%d u23 %d/%d) lead med %s (all-corr %s)' % (
        tag, res['predictions'], res['correct'], res['precision'], res['events_predicted'], res['events'],
        res['ev_pred_by_kind']['over77'], res['ev_by_kind']['over77'], res['ev_pred_by_kind']['under23'],
        res['ev_by_kind']['under23'], None if res['median_lead_min'] is None else round(res['median_lead_min'], 1),
        None if res['median_lead_all_correct'] is None else round(res['median_lead_all_correct'], 1))
    s += ' turn %d/%d lead %s | ev clean %d, ev with a wrong pred %d' % (res['turn_events_predicted'], res['turn_events'],
         res['turn_median_lead_min'], res['events_clean'], res['events_with_wrong'])
    if base is not None:
        s += ' || base %d/%d=%s held %d/7' % (base['correct'], base['predictions'], base['precision'], held(res, base))
    return s


def pd_str(res):
    return ' '.join('%s:%d/%d' % (k[3:] if k.startswith('09') else k, *res['per_day'][k]) for k in DAYS)


def slim(res):
    return {k: res[k] for k in ('events', 'events_predicted', 'predictions', 'correct', 'median_lead_min',
                                'median_lead_all_correct', 'precision', 'per_day', 'by_kind', 'ev_pred_by_kind',
                                'ev_by_kind', 'turn_events', 'turn_events_predicted', 'turn_median_lead_min',
                                'events_clean', 'events_with_wrong')}


def append(entry):
    n = 0
    try:
        with open(LEDGER) as f:
            n = sum(1 for _ in f)
    except FileNotFoundError:
        pass
    entry = dict(entry); entry['n'] = n + 1
    order = ['n'] + [k for k in entry if k != 'n']
    with open(LEDGER, 'a') as f:
        f.write(json.dumps({k: entry[k] for k in order}) + '\n')
    return n + 1


def run2(build, label='', rule=None, quiet=False):
    """the HIS 1129 rules: events from D.events (50-crossed), base at ws60r's own level per kind."""
    out = {}
    for k in ('1min', '3min'):
        d = get(k, rule)
        preds, bpreds = build(d)
        r = score(d, preds); b = score(d, bpreds)
        lv, pdb, atl, bkl, mixed = base_at_level_kind(d, b, r)
        r['days_held'] = held_level(r, pdb)
        b['days_held'] = held(b, None)
        b['base_at_level'] = None if lv is None else round(lv, 4)
        b['base_at_level_per_day'] = {kk: (None if v is None else round(v, 4)) for kk, v in pdb.items()}
        b['at_level'] = atl; b['at_level_by_kind'] = bkl
        b['D_base_at_level_mixed_kinds'] = None if mixed is None else round(mixed, 4)
        out[k] = (r, b)
        if not quiet:
            print(k, brief(r, None, label), 'HELD', r['days_held'], '|| base at level', b['base_at_level'],
                  '(D mixed', b['D_base_at_level_mixed_kinds'], ') all-base', '%d/%d' % (b['correct'], b['predictions']))
            print('   day', pd_str(r))
    return out


def run(build, label=''):
    """build(d) -> (preds, base_preds). returns {'1min': (res, base), '3min': ...} and prints summaries."""
    out = {}
    for k in ('1min', '3min'):
        d = get(k, 'every-cross')
        preds, bpreds = build(d)
        r = score(d, preds); b = score(d, bpreds)
        r['days_held'] = held(r, None) if preds == bpreds else held(r, b); b['days_held'] = held(b, None)
        out[k] = (r, b)
        print(k, brief(r, b, label), 'HELD', r['days_held']); print('   day', pd_str(r)); print('   base', brief(b, None, ''), 'base-held', b['days_held']); print('   bday', pd_str(b))
    return out


# ---------------------------------------------------------------- sitting 2 helpers (50-crossed rules)
def last_ev_kind(d):
    """per row p: kind of the last ws60r-to-oob with event row <= p (known at that row), None before the first one."""
    out = np.array([None] * d['n'], dtype=object)
    er, ek = d['ev_row'], d['ev_kind']
    for j in range(len(er)):
        a = er[j]; b = er[j + 1] if j + 1 < len(er) else d['n']
        out[a:b] = ek[j]
    return out


def yes2(prec=None, lift=None, held=None, evp=None, lead=None, extra=None):
    """yes on BOTH tables (HIS 1129 rules): precision >= prec, precision - base_at_level >= lift, days held (vs base at
    level per day) >= held, events_predicted >= evp (of 17), median lead >= lead. extra(out) -> bool, ANDed."""
    def f(out):
        for k in ('1min', '3min'):
            r, b = out[k]
            if not r['predictions']:
                return False
            p = r['correct'] / r['predictions']
            if prec is not None and p < prec: return False
            if lift is not None and (b.get('base_at_level') is None or p - b['base_at_level'] < lift): return False
            if held is not None and r['days_held'] < held: return False
            if evp is not None and r['events_predicted'] < evp: return False
            if lead is not None and (r['median_lead_min'] is None or r['median_lead_min'] < lead): return False
        if extra is not None and not extra(out):
            return False
        return True
    return f


def short(out, show_wrong=True):
    for k in ('1min', '3min'):
        r, b = out[k]; d = get(k)
        print('%s %d/%d=%s | base at level %s (all-base %d/%d) | ev %d/%d (o77 %d/9 u23 %d/8) | lead %s | held %d | '
              'ev with wrong %d | turn %d/%d' % (k, r['correct'], r['predictions'], r['precision'], b['base_at_level'],
              b['correct'], b['predictions'], r['events_predicted'], r['events'], r['ev_pred_by_kind']['over77'],
              r['ev_pred_by_kind']['under23'], r['median_lead_min'], r['days_held'], r['events_with_wrong'],
              r['turn_events_predicted'], r['turn_events']))
        print('   day', pd_str(r), '| bday', ' '.join('%s' % (None if v is None else round(v, 2)) for v in b['base_at_level_per_day'].values()))
        miss = [d['ts_utc'][d['ev_row'][j]][5:16] + d['ev_kind'][j][:2] for j in range(len(d['ev_row']))
                if not any(ok and int(np.searchsorted(d['ev_row'], p, side='right')) == j for p, kk, ok in r['_rows'])]
        print('   missed events (%d):' % len(miss), miss)
        L = last_ev_kind(d); ag = [0, 0, 0, 0]   # agree with the event order, disagree, before the first event, correct where order is wrong
        for p, kk, ok in r['_rows']:
            if L[p] is None: ag[2] += 1; continue
            o = 'over77' if L[p] == 'under23' else 'under23'
            if o == kk: ag[0] += 1
            else:
                ag[1] += 1; ag[3] += int(ok)
        print('   vs the event order (idea 26): agree %d, disagree %d (of them correct %d), before the first event %d'
              % tuple(ag[:2] + [ag[3], ag[2]]))
        if show_wrong:
            W = [(d['ts_utc'][p][5:16], kk[:2]) for p, kk, ok in r['_rows'] if not ok]
            if W:
                print('   wrong (%d):' % len(W), W[:12], '...' if len(W) > 12 else '')


# ---------------------------------------------------------------- sitting 3 helpers
def leg_ok(d):
    """ok(p, kind, j): the 'leg' reading of a prediction (stated in each idea that uses it): correct when the next
    ws60r-to-oob after row p (index j) is the predicted kind AND ws60r does not cross 50 the other way (under 50 for an
    over77, over 50 for an under23) in rows (p, event row]. The prediction lasts until the next ws60r-to-oob or until that
    cross, whichever comes first."""
    w = d['ws60r']
    cu = np.where((w[:-1] <= 50) & (w[1:] > 50))[0] + 1
    cd = np.where((w[:-1] >= 50) & (w[1:] < 50))[0] + 1
    def ok(p, kind, j):
        if d['ev_kind'][j] != kind:
            return False
        e = d['ev_row'][j]
        c = cd if kind == 'over77' else cu
        k = np.searchsorted(c, p, side='right')
        return not (k < len(c) and c[k] <= e)
    return ok


def score_x(d, preds, ok_fn=None):
    """score() with a pluggable correctness rule ok_fn(p, kind, j); None = the standard rule (next event is the kind)."""
    if ok_fn is None:
        return score(d, preds)
    ev_row, ev_kind, ts = d['ev_row'], d['ev_kind'], d['ts_ms']
    # reuse score() for the bookkeeping by relabelling: a wrong-by-leg prediction is passed with the opposite kind
    res = dict(events=int(len(ev_row)), predictions=0, correct=0, per_day={k: [0, 0] for k in DAYS},
               by_kind={'over77': [0, 0], 'under23': [0, 0]})
    first_ok, leads_all, wrong_ev, rows_ok = {}, [], set(), []
    for p, kind in preds:
        if not d['in_window'][p]:
            continue
        j = int(np.searchsorted(ev_row, p, side='right'))
        if j >= len(ev_row):
            continue
        ok = bool(ok_fn(p, kind, j))
        rows_ok.append((int(p), kind, ok))
        res['predictions'] += 1; res['correct'] += int(ok)
        dd = d['date'][p]; res['per_day'][dd][1] += 1; res['per_day'][dd][0] += int(ok)
        res['by_kind'][kind][1] += 1; res['by_kind'][kind][0] += int(ok)
        if not ok:
            wrong_ev.add(j)
        else:
            lead = (ts[ev_row[j]] - ts[p]) / 60000.0; leads_all.append(lead)
            if j not in first_ok or lead > first_ok[j]:
                first_ok[j] = lead
    res['events_predicted'] = len(first_ok)
    res['events_clean'] = int(sum(1 for j in first_ok if j not in wrong_ev))
    res['events_with_wrong'] = len(wrong_ev)
    turn = np.array([j == 0 or ev_kind[j] != ev_kind[j - 1] for j in range(len(ev_kind))])
    res['turn_leads'] = sorted(round(first_ok[j], 1) for j in first_ok if turn[j])
    res['ev_pred_by_kind'] = {k: int(sum(1 for j in first_ok if ev_kind[j] == k)) for k in ('over77', 'under23')}
    res['ev_by_kind'] = {k: int((ev_kind == k).sum()) for k in ('over77', 'under23')}
    res['turn_events'] = int(turn.sum())
    res['turn_events_predicted'] = int(sum(1 for j in first_ok if turn[j]))
    tl = [first_ok[j] for j in first_ok if turn[j]]
    res['turn_median_lead_min'] = float(np.median(tl)) if tl else None
    L = sorted(first_ok.values())
    res['median_lead_min'] = float(np.median(L)) if L else None
    res['median_lead_all_correct'] = float(np.median(leads_all)) if leads_all else None
    res['precision'] = round(res['correct'] / res['predictions'], 4) if res['predictions'] else None
    res['_rows'] = rows_ok
    res['_first_ok'] = first_ok
    return res


def order_rate(d, res, ok_fn=None):
    """the event-order control (idea 26) scored at the idea's own prediction rows with the idea's own rule:
    (correct, rows with a last event)."""
    Lk = last_ev_kind(d); c = n = 0
    ev_row = d['ev_row']
    for p, kk, okk in res['_rows']:
        if Lk[p] is None:
            continue
        o = 'over77' if Lk[p] == 'under23' else 'under23'
        j = int(np.searchsorted(ev_row, p, side='right'))
        n += 1
        c += int(ok_fn(p, o, j) if ok_fn else d['ev_kind'][j] == o)
    return c, n


def run3(build, ok='next', quiet=True):
    """HIS 1129 rules (50-crossed events, base at ws60r's own level per kind). ok='next' (standard: next event is the
    kind) or 'leg' (leg_ok). build(d) -> (preds, base_preds)."""
    out = {}
    for k in ('1min', '3min'):
        d = get(k)
        f = None if ok == 'next' else leg_ok(d)
        preds, bpreds = build(d)
        r = score_x(d, preds, f); b = score_x(d, bpreds, f)
        lv, pdb, atl, bkl, mixed = base_at_level_kind(d, b, r)
        r['days_held'] = held_level(r, pdb)
        b['days_held'] = held(b, None)
        b['base_at_level'] = None if lv is None else round(lv, 4)
        b['base_at_level_per_day'] = {kk: (None if v is None else round(v, 4)) for kk, v in pdb.items()}
        b['at_level'] = atl; b['at_level_by_kind'] = bkl
        b['D_base_at_level_mixed_kinds'] = None if mixed is None else round(mixed, 4)
        oc, on = order_rate(d, r, f)
        r['order_control'] = [oc, on]
        out[k] = (r, b)
    return out


def per_event(out, k='1min'):
    """one line per event: ts, kind, earliest correct lead (min), correct / wrong predictions since the previous event."""
    r, b = out[k]; d = get(k); er = d['ev_row']
    cnt = {}
    for p, kk, ok in r['_rows']:
        j = int(np.searchsorted(er, p, side='right')); c = cnt.setdefault(j, [0, 0]); c[0 if ok else 1] += 1
    rows = []
    for j in range(len(er)):
        fo = r.get('_first_ok', {}).get(j)
        if fo is None:
            ok_rows = [p for p, kk, ok in r['_rows'] if ok and int(np.searchsorted(er, p, side='right')) == j]
            fo = (d['ts_ms'][er[j]] - d['ts_ms'][min(ok_rows)]) / 60000.0 if ok_rows else None
        rows.append((d['ts_utc'][er[j]], d['ev_kind'][j], fo, *cnt.get(j, [0, 0])))
    return rows


def post_seam_dir(d, line, tf_min, kmin=10):
    """HIS 1129 the seam jump: for each seam of the line's own TF (D.seam_in_row), the post-seam direction =
    line[seam row + kmin minutes] - line[seam row] (the seam row is the first row read after the seam, so the jump is in
    it; the direction is the move after the jump). Known at the row seam row + kmin minutes (on the 3min table: the last
    row at or before that). Returns an array per row: the latest KNOWN post-seam direction (float, nan before the first)."""
    sr = np.where(D.seam_in_row(d, tf_min))[0]
    k = int(kmin // d['step'])
    out = np.full(d['n'], np.nan); x = d[line]
    for i, s in enumerate(sr):
        kn = s + k
        if kn >= d['n']:
            break
        nxt = sr[i + 1] + k if i + 1 < len(sr) else d['n']
        out[kn:min(nxt, d['n'])] = x[kn] - x[s]
    return out
