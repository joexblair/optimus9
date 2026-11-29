"""agent05 ideas, sitting 4 (ledger entries 76-100), on the HIS 1129 rules: 50-crossed events (17 per table) and the base
rate at ws60r's level (see h5n.py). `python3 ideas4.py N` runs idea N on both tables and writes pending_N.json;
`python3 ideas4.py N --learned "..."` appends that pending entry to ledger.jsonl.
Every idea's yes_if text and its yes() check are written here BEFORE the idea is run.
Extra field per table: first_in_gap = [correct, gaps] (as in ideas3.py)."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5  # noqa: E402
import h5n  # noqa: E402
import ideas3 as I3  # noqa: E402

SCRIPT = 'agent05/ideas4.py'
IDEAS = {}
ex, last_ext, last_deep, union = I3.ex, I3.last_ext, I3.last_deep, I3.union
same, deep, latest, P, B = I3.same, I3.deep, I3.latest, I3.P, I3.B
age_ok, i55_list, i10_list, POOL4 = I3.age_ok, I3.i55_list, I3.i10_list, I3.POOL4
first_in_gap, evdiag, ok_vs = I3.first_in_gap, I3.evdiag, I3.ok_vs
yes_std, STD_YES = h5n.yes_std, h5n.STD_YES
CLOSE50 = ('close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that row; one '
           'per stretch, deduped by row)')


def idea(n, **kw):
    def deco(fn):
        kw['preds'] = fn
        IDEAS[n] = kw
        return fn
    return deco


def both(o, key, val):
    return all(ok_vs(o, w, key, val) for w in ('1min', '3min'))


_LD = {}


def latest_deep_state(d, line='ws30r', thr=30.0, rule='close50', D=None, m=None):
    """per row: index into ex(d, line) of the latest extremum known at or before the row that is deep (trough <= thr /
    peak >= 100 - thr); shallower extrema are skipped. -1 none."""
    key = (d['which'], line, thr, rule, D, m)
    if key not in _LD:
        exs = ex(d, line, rule, D, m)
        n = len(d['ws60r'])
        st = np.full(n, -1, int)
        j, pi = -1, 0
        for t in range(n):
            while pi < len(exs) and exs[pi]['k'] <= t:
                if deep(exs[pi], thr):
                    j = pi
                pi += 1
            st[t] = j
        _LD[key] = (exs, st)
    return _LD[key]


def latest_deep(d, k, line='ws30r', thr=30.0, rule='close50', D=None, m=None):
    exs, st = latest_deep_state(d, line, thr, rule, D, m)
    j = st[k]
    return exs[j] if j >= 0 else None


def ld_list(d, thr=30.0, max_min=120.0, pool=POOL4, line='ws30r'):
    """trigger extrema whose latest DEEP `line` extremum (shallower ones skipped) is the same kind and was known at most
    max_min before the trigger's known row"""
    out = []
    for t in pool:
        for r in ex(d, t):
            q = latest_deep(d, r['k'], line, thr)
            if same(r, q) and (max_min is None or (r['k'] - q['k']) * d['step'] <= max_min):
                out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 76
@idea(76, idea='idea 55 with the shallow ws30r extrema skipped: the latest DEEP ws30r extremum (trough <= 30 / peak >= 70; '
               'shallower ws30r extrema, e.g. the 47-53 ones near 50, are not counted as "latest") is the same kind as the '
               'trigger and was known at most 120 min before it', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule=CLOSE50,
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; of the ws30r extrema known at or before k, the latest '
                'one that is deep (trough <= 30 or peak >= 70) is a trough and was known at most 120 min before k -> '
                'over77; peaks mirrored -> under23; each is its own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 15 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 15),
      base=B(*POOL4))
def i76(d):
    return P(ld_list(d))


def rise_list(d, thr=30.0, max_min=120.0, pool=POOL4, D=10.0, line='ws30r'):
    """trigger (close50) extrema whose latest `line` extremum, found by the rise rule (known at the first row of its
    stretch where the line is D points off its 2 h min / max), is the same kind, deep, and known at most max_min before"""
    out = []
    for t in pool:
        for r in ex(d, t):
            q, _ = latest(d, line, r['k'], rule='rise', D=D)
            if same(r, q) and deep(q, thr) and (r['k'] - q['k']) * d['step'] <= max_min:
                out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 77
@idea(77, idea='idea 55 with the ws30r extremum known earlier: the ws30r trough is known at the first row of its below-50 '
               'stretch where ws30r is 10 points above its 2 h min (rise D=10), not at the cross back over 50',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='triggers: close50 (2 h lookback min/max ending at the cross back over / under 50, known at that row). '
                    'ws30r: rise D=10: in a below-50 stretch, known at the first row where ws30r - min(ws30r over the 2 h '
                    'lookback) >= 10 (the stretch end if none); its value is that 2 h min; peaks mirrored; one per stretch',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r rise-D10 extremum q known at or before '
                'k is a trough <= 30 and (k - q.k) <= 120 min -> over77; peaks mirrored (q >= 70) -> under23; each is its '
                'own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 14 and median_lead_min > idea 55 (330 / 330) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 14) and
      all(o[w]['res']['median_lead_min'] > 330 for w in ('1min', '3min')),
      base=B(*POOL4))
def i77(d):
    return P(rise_list(d))

LINES5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')


def deep_vote(d, r, thr=30.0, lines=LINES5):
    """how many of `lines` have their latest extremum known at or before r's known row the same kind as r and deep"""
    c = 0
    for ln in lines:
        q = r if ln == r['line'] else latest(d, ln, r['k'])[0]
        if same(r, q) and deep(q, thr):
            c += 1
    return c


# ---------------------------------------------------------------------------------------------------------------- 78
@idea(78, idea='the depth of multiple lines\' last extremum as a count, with no line singled out: a trigger extremum '
               '(ws3r, ws5r, ws10r or ws15r) predicts when at least 3 of the 5 lines (the trigger itself included) have '
               'their latest extremum the same kind and deep (trough <= 30 / peak >= 70)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; count the lines of ws3r, ws5r, ws10r, ws15r, ws30r whose '
                'latest extremum known at or before k is a trough <= 30 (the trigger counts for its own line); count >= 3 '
                '-> over77; peaks mirrored (>= 70) -> under23; no x-axis distance; each is its own prediction; lasts until '
                'the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 14),
      base=B(*POOL4))
def i78(d):
    return P([r for t in POOL4 for r in ex(d, t) if deep_vote(d, r) >= 3])

def seam_agrees(d, r, line, tf, upto=10.0):
    """HIS seam jump: the direction of `line` from its latest `tf` seam row s to the row e read <= upto min after the seam
    (that window closed at or before r's known row) agrees with r: up for a trough, down for a peak"""
    dv = I3.last_post_seam(d, line, tf, r['k'], upto)
    return dv is not None and ((r['kind'] == 'trough' and dv > 0) or (r['kind'] == 'peak' and dv < 0))


# ---------------------------------------------------------------------------------------------------------------- 79
@idea(79, idea='HIS seam jump on a middle line, on idea 55: a ws3r or ws5r trigger counts only when ws15r\'s direction over '
               'the first 10 min after its latest ws15 seam (closed at or before the known row) agrees with the trigger '
               '(up for a trough, down for a peak); ws10r and ws15r triggers as in idea 55',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='idea 55 (trigger trough known at k, latest ws30r extremum q a trough <= 30 known at most 120 min before k); '
                'for a ws3r or ws5r trigger also ws15r[e] - ws15r[s] > 0, where s = the latest row holding a ws15 seam whose '
                'first 10 min closed at or before k and e = its last row read <= 10 min after that seam (hh:00/15/30/45 -> '
                'hh:09/24/39/54) -> over77; peaks mirrored (< 0) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.93 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.93) and both(o, 'events_predicted', 14),
      base=B(*POOL4))
def i79(d):
    return P([r for r in i55_list(d) if r['line'] in ('ws10r', 'ws15r') or seam_agrees(d, r, 'ws15r', 15)])

# ---------------------------------------------------------------------------------------------------------------- 80
@idea(80, idea='the two-line combo ws15r + ws30r: a ws15r extremum when the latest ws30r extremum is the same kind, trough <= '
               '30 / peak >= 70, and was known at most 120 min before (idea 55 on the ws15r trigger alone)',
      lines=['ws15r', 'ws30r'], extremum_rule='close50 on ws15r and ws30r (2 h lookback min/max ending at the cross back over '
                                              '/ under 50, known at that row; one per stretch, deduped by row)',
      condition='a ws15r trough known at k; the latest ws30r extremum q known at or before k is a trough <= 30 and (k - q.k) '
                '<= 120 min -> over77; peaks mirrored (q >= 70) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90),
      base=B('ws15r'))
def i80(d):
    return P(i55_list(d, pool=('ws15r',)))

# ---------------------------------------------------------------------------------------------------------------- 81
@idea(81, idea='the two-line combo ws3r + ws30r: a ws3r extremum when the latest ws30r extremum is the same kind, trough <= '
               '30 / peak >= 70, and was known at most 120 min before (idea 55 on the ws3r trigger alone)',
      lines=['ws3r', 'ws30r'], extremum_rule='close50 on ws3r and ws30r (2 h lookback min/max ending at the cross back over '
                                             '/ under 50, known at that row; one per stretch, deduped by row)',
      condition='a ws3r trough known at k; the latest ws30r extremum q known at or before k is a trough <= 30 and (k - q.k) '
                '<= 120 min -> over77; peaks mirrored (q >= 70) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 12),
      base=B('ws3r'))
def i81(d):
    return P(i55_list(d, pool=('ws3r',)))

_SX = {}


def seam_extrema(d, line='ws30r', tf=30, thr=30.0, upto=10.0):
    """HIS seam jump as the known row: for each close50 stretch of `line`, the extremum is known at the end row e of the
    FIRST `tf` seam window inside the stretch (s = a row holding a `tf` seam, e = its last row read <= upto min after the
    seam) where: the 2 h min (trough) / max (peak) at e is deep (<= thr / >= 100 - thr), the line's direction s -> e agrees
    (up for a trough, down for a peak), and no new 2 h min / max is made inside [s, e]. If no window qualifies, it is
    known at the close50 row. Value = the 2 h min / max at the known row. Deduped by row like close50."""
    key = (d['which'], line, tf, thr, upto)
    if key in _SX:
        return _SX[key]
    x, L = d[line], d['L']
    sr, ms = I3.seam_rows(d, tf)
    n = len(x)
    out = []
    for side, kind in (('lo', 'trough'), ('hi', 'peak')):
        last_pos = -1
        for s0, e0 in h5.stretches(x, side):
            k = None
            for s_ in range(s0, e0):
                if not sr[s_]:
                    continue
                e = s_
                while e + 1 < e0 and not sr[e + 1] and ms[e + 1] <= upto:
                    e += 1
                if e == s_ or e >= e0:
                    continue
                a = max(0, e - L)
                seg = x[a:e + 1]
                p = a + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
                v = x[p]
                dv = x[e] - x[s_]
                okd = (v <= thr and dv > 0 and p < s_) if kind == 'trough' else (v >= 100 - thr and dv < 0 and p < s_)
                if okd:
                    k = e
                    break
            if k is None:
                if e0 >= n:
                    continue
                k = e0
            a = max(0, k - L)
            seg = x[a:k + 1]
            p = a + int(np.argmin(seg) if kind == 'trough' else np.argmax(seg))
            if p == last_pos:
                continue
            last_pos = p
            out.append({'kind': kind, 'k': int(k), 'pos': int(p), 'val': float(x[p]), 's': int(s0), 'e': int(e0),
                        'line': line})
    out.sort(key=lambda r: r['k'])
    _SX[key] = out
    return out


def latest_of(exs, k):
    j = -1
    for i, q in enumerate(exs):
        if q['k'] <= k:
            j = i
        else:
            break
    return exs[j] if j >= 0 else None


# ---------------------------------------------------------------------------------------------------------------- 82
@idea(82, idea='HIS seam jump as the known row of the ws30r extremum, on idea 55: the ws30r trough is known at the end of the '
               'first 10 min window after a ws30 seam inside its below-50 stretch where the 2 h min is <= 30, ws30r rises '
               'over that window and makes no new low in it (else at the cross back over 50)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='triggers: close50. ws30r: in each below-50 stretch, s = a row holding a ws30 seam, e = its last row '
                    'read <= 10 min after the seam (hh:09 / hh:39); known at the first such e where the 2 h min at e <= 30, '
                    'that min sits before s, and ws30r[e] > ws30r[s]; if none, known at the cross back over 50; value = the '
                    '2 h min at the known row; peaks mirrored (>= 70, falling); one per stretch, deduped by row',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q (seam-known) known at or '
                'before k is a trough <= 30 and (k - q.k) <= 120 min -> over77; peaks mirrored -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 14 and median_lead_min > idea 55 (330 / 330) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 14) and
      all(o[w]['res']['median_lead_min'] > 330 for w in ('1min', '3min')),
      base=B(*POOL4))
def i82(d):
    sx = seam_extrema(d)
    out = []
    for t in POOL4:
        for r in ex(d, t):
            q = latest_of(sx, r['k'])
            if same(r, q) and deep(q, 30.0) and (r['k'] - q['k']) * d['step'] <= 120:
                out.append(r)
    return P(out)

def first_after_event(d, preds):
    """keep only the first prediction made after the latest ws60r-to-oob (or after the window opens): uses the ROW of the
    last event (known at that row), never its kind"""
    prv, w0 = d['prv'], d['w0']
    seen, out = set(), []
    for k, kind in sorted(preds):
        if k < w0:
            continue
        g = int(prv[k])                     # the last event at or before row k (-1 = none since the window opened)
        if g in seen:
            continue
        seen.add(g)
        out.append((k, kind))
    return out


# ---------------------------------------------------------------------------------------------------------------- 83
@idea(83, idea='the first prediction after each ws60r-to-oob, on idea 82 (ws30r extremum seam-known): after a ws60r-to-oob '
               '(its row only, not its kind) only the first idea 82 prediction is made; the later ones in the same gap are '
               'not made (first_in_gap of idea 82 had printed 14/15 and 13/15 before this yes_if was set)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='as idea 82: triggers close50; ws30r seam-known (the first ws30 seam window in the stretch where the 2 h '
                    'min <= 30 sits before the seam and ws30r rises over the first 10 min; else the cross back over 50)',
      condition='idea 82\'s prediction rule; of its predictions made after the latest ws60r-to-oob row (or after the window '
                'opens, 2026-09-28 00:00:00), only the first is made; it lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 13 and median_lead_min > 400 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 13) and
      all(o[w]['res']['median_lead_min'] > 400 for w in ('1min', '3min')),
      base=B(*POOL4))
def i83(d):
    return first_after_event(d, i82(d))

# ---------------------------------------------------------------------------------------------------------------- 84
@idea(84, idea='ws30r alone, the first extremum after each ws60r-to-oob: after a ws60r-to-oob (its row only, not its kind), the '
               'first ws30r extremum known names the next event (trough -> over77, peak -> under23), any depth (the '
               'idea 83 check had printed 15/16 on both tables before this yes_if was set)', lines=['ws30r'],
      extremum_rule='close50 on ws30r (2 h lookback min/max ending at the cross back over / under 50, known at that row; one '
                    'per stretch, deduped by row)',
      condition='the first ws30r extremum known after the latest ws60r-to-oob row (or after the window opens) -> trough: '
                'over77, peak: under23; later ws30r extrema in the same gap are not used; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > 400 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      all(o[w]['res']['median_lead_min'] > 400 for w in ('1min', '3min')),
      base=B('ws30r'))
def i84(d):
    return first_after_event(d, B('ws30r')(d))

# ---------------------------------------------------------------------------------------------------------------- 85
@idea(85, idea='ws15r alone, the first extremum after each ws60r-to-oob: idea 84 on ws15r (does a faster line\'s first '
               'extremum after the event name the next one, earlier than ws30r\'s?)', lines=['ws15r'],
      extremum_rule='close50 on ws15r (2 h lookback min/max ending at the cross back over / under 50, known at that row; one '
                    'per stretch, deduped by row)',
      condition='the first ws15r extremum known after the latest ws60r-to-oob row (or after the window opens) -> trough: '
                'over77, peak: under23; later ws15r extrema in the same gap are not used; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B('ws15r'))
def i85(d):
    return first_after_event(d, B('ws15r')(d))

def nth_after_event(d, preds, nth=2):
    """keep only the nth prediction made after the latest ws60r-to-oob row (or after the window opens); event row only"""
    prv, w0 = d['prv'], d['w0']
    cnt, out = {}, []
    for k, kind in sorted(preds):
        if k < w0:
            continue
        g = int(prv[k])
        cnt[g] = cnt.get(g, 0) + 1
        if cnt[g] == nth:
            out.append((k, kind))
    return out


# ---------------------------------------------------------------------------------------------------------------- 86
@idea(86, idea='ws15r alone, the SECOND extremum after each ws60r-to-oob (idea 85 showed the first one is mostly the kind the '
               'event just made): the 2nd ws15r extremum known after the event names the next one', lines=['ws15r'],
      extremum_rule='close50 on ws15r (2 h lookback min/max ending at the cross back over / under 50, known at that row; one '
                    'per stretch, deduped by row)',
      condition='the 2nd ws15r extremum known after the latest ws60r-to-oob row (or after the window opens) -> trough: '
                'over77, peak: under23; the others in the same gap are not used; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 13 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 13) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B('ws15r'))
def i86(d):
    return nth_after_event(d, B('ws15r')(d), 2)

# ---------------------------------------------------------------------------------------------------------------- 87
@idea(87, idea='idea 84 with the ws30r extremum known earlier: the first ws30r extremum after each ws60r-to-oob, found by the '
               'rise rule (known at the first row of its stretch where ws30r is 10 points off its 2 h min / max)',
      lines=['ws30r'],
      extremum_rule='rise D=10 on ws30r: in a below-50 stretch the trough is known at the first row where ws30r - min(ws30r '
                    'over the 2 h lookback) >= 10 (the stretch end if none), value = that 2 h min; peaks mirrored (max - '
                    'ws30r >= 10 in an above-50 stretch); one per stretch, deduped by row',
      condition='the first ws30r rise-D10 extremum known after the latest ws60r-to-oob row (or after the window opens) -> '
                'trough: over77, peak: under23; later ones in the same gap are not used; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=lambda d: h5.to_preds(ex(d, 'ws30r', 'rise', D=10.0)))
def i87(d):
    return first_after_event(d, h5.to_preds(ex(d, 'ws30r', 'rise', D=10.0)))

def against_side(d, r, line='ws30r'):
    """r is a peak while `line` is above 50 at r's known row, or a trough while `line` is below 50"""
    v = d[line][r['k']]
    return (r['kind'] == 'peak' and v > 50) or (r['kind'] == 'trough' and v < 50)


# ---------------------------------------------------------------------------------------------------------------- 88
@idea(88, idea='a faster line turns while ws30r is still on its side: after each ws60r-to-oob, the first ws3r, ws5r, ws10r or '
               'ws15r extremum that is a peak while ws30r > 50 (a trough while ws30r < 50) at its known row names the next '
               'event (an earlier read than idea 84\'s ws30r cross back over / under 50)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='of the ws3r, ws5r, ws10r and ws15r extrema known after the latest ws60r-to-oob row (or after the window '
                'opens), the first one that is a peak with ws30r > 50 at its known row -> under23, or a trough with ws30r < '
                '50 -> over77; later ones in the same gap are not used; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B(*POOL4))
def i88(d):
    return first_after_event(d, P([r for t in POOL4 for r in ex(d, t) if against_side(d, r)]))

# ---------------------------------------------------------------------------------------------------------------- 89
@idea(89, idea='idea 88 without the event row (lines only): a ws3r, ws5r, ws10r or ws15r peak while ws30r is still above 50 '
               'and ws30r\'s latest extremum is a deep trough (<= 30) known MORE than 120 min (the brief\'s 2 h lookback) '
               'before: the faster line turned against ws30r late in ws30r\'s swing',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='a peak of ws3r, ws5r, ws10r or ws15r known at k; ws30r > 50 at k; the latest ws30r extremum q known at or '
                'before k is a trough <= 30 with (k - q.k) > 120 min -> under23; troughs mirrored (ws30r < 50, q a peak >= '
                '70) -> over77; each is its own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.80 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.80) and both(o, 'events_predicted', 12),
      base=B(*POOL4))
def i89(d):
    out = []
    for t in POOL4:
        for r in ex(d, t):
            q, _ = latest(d, 'ws30r', r['k'])
            if q is None or q['kind'] == r['kind'] or not deep(q, 30.0) or not against_side(d, r):
                continue
            if (r['k'] - q['k']) * d['step'] > 120:
                out.append(r)
    return P(out)

# ---------------------------------------------------------------------------------------------------------------- 90
@idea(90, idea='idea 88 with the depth of ws30r\'s last extremum: after each ws60r-to-oob, the first ws3r/ws5r/ws10r/ws15r '
               'extremum that turns against ws30r\'s side AND whose latest ws30r extremum is the opposite kind and deep '
               '(a trigger peak needs ws30r > 50 and the latest ws30r extremum a trough <= 30)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='of the ws3r, ws5r, ws10r and ws15r extrema known after the latest ws60r-to-oob row (or after the window '
                'opens), the first that is a peak with ws30r > 50 at its known row and the latest ws30r extremum a trough '
                '<= 30 -> under23, or a trough with ws30r < 50 and the latest ws30r extremum a peak >= 70 -> over77; later '
                'ones in the same gap are not used; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 14 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 14) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B(*POOL4))
def i90(d):
    out = []
    for t in POOL4:
        for r in ex(d, t):
            q, _ = latest(d, 'ws30r', r['k'])
            if q is not None and q['kind'] != r['kind'] and deep(q, 30.0) and against_side(d, r):
                out.append(r)
    return first_after_event(d, P(out))

def two_lines_after_event(d, rs, need=2):
    """after each ws60r-to-oob (event row only), the first row where `need` different lines have each made a same-kind
    extremum (from rs) known since the event; the prediction is that kind, made at that row"""
    prv, w0 = d['prv'], d['w0']
    seen, out, got = set(), [], {}
    for r in sorted(rs, key=lambda r: r['k']):
        if r['k'] < w0:
            continue
        g = int(prv[r['k']])
        if g in seen:
            continue
        s = got.setdefault((g, r['kind']), set())
        s.add(r['line'])
        if len(s) >= need:
            seen.add(g)
            out.append((r['k'], 'over77' if r['kind'] == 'trough' else 'under23'))
    return out


# ---------------------------------------------------------------------------------------------------------------- 91
@idea(91, idea='idea 88 confirmed by a second line: after each ws60r-to-oob, the prediction is made at the first row where TWO '
               'different lines of ws3r, ws5r, ws10r, ws15r have each made an extremum of the same kind that turns against '
               'ws30r\'s side (peaks with ws30r > 50 / troughs with ws30r < 50) since the event',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='of the ws3r, ws5r, ws10r, ws15r extrema known after the latest ws60r-to-oob row (or after the window opens) '
                'that are peaks with ws30r > 50 (troughs with ws30r < 50) at their known row: at the first row where two '
                'different lines have one each of the same kind -> peaks: under23, troughs: over77; one prediction per gap; '
                'lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B(*POOL4))
def i91(d):
    return two_lines_after_event(d, [r for t in POOL4 for r in ex(d, t) if against_side(d, r)])

def seam_after_event(d, line='ws30r', tf=30, upto=10.0, nth=1):
    """HIS seam jump right after each ws60r-to-oob (event row only): s = the nth row after the event holding a `tf` seam,
    e = its last row read <= upto min after the seam; `line` falling s -> e reads its 2 h max as a peak known at e
    (-> under23), rising reads its 2 h min as a trough (-> over77). One per gap; the window-open gap uses 2026-09-28
    00:00:00 as its start."""
    sr, ms = I3.seam_rows(d, tf)
    x, n = d[line], len(d[line])
    starts = [d['w0'] - 1] + [i for i, _ in d['ev']]
    out = []
    for st in starts:
        s_, c = st + 1, 0
        while s_ < n:
            if sr[s_]:
                c += 1
                if c == nth:
                    break
            s_ += 1
        if s_ >= n:
            continue
        e = s_
        while e + 1 < n and not sr[e + 1] and ms[e + 1] <= upto:
            e += 1
        if e == s_:
            continue
        dv = x[e] - x[s_]
        if dv != 0 and int(d['prv'][e]) == int(d['prv'][st if st >= d['w0'] else d['w0']]):
            out.append((e, 'under23' if dv < 0 else 'over77'))
    return out


# ---------------------------------------------------------------------------------------------------------------- 92
@idea(92, idea='HIS seam jump on ws30r right after each ws60r-to-oob: ws30r\'s direction over the first 10 min after the first '
               'ws30 seam following the event names its extremum (falling: its 2 h max is a peak -> under23; rising: its 2 h '
               'min is a trough -> over77)', lines=['ws30r'],
      extremum_rule='seam-read on ws30r: s = the first row after the ws60r-to-oob row holding a ws30 seam (hh:00 / hh:30), e = '
                    'its last row read <= 10 min after the seam (hh:09 / hh:39); ws30r[e] < ws30r[s] -> the 2 h max is a peak '
                    'known at e; ws30r[e] > ws30r[s] -> the 2 h min is a trough known at e; no change -> none',
      condition='one prediction per gap at row e: peak -> under23, trough -> over77; the window-open gap starts at 2026-09-28 '
                '00:00:00; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 14 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 14) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B('ws30r'))
def i92(d):
    return seam_after_event(d)

# ---------------------------------------------------------------------------------------------------------------- 93
@idea(93, idea='the two-line combo ws5r + ws30r: a ws5r extremum when the latest ws30r extremum is the same kind, trough <= '
               '30 / peak >= 70, and was known at most 120 min before (idea 55 on the ws5r trigger alone)',
      lines=['ws5r', 'ws30r'], extremum_rule='close50 on ws5r and ws30r (2 h lookback min/max ending at the cross back over '
                                             '/ under 50, known at that row; one per stretch, deduped by row)',
      condition='a ws5r trough known at k; the latest ws30r extremum q known at or before k is a trough <= 30 and (k - q.k) '
                '<= 120 min -> over77; peaks mirrored (q >= 70) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables (the idea 81 bar)',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.85) and both(o, 'events_predicted', 12),
      base=B('ws5r'))
def i93(d):
    return P(i55_list(d, pool=('ws5r',)))

# ---------------------------------------------------------------------------------------------------------------- 94
@idea(94, idea='the three-line combo ws3r + ws10r + ws30r: idea 81 (ws3r + ws30r) when the latest ws10r extremum is also the '
               'same kind as the ws3r trigger', lines=['ws3r', 'ws10r', 'ws30r'],
      extremum_rule='close50 on ws3r, ws10r, ws30r (2 h lookback min/max ending at the cross back over / under 50, known at '
                    'that row; one per stretch, deduped by row)',
      condition='a ws3r trough known at k; the latest ws30r extremum q known at or before k is a trough <= 30 with (k - q.k) '
                '<= 120 min; and the latest ws10r extremum known at or before k is a trough -> over77; peaks mirrored (q >= '
                '70, ws10r latest a peak) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 12),
      base=B('ws3r'))
def i94(d):
    return P([r for r in i55_list(d, pool=('ws3r',)) if same(r, latest(d, 'ws10r', r['k'])[0])])

# ---------------------------------------------------------------------------------------------------------------- 95
@idea(95, idea='idea 73 (a ws3r or ws5r trigger needs the latest ws10r or ws15r extremum the same kind) with idea 57\'s looser '
               'ws30r depth, trough <= 35 / peak >= 65, known at most 120 min before: coverage from the depth, precision from '
               'the middle-line confirm', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 35 with (k - q.k) <= 120 min; for a ws3r or ws5r trigger also the latest ws10r or the latest '
                'ws15r extremum known at or before k is a trough -> over77; peaks mirrored (q >= 65) -> under23; lasts until '
                'the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > idea 73 (330 / 330) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      all(o[w]['res']['median_lead_min'] > 330 for w in ('1min', '3min')),
      base=B(*POOL4))
def i95(d):
    return P([r for r in i55_list(d, thr=35.0) if r['line'] in ('ws10r', 'ws15r') or
              same(r, latest(d, 'ws10r', r['k'])[0]) or same(r, latest(d, 'ws15r', r['k'])[0])])

# ---------------------------------------------------------------------------------------------------------------- 96
@idea(96, idea='the first prediction after each ws60r-to-oob, on idea 95: after a ws60r-to-oob (its row only, not its kind) '
               'only the first idea 95 prediction is made (idea 95 had printed first_in_gap 15/15 on both tables before this '
               'yes_if was set)', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='idea 95\'s prediction rule (trigger extremum, latest ws30r extremum the same kind <= 35 / >= 65 known at most '
                '120 min before, ws3r / ws5r confirmed by the latest ws10r or ws15r extremum); of its predictions after the '
                'latest ws60r-to-oob row (or after the window opens), only the first is made; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.95, events_predicted >= 15 on both tables, and precision above idea 84 (the '
             'first ws30r extremum after the event, 0.938) on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.95) and both(o, 'events_predicted', 15) and
      all(o[w]['res']['precision'] > 0.938 for w in ('1min', '3min')),
      base=B(*POOL4))
def i96(d):
    return first_after_event(d, i95(d))

# ---------------------------------------------------------------------------------------------------------------- 97
@idea(97, idea='idea 88 on ws3r alone (the line Joe added): after each ws60r-to-oob, the first ws3r extremum that turns against '
               'ws30r\'s side (a ws3r peak with ws30r > 50, a ws3r trough with ws30r < 50) names the next event',
      lines=['ws3r', 'ws30r'], extremum_rule='close50 on ws3r (2 h lookback min/max ending at the cross back over / under 50, '
                                             'known at that row; one per stretch, deduped by row); ws30r read as its value',
      condition='of the ws3r extrema known after the latest ws60r-to-oob row (or after the window opens), the first that is a '
                'peak with ws30r > 50 at its known row -> under23, or a trough with ws30r < 50 -> over77; one per gap; lasts '
                'until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90, events_predicted >= 15 and median_lead_min > idea 84 (416 / 417) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 15) and
      o['1min']['res']['median_lead_min'] > 416 and o['3min']['res']['median_lead_min'] > 417,
      base=B('ws3r'))
def i97(d):
    return first_after_event(d, P([r for r in ex(d, 'ws3r') if against_side(d, r)]))

# ---------------------------------------------------------------------------------------------------------------- 98
@idea(98, idea='idea 95 with both middle lines confirming the fast lines (lines only, no event row): a ws3r or ws5r trigger '
               'needs the latest ws10r AND the latest ws15r extrema the same kind, under a same-kind ws30r extremum <= 35 / '
               '>= 65 known at most 120 min before; ws10r and ws15r triggers need no confirm',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 35 with (k - q.k) <= 120 min; for a ws3r or ws5r trigger also the latest ws10r and the latest '
                'ws15r extrema known at or before k are both troughs -> over77; peaks mirrored (q >= 65) -> under23; lasts '
                'until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.90) and both(o, 'events_predicted', 14),
      base=B(*POOL4))
def i98(d):
    return P([r for r in i55_list(d, thr=35.0) if r['line'] in ('ws10r', 'ws15r') or
              (same(r, latest(d, 'ws10r', r['k'])[0]) and same(r, latest(d, 'ws15r', r['k'])[0]))])

def i95_both_orders(d):
    """idea 95's predictions, plus a prediction at a ws30r extremum's own known row (trough <= 35 / peak >= 65) when an
    idea 95-style trigger of the same kind (ws10r / ws15r, or ws3r / ws5r with the latest ws10r or ws15r the same kind at
    its row) was known in the 120 min before it"""
    out = list(i95(d))
    trig = [r for t in POOL4 for r in ex(d, t)
            if r['line'] in ('ws10r', 'ws15r') or same(r, latest(d, 'ws10r', r['k'])[0]) or
            same(r, latest(d, 'ws15r', r['k'])[0])]
    for q in ex(d, 'ws30r'):
        if not deep(q, 35.0):
            continue
        lo = q['k'] - int(120 / d['step'])
        if any(t['kind'] == q['kind'] and lo <= t['k'] <= q['k'] for t in trig):
            out.append((q['k'], 'over77' if q['kind'] == 'trough' else 'under23'))
    return sorted(out)


# ---------------------------------------------------------------------------------------------------------------- 99
@idea(99, idea='idea 96 with the x-axis distance read in both orders (idea 64\'s form): the first prediction after each '
               'ws60r-to-oob, where a prediction is also made at the deep ws30r extremum\'s own known row when a confirmed '
               'same-kind trigger was known in the 120 min before it',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='(a) idea 95: trigger at k, latest ws30r extremum the same kind <= 35 / >= 65 known at most 120 min before k, '
                'ws3r / ws5r confirmed by the latest ws10r or ws15r extremum; (b) a ws30r trough <= 35 known at q.k with a '
                'confirmed trigger trough known in [q.k - 120 min, q.k] -> over77 at q.k (peaks >= 65 mirrored); of (a) and '
                '(b) after the latest ws60r-to-oob row (or the window open), only the first is made; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.95, events_predicted >= 15 and median_lead_min > idea 96 (336 / 336) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.95) and both(o, 'events_predicted', 15) and
      all(o[w]['res']['median_lead_min'] > 336 for w in ('1min', '3min')),
      base=B(*POOL4, 'ws30r'))
def i99(d):
    return first_after_event(d, i95_both_orders(d))

# ---------------------------------------------------------------------------------------------------------------- 100
@idea(100, idea='idea 99 without the event row (lines only): idea 95\'s predictions plus a prediction at the deep ws30r '
                'extremum\'s own known row (<= 35 / >= 65) when a confirmed same-kind trigger was known in the 120 min before '
                'it; every prediction is made', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=CLOSE50,
      condition='(a) idea 95: trigger at k, latest ws30r extremum the same kind <= 35 / >= 65 known at most 120 min before k, '
                'ws3r / ws5r confirmed by the latest ws10r or ws15r extremum; (b) a ws30r trough <= 35 known at q.k with a '
                'confirmed trigger trough known in [q.k - 120 min, q.k] -> over77 at q.k (peaks >= 65 mirrored); each is its '
                'own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.88, events_predicted >= 15 and median_lead_min > idea 95 (336 / 336) on both '
             'tables',
      yes=lambda o: yes_std(o) and both(o, 'precision', 0.88) and both(o, 'events_predicted', 15) and
      all(o[w]['res']['median_lead_min'] > 336 for w in ('1min', '3min')),
      base=B(*POOL4, 'ws30r'))
def i100(d):
    return i95_both_orders(d)


def main():
    n = int(sys.argv[1])
    pend = os.path.join(h5.HERE, 'pending_%d.json' % n)
    if '--learned' in sys.argv:
        e = json.load(open(pend))
        e['learned'] = sys.argv[sys.argv.index('--learned') + 1]
        with open(os.path.join(h5.HERE, 'ledger.jsonl'), 'a') as f:
            f.write(json.dumps(e) + '\n')
        os.remove(pend)
        print('appended n=%d result=%s ledger lines=%d' % (n, e['result'], h5.ledger_n()))
        return
    I = IDEAS[n]
    out = h5n.run('#%d' % n, I['preds'], I['base'])
    res = 'yes' if I['yes'](out) else 'no'
    e = {'n': n, 'idea': I['idea'], 'lines': I['lines'], 'extremum_rule': I['extremum_rule'],
         'condition': I['condition'], 'yes_if': I['yes_if'], 'events_rule': '50-crossed',
         'base': {w: h5n.slim_base(out[w]['base']) for w in out}}
    for w in out:
        d = h5n.load(w)
        e[w] = h5n.slim(out[w]['res'])
        e[w]['first_in_gap'] = first_in_gap(d, I['preds'](d))
        print('#%d %s first_in_gap %d/%d | %s' % (n, w, e[w]['first_in_gap'][0], e[w]['first_in_gap'][1],
                                                  evdiag(d, out[w]['res'])))
    e['result'] = res
    e['script'] = SCRIPT
    json.dump(e, open(pend, 'w'))
    print('#%d result=%s' % (n, res))


if __name__ == '__main__':
    main()
