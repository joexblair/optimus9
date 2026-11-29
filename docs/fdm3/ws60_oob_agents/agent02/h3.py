"""agent02 helper, sitting 3 (ledger 51-75). Reuses h2 (scoring, base at level, ledger) and adds:
  - the HIS 1129 seam jump (BRIEF READ FIRST item 4): per line TF seam windows and the post-seam direction;
  - extremum rules known at a seam window ('seam5' = direction over the 5-10 min after the seam, 'seamj' = direction
    from the first row after the seam to the last row inside 10 min);
  - a state builder that takes any extremum list, a generic combo fire, and one runner that prints a short summary.
READ ONLY on the data (the npz cache of data.py). Scoring is h2.score (see the h2 docstring)."""
import json
import sys

import numpy as np

import h2
D = h2.D

TF = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}
L5 = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
STD2 = ('on BOTH tables: precision >= base at ws60r level (same kind, h2.level_base) + 0.10, correct >= 8, '
        'days_held >= 5 of 7 (held = day precision > day base at level, or day precision 1.0)')
_SW = {}


# ------------------------------------------------------------------ seam windows
def seam_windows(d, tf, mode='seam5'):
    """one window per seam of TF tf_min (midnight grid, D.seam_in_row / D.minutes_since_seam):
    seam5: a = first row of the bar with minutes_since_seam >= 5, b = last row with minutes_since_seam <= 10
           (1min: hh:05 .. hh:09 for a seam at hh:00; 3min: hh:06 .. hh:09);
    seamj: a = the first row after the seam (the jump row), b = the last row with minutes_since_seam <= 10.
    returns list of (a, b); a window needs a < b (two rows) to give a direction."""
    key = (d['k'], tf, mode)
    if key in _SW:
        return _SW[key]
    s = D.seam_in_row(d, tf)
    m = D.minutes_since_seam(d, tf)
    bar = np.cumsum(s)
    out = []
    starts = np.flatnonzero(s)
    for j, st in enumerate(starts):
        en = starts[j + 1] if j + 1 < len(starts) else len(s)
        rows = np.arange(st, en)
        if mode == 'seam5':
            w = rows[(m[rows] >= 5) & (m[rows] <= 10)]
        else:
            w = rows[m[rows] <= 10]
        if len(w) >= 2:
            out.append((int(w[0]), int(w[-1])))
    _SW[key] = out
    return out


def seam_dir(d, line, tf=None, mode='seam5'):
    """per row: the last known post-seam direction of `line` on its own TF seams: +1 up, -1 down, 0 none/flat, and
    the row it became known (b of the window). causal: known at b, uses rows a..b."""
    tf = tf or TF[line]
    x = d[line]
    n = len(x)
    dr = np.zeros(n, int); kr = np.full(n, -1)
    W = seam_windows(d, tf, mode)
    for j, (a, b) in enumerate(W):
        e = W[j + 1][1] if j + 1 < len(W) else n
        v = np.sign(x[b] - x[a])
        dr[b:e] = int(v); kr[b:e] = b
    return dr, kr


def extremums_seam(d, line, mode='seam5', tf=None):
    """after the cross under 50 (over 50), the trough (peak) is KNOWN at the end row b of the first seam window of the
    line's own TF inside the segment whose post-seam direction is up (down), with a < b both inside the segment;
    trough = the running min of the line from the segment start to b (peak: running max). If no such window, it is
    known at the cross back over 50 (under 50) with the segment min (max). one extremum per 50-segment."""
    tf = tf or TF[line]
    x = d[line]
    n = len(x)
    W = seam_windows(d, tf, mode)
    Wa = np.array([w[0] for w in W]); Wb = np.array([w[1] for w in W])
    out = []
    for a, b, sd in h2.segments(x):
        kind = 'trough' if sd < 0 else 'peak'
        j0 = int(np.searchsorted(Wa, a, side='left'))
        ki = None
        for j in range(j0, len(W)):
            wa, wb = W[j]
            if wb >= b:
                break
            if (x[wb] > x[wa]) if sd < 0 else (x[wb] < x[wa]):
                ki = wb
                break
        if ki is None:
            if b >= n:
                continue
            ki = b
            seg = x[a:b]
        else:
            seg = x[a:ki + 1]
        jj = a + (int(np.argmin(seg)) if sd < 0 else int(np.argmax(seg)))
        out.append({'kind': kind, 'xi': jj, 'val': float(x[jj]), 'ki': ki, 'seg': (a, b)})
    return out


def state_ex(d, ex):
    """h2.state from a given extremum list (sorted by known row)."""
    ex = sorted(ex, key=lambda e: e['ki'])
    n = len(d['ws60r'])
    kind = np.zeros(n, int); val = np.full(n, np.nan); xi = np.full(n, -1); ki = np.full(n, -1)
    new = np.zeros(n, bool); pv = np.full(n, np.nan); pv_opp = np.full(n, np.nan)
    lastv = {'trough': np.nan, 'peak': np.nan}
    for j, e in enumerate(ex):
        a = e['ki']
        b = ex[j + 1]['ki'] if j + 1 < len(ex) else n
        kind[a:b] = -1 if e['kind'] == 'trough' else 1
        val[a:b] = e['val']; xi[a:b] = e['xi']; ki[a:b] = a
        pv[a:b] = lastv[e['kind']]
        pv_opp[a:b] = lastv['peak' if e['kind'] == 'trough' else 'trough']
        lastv[e['kind']] = e['val']
        new[a] = True
    return {'kind': kind, 'val': val, 'xi': xi, 'ki': ki, 'new': new, 'prev_val': pv, 'opp_val': pv_opp, 'ex': ex}


def extremums_kindmix(d, line, trough_rule, peak_rule):
    """troughs from one rule, peaks from another (rules as get_state); one per 50-segment."""
    def ex_of(rule):
        if rule == 'held2h':
            return extremums_held(d, line)
        if rule in ('seam5', 'seamj'):
            return extremums_seam(d, line, rule)
        return h2.extremums(d, line, rule)
    t = [e for e in ex_of(trough_rule) if e['kind'] == 'trough']
    p = [e for e in ex_of(peak_rule) if e['kind'] == 'peak']
    return sorted(t + p, key=lambda e: e['ki'])


def extremums_held(d, line, hold_rows=None):
    """'held2h': after the cross under 50, the trough is the running min since the cross; it is KNOWN at the first row
    where that min has held for the 2 hour lookback (row - min row >= 2 h, no lower value since), inside the segment;
    else at the cross back over 50 (seg). peak mirrored. one per 50-segment."""
    x = d[line]
    n = len(x)
    H = hold_rows or h2.LB[d['k']]
    out = []
    for a, b, sd in h2.segments(x):
        kind = 'trough' if sd < 0 else 'peak'
        m, mi, ki = x[a], a, None
        for i in range(a, min(b, n)):
            if (x[i] < m) if sd < 0 else (x[i] > m):
                m, mi = x[i], i
            if i - mi >= H:
                ki = i
                break
        if ki is None:
            if b >= n:
                continue
            ki = b
        out.append({'kind': kind, 'xi': mi, 'val': float(m), 'ki': ki, 'seg': (a, b)})
    return out


def get_state(d, line, rule='seg', k=None):
    if rule == 'held2h':
        return state_ex(d, extremums_held(d, line))
    if isinstance(rule, tuple):
        return state_ex(d, extremums_kindmix(d, line, *rule))
    if rule in ('seam5', 'seamj'):
        return state_ex(d, extremums_seam(d, line, rule))
    return h2.state(d, line, rule, k)


# ------------------------------------------------------------------ ws60r reads (causal)
def lb_max(x, lb):
    return np.array([x[max(0, i - lb):i + 1].max() for i in range(len(x))])


def lb_min(x, lb):
    return np.array([x[max(0, i - lb):i + 1].min() for i in range(len(x))])


def armed(d):
    """entry 47: over77 armed = ws60r under 50 at some row since its last cross over 77; under23 armed = ws60r over 50
    since its last cross under 23 (True before any cross on the loaded rows). causal."""
    w = d['ws60r']
    n = len(w)
    a77 = np.zeros(n, bool); a23 = np.zeros(n, bool)
    s77, s23 = True, True
    for i in range(n):
        if i and w[i - 1] <= 77 < w[i]:
            s77 = False
        if i and w[i - 1] >= 23 > w[i]:
            s23 = False
        if w[i] < 50:
            s77 = True
        if w[i] > 50:
            s23 = True
        a77[i] = s77; a23[i] = s23
    return a77, a23


def side_t(d, S):
    return d['ws60r'] < 50


def side_p(d, S):
    return d['ws60r'] > 50


def h2read_p(d, S):
    """entry 40 under23 side: ws60r > 50 AND ws60r max over the 2 hour lookback > 77."""
    return (d['ws60r'] > 50) & (lb_max(d['ws60r'], h2.LB[d['k']]) > 77)


# ------------------------------------------------------------------ builders
def combo(lines, rules=None, tcond=None, pcond=None, fire_on=None, base_lines=None):
    """fires on a row where any line in fire_on (default: lines) has a NEW known extremum and every line's last known
    extremum is a trough (-> over77) / a peak (-> under23), AND tcond / pcond. rules = {line: (rule, k)} (default seg).
    base = every new extremum of every line in base_lines (default: lines), its own kind."""
    rules = rules or {}

    def make(d):
        S = {L: get_state(d, L, *rules.get(L, ('seg', None))) for L in set(lines) | set(base_lines or [])}
        new = np.zeros(len(d['ws60r']), bool)
        for L in (fire_on or lines):
            new |= S[L]['new']
        tm = np.all([S[L]['kind'] == -1 for L in lines], axis=0)
        pm = np.all([S[L]['kind'] == 1 for L in lines], axis=0)
        if tcond is not None:
            tm = tm & tcond(d, S)
        if pcond is not None:
            pm = pm & pcond(d, S)
        base = []
        for L in (base_lines or lines):
            base += h2.ext_preds(S[L]['ex'])
        return h2.fire(d, tm, pm, new), base
    return make


# ------------------------------------------------------------------ runner
def short(tag, r, b):
    lv = b['level_precision']
    return ('%s P %4d C %4d prec %5s | base lvl %5s | ev %2d/17 lead %6s | stable %6s | held %d | unres %d' % (
        tag, r['predictions'], r['correct'], r['precision'], None if lv is None else round(lv, 3),
        r['events_predicted'], r['median_lead_min'], r['stable_median_lead_min'], h2.held(r, b, r['_d']), r['unres']))


def kinds(r):
    t = {}
    for T, ok, k in r['rows_ok']:
        v = t.setdefault(k, [0, 0]); v[0] += ok; v[1] += 1
    return ' '.join('%s %d/%d' % (k, *t[k]) for k in sorted(t))


def run(n, spec, script, argv):
    """argv: [] -> print only; ['bank', learned] -> append to the ledger (once per n)."""
    entry, res, bases = h2.run_idea(n, spec['idea'], spec['lines'], spec['extremum_rule'], spec['condition'],
                                    spec['yes_if'], spec['make'], spec['yes_fn'], script, show=False)
    for k in ('1min', '3min'):
        gs = gap_share(h2.load(k), [(T, kk) for T, ok, kk in res[k]['rows_ok']])
        res[k]['gap_share'] = gs
        print(short(k[:2], res[k], bases[k]), '|', kinds(res[k]), '| stable/gap %s n%d' % gs)
        print('     days', h2.perday(res[k]))
    print('RESULT', entry['result'])
    done = {json.loads(l)['n'] for l in open(h2.DIR + 'ledger.jsonl')}
    if argv and argv[0] == 'bank':
        if n in done:
            print('already in ledger, not appended')
        else:
            entry['learned'] = argv[1] if len(argv) > 1 else ''
            for k in ('1min', '3min'):
                entry[k]['stable_over_gap_median'] = res[k]['gap_share'][0]
            h2.ledger_append(entry)
            print('appended', n, '-> ledger lines', h2.ledger_n())
    return entry, res, bases


def yes_and(extra):
    return lambda r, b: h2.std_yes(r, b) and extra(r, b)


def both(r, f):
    return all(f(r[k]) for k in ('1min', '3min'))


def by_kind(make_over77, make_under23, base_from='under23'):
    """over77 fires from one make, under23 fires from another; base from the make named in base_from (or 'both')."""
    def make(d):
        p1, b1 = make_over77(d)
        p2, b2 = make_under23(d)
        p = sorted([x for x in p1 if x[1] == 'over77'] + [x for x in p2 if x[1] == 'under23'])
        if base_from == 'both':
            b = [x for x in b1 if x[1] == 'over77'] + [x for x in b2 if x[1] == 'under23']
        else:
            b = b2 if base_from == 'under23' else b1
        return p, b
    return make


def gap_share(d, preds):
    """per event: stable lead (h2.score rule) / the gap from the previous event (the window start for the first);
    returns the median share over events with a stable lead, and the count."""
    ev = d['ev']
    evi = np.array([e['i'] for e in ev])
    w0 = int(np.flatnonzero(d['in_window'])[0])
    prev = np.r_[w0, evi[:-1]]
    byj = {}
    for T, kind in sorted(preds):
        if not d['in_window'][T]:
            continue
        j = int(np.searchsorted(evi, T, side='right'))
        if j < len(ev):
            byj.setdefault(j, []).append((T, kind))
    sh = []
    for j, lst in byj.items():
        t0 = None
        for T, kind in lst:
            if kind == ev[j]['kind']:
                if t0 is None:
                    t0 = T
            else:
                t0 = None
        if t0 is not None:
            sh.append((evi[j] - t0) / (evi[j] - prev[j]))
    return (round(float(np.median(sh)), 3) if sh else None), len(sh)


def union(*makes, base_idx=0):
    """every fire of every make (a row may carry both kinds only if the makes disagree); base from makes[base_idx]."""
    def make(d):
        out, base = set(), None
        for i, m in enumerate(makes):
            p, b = m(d)
            out |= set(p)
            if i == base_idx:
                base = b
        return sorted(out), base
    return make
