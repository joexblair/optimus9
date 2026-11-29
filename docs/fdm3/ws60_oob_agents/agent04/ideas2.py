"""agent04 ideas, sitting 2 (ledger 26-50). Run: python3 ideas2.py N [--dry]. S2 scoring in a04lib.py:
events = data.py default (50-crossed, 17 per table); base = every extremum of the trigger line by the same rule, read
at the same ws60r level (HIS 1129, data.base_at_level); 'called' lead = from the first row of the unbroken run of
correct predictions that ends at the event."""
import sys

import numpy as np

import a04lib as A
from ideas import RULE_A, RULE_C, preds_of, zone_rule30

S2 = ('Scoring S2: a trough predicts over77, a peak predicts under23; made at the row the extremum is known; lasts '
      'until the next ws60r-to-oob (50-crossed, data.py default); correct if that event is the predicted kind. Called '
      'lead = event minus the first row of the unbroken run of correct predictions before it.')
S2H = ('Scoring S2 with the idea\'s own horizon: correct if the next ws60r-to-oob is the predicted kind AND comes at or '
       'before the horizon row named in the condition.')


def last_kind(d, ev):
    """per row: the kind of the last ws60r-to-oob at or before that row ('' before the first one in the window).
    Rows before the window: '' (the event list starts in the window)."""
    lk = np.array([''] * len(d['ws60r']), dtype=object)
    for e in ev:
        lk[e['i']:] = e['kind']
    return lk


def opp(kind):
    return 'over77' if kind == 'under23' else 'under23'


def kind_of(e):
    return 'over77' if e['t'] == 'T' else 'under23'


def ext_lines(d, k, lines, rule='A'):
    out = []
    for ln in lines:
        ex = A.ext_A(d[ln], A.L2h(k)) if rule == 'A' else A.ext_C(d[ln], A.L2h(k))
        for e in ex:
            e = dict(e); e['ln'] = ln; out.append(e)
    return out


def union_preds(exts, cond):
    P, B = set(), set()
    for e in exts:
        B.add((e['k'], kind_of(e)))
        if cond(e):
            P.add((e['k'], kind_of(e)))
    return sorted(P), sorted(B)


# ------------------------------------------------------------------ idea 26
def i26():
    import data as D
    def make(d, k):
        lk = last_kind(d, D.events(d))
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: lk[e['k']] != '' and kind_of(e) == opp(lk[e['k']]), d)
    return dict(idea='The kind of the last ws60r-to-oob: a ws15r trough known after an under23 (the last ws60r-to-oob at '
                     'or before its known row is an under23) predicts over77; a ws15r peak known after an over77 '
                     'predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough and last ws60r-to-oob (at or before the known row) = under23 -> over77; peak and last '
                          '= over77 -> under23; nothing before the first event in the window. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.30, days held >= 6 of 7, events '
                       'called >= 14 of 17.',
                Y=dict(min_lift=0.30, min_days=6, min_called=14), make=make)


# ------------------------------------------------------------------ idea 27
def i27():
    import data as D
    def make(d, k):
        lk = last_kind(d, D.events(d))
        exts = ext_lines(d, k, A.LINES5)
        return union_preds(exts, lambda e: lk[e['k']] != '' and kind_of(e) == opp(lk[e['k']]))
    return dict(idea='Idea 26 on the union of the five lines: a trough of ANY of ws3r, ws5r, ws10r, ws15r, ws30r known '
                     'after an under23 predicts over77; a peak of any of them known after an over77 predicts under23. '
                     'Tests whether more lines give an earlier first prediction (longer lead) at the same precision.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='idea 26 condition on every extremum of the five lines (one prediction per known row and kind). '
                          + S2,
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 15 of 17, and median called lead >= '
                       'idea 26 + 30 min (492.5 on 1min, 486 on 3min).',
                Y={'1min': dict(min_prec=0.85, min_called=15, min_called_lead=492.5),
                   '3min': dict(min_prec=0.85, min_called=15, min_called_lead=486)}, make=make)


def deep_pair(trig, other, fence=(23, 77)):
    """line-only: a trig extremum past the fence counts if the last same-kind extremum of `other` known at or before its
    known row is also past the fence."""
    def make(d, k):
        L = A.L2h(k)
        ext = A.ext_A(d[trig], L)
        eo = A.ext_A(d[other], L); ko = A.index_known(eo)
        def cond(e):
            if e['t'] == 'T' and e['v'] <= fence[0]:
                o = A.last_of(eo, ko, e['k'], 'T'); return o is not None and o['v'] <= fence[0]
            if e['t'] == 'P' and e['v'] >= fence[1]:
                o = A.last_of(eo, ko, e['k'], 'P'); return o is not None and o['v'] >= fence[1]
            return False
        return preds_of(ext, cond, d)
    return make


# ------------------------------------------------------------------ idea 28
def i28():
    return dict(idea='Other lines only (no ws60r read): a ws30r trough at or under 23 whose last ws15r trough (known at '
                     'or before) is also at or under 23 predicts over77; a ws30r peak at or over 77 with the last ws15r '
                     'peak at or over 77 predicts under23.',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A + ' On ws30r (trigger) and ws15r.',
                condition='ws30r trough <= 23 and last ws15r trough <= 23 -> over77; ws30r peak >= 77 and last ws15r '
                          'peak >= 77 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 7 of 17. Base = every ws30r extremum by Rule A.',
                Y=dict(min_lift=0.25, min_days=5, min_called=7), make=deep_pair('ws30r', 'ws15r'))


def last_fence(x, lo=23, hi=77):
    """per row: 'lo' if the line's last row past a fence (at or before this row) was under lo, 'hi' if over hi, ''."""
    out = np.array([''] * len(x), dtype=object)
    cur = ''
    for i, v in enumerate(x):
        if v < lo:
            cur = 'lo'
        elif v > hi:
            cur = 'hi'
        out[i] = cur
    return out


def fence_gate(trig, ref, lo=23, hi=77):
    def make(d, k):
        lf = last_fence(d[ref], lo, hi)
        ext = A.ext_A(d[trig], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and lf[e['k']] == 'lo') or (e['t'] == 'P' and lf[e['k']] == 'hi'), d)
    return make


# ------------------------------------------------------------------ idea 29
def i29():
    return dict(idea='Other lines only: the last fence ws30r touched. A ws15r trough known while ws30r was last past a '
                     'fence under 23 (its last row under 23 is more recent than its last row over 77) predicts over77; '
                     'a ws15r peak known while ws30r was last past the fence over 77 predicts under23.',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A + ' On ws15r.',
                condition='ws15r trough and ws30r last fence = under 23 -> over77; ws15r peak and ws30r last fence = '
                          'over 77 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.20, days held >= 5 of 7, events '
                       'called >= 10 of 17. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.20, min_days=5, min_called=10), make=fence_gate('ws15r', 'ws30r'))


def swing_h(ext):
    """for each extremum: the known row of the next extremum of the OTHER kind on the same line (None if none)."""
    nxt, out = {'T': None, 'P': None}, [None] * len(ext)
    for j in range(len(ext) - 1, -1, -1):
        e = ext[j]
        out[j] = nxt['P' if e['t'] == 'T' else 'T']
        nxt[e['t']] = e['k']
    return out


def preds_h(ext, cond, hz):
    P, B = [], []
    for e, h in zip(ext, hz):
        p = (e['k'], kind_of(e), h)
        B.append(p)
        if cond(e):
            P.append(p)
    return P, B


# ------------------------------------------------------------------ idea 30
def i30():
    import data as D
    def make(d, k):
        lk = last_kind(d, D.events(d))
        ext = A.ext_A(d['ws30r'], A.L2h(k))
        return preds_h(ext, lambda e: lk[e['k']] != '' and kind_of(e) == opp(lk[e['k']]), swing_h(ext))
    return dict(idea='Timing inside one ws30r swing: a ws30r trough known after an under23 predicts that the over77 '
                     'comes before the next ws30r peak is known; a ws30r peak known after an over77 predicts the under23 '
                     'before the next ws30r trough is known.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r.',
                condition='idea 26 condition on ws30r extrema; horizon = the known row of the next opposite ws30r '
                          'extremum (Rule A). Base = every ws30r extremum with the same horizon. ' + S2H,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.20, events called >= 9 of 17, days '
                       'held >= 4 of 7, median called lead >= 120 min.',
                Y=dict(min_lift=0.20, min_called=9, min_days=4, min_called_lead=120), make=make)


def deep_count(d, k, lines, fence=(23, 77)):
    """returns f(row, t) = number of `lines` whose last extremum of kind t known at or before row is past the fence."""
    L = A.L2h(k)
    xs = [(A.ext_A(d[ln], L)) for ln in lines]
    ks = [A.index_known(x) for x in xs]
    def f(row, t):
        n = 0
        for ex, kk in zip(xs, ks):
            o = A.last_of(ex, kk, row, t)
            if o is not None and ((t == 'T' and o['v'] <= fence[0]) or (t == 'P' and o['v'] >= fence[1])):
                n += 1
        return n
    return f


# ------------------------------------------------------------------ idea 31
def i31():
    def make(d, k):
        f = deep_count(d, k, A.LINES5)
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: f(e['k'], e['t']) >= 4, d)
    return dict(idea='Other lines only, the depth of several lines\' last extremum: a ws15r trough known when at least 4 '
                     'of the five lines (ws3r, ws5r, ws10r, ws15r, ws30r) have their last trough (known at or before) at '
                     'or under 23 predicts over77; mirror for peaks at or over 77.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=RULE_A + ' On each of the five lines.',
                condition='ws15r trough and count(lines with last trough <= 23) >= 4 -> over77; ws15r peak and '
                          'count(lines with last peak >= 77) >= 4 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 8 of 17. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.25, min_days=5, min_called=8), make=make)


def prev_same(ext):
    """for each extremum: the previous extremum of the same kind on the same line (None if none)."""
    last, out = {'T': None, 'P': None}, []
    for e in ext:
        out.append(last[e['t']]); last[e['t']] = e
    return out


# ------------------------------------------------------------------ idea 32
def i32():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k)); pv = prev_same(ext)
        P, B = [], []
        for e, q in zip(ext, pv):
            B.append((e['k'], kind_of(e)))
            if q is not None and ((e['t'] == 'T' and e['v'] <= 23 and q['v'] <= 23) or
                                  (e['t'] == 'P' and e['v'] >= 77 and q['v'] >= 77)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, two deep ws30r extrema in a row: a ws30r trough at or under 23 whose previous '
                     'ws30r trough was also at or under 23 predicts over77; a ws30r peak at or over 77 whose previous '
                     'ws30r peak was also at or over 77 predicts under23.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r; previous = the ws30r extremum of the same kind '
                                                        'before it in the Rule A list.',
                condition='ws30r trough <= 23 and previous ws30r trough <= 23 -> over77; ws30r peak >= 77 and previous '
                          'ws30r peak >= 77 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 4 of 7, events '
                       'called >= 5 of 17. Base = every ws30r extremum by Rule A.',
                Y=dict(min_lift=0.25, min_days=4, min_called=5), make=make)


def past_fence_cond(w):
    return lambda e: (e['t'] == 'T' and w[e['k']] < 23) or (e['t'] == 'P' and w[e['k']] > 77)


# ------------------------------------------------------------------ idea 33
def i33():
    def make(d, k):
        exts = ext_lines(d, k, A.LINES5)
        return union_preds(exts, past_fence_cond(d['ws60r']))
    return dict(idea='ws60r still past the fence, on the union of the five lines: a trough of any of ws3r, ws5r, ws10r, '
                     'ws15r, ws30r known while ws60r is under 23 predicts over77; a peak of any of them known while '
                     'ws60r is over 77 predicts under23. (Entry 10 on ws15r alone, rescored S2: 17/17 and 15/15, '
                     'called 12 and 11, lead 452 / 450 min.)',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough and ws60r[known row] < 23 -> over77; any-line peak and ws60r[known row] > 77 '
                          '-> under23 (one prediction per known row and kind). ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 14 of 17, median called lead >= '
                       'entry 10 rescored (452 on 1min, 450 on 3min).',
                Y={'1min': dict(min_prec=0.95, min_called=14, min_called_lead=452),
                   '3min': dict(min_prec=0.95, min_called=14, min_called_lead=450)}, make=make)


def prev_opp(ext):
    """for each extremum: the extremum of the other kind just before it in the Rule A list (None if none)."""
    last, out = {'T': None, 'P': None}, []
    for e in ext:
        out.append(last['P' if e['t'] == 'T' else 'T']); last[e['t']] = e
    return out


# ------------------------------------------------------------------ idea 34
def i34():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k)); po = prev_opp(ext)
        P, B = [], []
        for e, q in zip(ext, po):
            B.append((e['k'], kind_of(e)))
            if q is not None and ((e['t'] == 'T' and e['v'] <= 23 and q['v'] < 77) or
                                  (e['t'] == 'P' and e['v'] >= 77 and q['v'] > 23)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, the depth of ws30r\'s last peak AND trough: a ws30r trough at or under 23 whose '
                     'previous ws30r peak stayed under 77 predicts over77; a ws30r peak at or over 77 whose previous ws30r '
                     'trough stayed over 23 predicts under23.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r; previous = the ws30r extremum of the other kind '
                                                        'just before it in the Rule A list.',
                condition='ws30r trough <= 23 and previous ws30r peak < 77 -> over77; ws30r peak >= 77 and previous ws30r '
                          'trough > 23 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 6 of 17. Base = every ws30r extremum by Rule A.',
                Y=dict(min_lift=0.25, min_days=5, min_called=6), make=make)


def ws30_regime(d, k):
    """f(row) -> 'T' if the last ws30r extremum known at or before row is a trough <= 23 whose previous ws30r peak
    stayed < 77; 'P' if it is a peak >= 77 whose previous ws30r trough stayed > 23; '' otherwise (the idea 34 state)."""
    ext = A.ext_A(d['ws30r'], A.L2h(k)); po = prev_opp(ext)
    ks = A.index_known(ext)
    st = []
    for e, q in zip(ext, po):
        if q is not None and e['t'] == 'T' and e['v'] <= 23 and q['v'] < 77:
            st.append('T')
        elif q is not None and e['t'] == 'P' and e['v'] >= 77 and q['v'] > 23:
            st.append('P')
        else:
            st.append('')
    def f(row):
        j = int(np.searchsorted(ks, row, side='right')) - 1
        return st[j] if j >= 0 else ''
    return f


# ------------------------------------------------------------------ idea 35
def i35():
    def make(d, k):
        f = ws30_regime(d, k)
        exts = ext_lines(d, k, A.LINES5)
        return union_preds(exts, lambda e: f(e['k']) == e['t'])
    return dict(idea='Other lines only: the idea 34 ws30r state as a gate for all five lines. While the last ws30r '
                     'extremum is a trough at or under 23 whose previous ws30r peak stayed under 77, a trough of any of '
                     'ws3r, ws5r, ws10r, ws15r, ws30r predicts over77; mirror for peaks.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=RULE_A + ' On each line.',
                condition='last ws30r extremum known at or before the row = trough <= 23 with previous ws30r peak < 77 '
                          '-> any-line trough -> over77; last = peak >= 77 with previous ws30r trough > 23 -> any-line '
                          'peak -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.85, days held >= 5 of 7, events called >= 11 of 17, median '
                       'called lead >= idea 34 (394.5 on 1min, 372 on 3min).',
                Y={'1min': dict(min_prec=0.85, min_days=5, min_called=11, min_called_lead=394.5),
                   '3min': dict(min_prec=0.85, min_days=5, min_called=11, min_called_lead=372)}, make=make)


def past_fence_single(line):
    def make(d, k):
        return preds_of(A.ext_A(d[line], A.L2h(k)), past_fence_cond(d['ws60r']), d)
    return make


# ------------------------------------------------------------------ idea 36
def i36():
    return dict(idea='ws3r alone under the ws60r past-the-fence rule: a ws3r trough known while ws60r is under 23 '
                     'predicts over77; a ws3r peak known while ws60r is over 77 predicts under23.',
                lines=['ws3r', 'ws60r'], extremum_rule=RULE_A + ' On ws3r.',
                condition='ws3r trough and ws60r[known] < 23 -> over77; ws3r peak and ws60r[known] > 77 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 14 of 17, median called lead >= entry '
                       '10 rescored on ws15r (452 on 1min, 450 on 3min).',
                Y={'1min': dict(min_prec=0.95, min_called=14, min_called_lead=452),
                   '3min': dict(min_prec=0.95, min_called=14, min_called_lead=450)}, make=past_fence_single('ws3r'))


def past_fence_union(lines):
    def make(d, k):
        return union_preds(ext_lines(d, k, lines), past_fence_cond(d['ws60r']))
    return make


# ------------------------------------------------------------------ idea 37
def i37():
    return dict(idea='The smallest line combo under the ws60r past-the-fence rule: a trough of ws3r, ws5r or ws30r known '
                     'while ws60r is under 23 predicts over77; a peak of any of the three known while ws60r is over 77 '
                     'predicts under23. Picked by a search of the 31 line subsets (in-sample): the 3-line set that calls '
                     'as many events as all five lines.',
                lines=['ws3r', 'ws5r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws3r, ws5r and ws30r.',
                condition='ws3r/ws5r/ws30r trough and ws60r[known] < 23 -> over77; peak and ws60r[known] > 77 -> '
                          'under23 (one prediction per known row and kind). ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead >= idea '
                       '33 (536 on 1min, 534 on 3min), days held >= 6 of 7.',
                Y={'1min': dict(min_prec=0.95, min_called=15, min_called_lead=536, min_days=6),
                   '3min': dict(min_prec=0.95, min_called=15, min_called_lead=534, min_days=6)},
                make=past_fence_union(['ws3r', 'ws5r', 'ws30r']))


def regime34(ext):
    po = prev_opp(ext)
    P, B = [], []
    for e, q in zip(ext, po):
        B.append((e['k'], kind_of(e)))
        if q is not None and ((e['t'] == 'T' and e['v'] <= 23 and q['v'] < 77) or
                              (e['t'] == 'P' and e['v'] >= 77 and q['v'] > 23)):
            P.append((e['k'], kind_of(e)))
    return P, B


# ------------------------------------------------------------------ idea 38
def i38():
    def make(d, k):
        return regime34(A.ext_C(d['ws30r'], A.L2h(k)))
    return dict(idea='Idea 34 known earlier: the same ws30r rule (trough <= 23 with the previous peak < 77, mirror for '
                     'peaks), with the ws30r extremum found by Rule C, so a deep trough is known at its cross back over '
                     '23 instead of at the cross of 50.',
                lines=['ws30r'], extremum_rule=RULE_C + ' On ws30r.',
                condition='idea 34 condition on the Rule C list. ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 10 of 17 (1min) / 9 (3min), median '
                       'called lead >= idea 34 + 15 min (409.5 on 1min, 387 on 3min).',
                Y={'1min': dict(min_prec=0.85, min_called=10, min_called_lead=409.5),
                   '3min': dict(min_prec=0.85, min_called=9, min_called_lead=387)}, make=make)


# ------------------------------------------------------------------ idea 39
def i39():
    return dict(idea='Idea 34 on ws15r (is the rule specific to ws30r?): a ws15r trough at or under 23 whose previous '
                     'ws15r peak stayed under 77 predicts over77; a ws15r peak at or over 77 whose previous ws15r trough '
                     'stayed over 23 predicts under23. No ws60r read.',
                lines=['ws15r'], extremum_rule=RULE_A + ' On ws15r.',
                condition='idea 34 condition on ws15r. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 8 of 17. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.25, min_days=5, min_called=8), make=lambda d, k: regime34(A.ext_A(d['ws15r'], A.L2h(k))))


# ------------------------------------------------------------------ idea 40
def i40():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k)); po = prev_opp(ext); ps = prev_same(ext)
        P, B = [], []
        for e, q, r in zip(ext, po, ps):
            B.append((e['k'], kind_of(e)))
            if e['t'] == 'T' and e['v'] <= 23 and ((q is not None and q['v'] < 77) or (r is not None and r['v'] <= 23)):
                P.append((e['k'], kind_of(e)))
            elif e['t'] == 'P' and e['v'] >= 77 and ((q is not None and q['v'] > 23) or (r is not None and r['v'] >= 77)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, ideas 32 and 34 together on ws30r: a ws30r trough at or under 23 predicts over77 '
                     'if EITHER its previous ws30r peak stayed under 77 OR its previous ws30r trough was also at or under '
                     '23; mirror for peaks.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r; previous = the ws30r extremum before it in the Rule '
                                                        'A list (of the other kind / of the same kind).',
                condition='ws30r trough <= 23 and (previous peak < 77 or previous trough <= 23) -> over77; ws30r peak >= '
                          '77 and (previous trough > 23 or previous peak >= 77) -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.85, days held >= 5 of 7, events called >= 11 of 17.',
                Y=dict(min_prec=0.85, min_days=5, min_called=11), make=make)


def regime34_cond(ext):
    po = prev_opp(ext)
    ok = []
    for e, q in zip(ext, po):
        ok.append(q is not None and ((e['t'] == 'T' and e['v'] <= 23 and q['v'] < 77) or
                                     (e['t'] == 'P' and e['v'] >= 77 and q['v'] > 23)))
    return ok


# ------------------------------------------------------------------ idea 41
def i41():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k)); ok = regime34_cond(ext); hz = swing_h(ext)
        P, B = [], []
        for e, f, h in zip(ext, ok, hz):
            p = (e['k'], kind_of(e), h)
            B.append(p)
            if f:
                P.append(p)
        return P, B
    return dict(idea='Idea 34 with the ws30r swing as the horizon: a ws30r trough at or under 23 whose previous peak '
                     'stayed under 77 predicts the over77 BEFORE the next ws30r peak is known; mirror for peaks. Each '
                     'prediction lasts until the line makes its next extremum. No ws60r read.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r.',
                condition='idea 34 condition; horizon = the known row of the next ws30r extremum of the other kind. Base '
                          '= every ws30r extremum with the same horizon. ' + S2H,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, events called >= 5 of 17, median '
                       'called lead >= 120 min.',
                Y=dict(min_lift=0.25, min_called=5, min_called_lead=120), make=make)


# ------------------------------------------------------------------ idea 42
def i42():
    def make(d, k):
        L = A.L2h(k)
        ext = A.ext_A(d['ws30r'], L); ok = regime34_cond(ext)
        e15 = A.ext_A(d['ws15r'], L); k15 = A.index_known(e15)
        P, B = [], []
        for e, f in zip(ext, ok):
            B.append((e['k'], kind_of(e)))
            if not f:
                continue
            o = A.last_of(e15, k15, e['k'], e['t'])
            if o is not None and ((e['t'] == 'T' and o['v'] <= 23) or (e['t'] == 'P' and o['v'] >= 77)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, a two-line depth combo: idea 34 on ws30r AND the last ws15r extremum of the same '
                     'kind (known at or before) is also past the fence (trough <= 23 / peak >= 77).',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A + ' On ws30r (trigger) and ws15r.',
                condition='ws30r trough <= 23, previous ws30r peak < 77, last ws15r trough <= 23 -> over77; mirror -> '
                          'under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, days held >= 5 of 7, events called >= 8 of 17.',
                Y=dict(min_prec=0.95, min_days=5, min_called=8), make=make)


# ------------------------------------------------------------------ idea 43
def i43():
    def make(d, k):
        L = A.L2h(k); x = d['ws30r']
        ext = A.ext_A(x, L)
        P, B = [], []
        for e in ext:
            B.append((e['k'], kind_of(e)))
            lo = max(0, e['k'] - L); seg = x[lo:e['k'] + 1]
            if e['t'] == 'T' and e['v'] <= 23 and (seg < 23).sum() >= L / 2:
                P.append((e['k'], kind_of(e)))
            elif e['t'] == 'P' and e['v'] >= 77 and (seg > 77).sum() >= L / 2:
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, time spent past the fence on the x axis: a ws30r trough at or under 23 where ws30r '
                     'was under 23 for at least half of its 2 hour lookback (>= 60 min) predicts over77; mirror for a '
                     'peak with ws30r over 77 for at least half of the lookback. (The half is my threshold.)',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r.',
                condition='ws30r trough <= 23 and rows with ws30r < 23 in rows T-2h .. T >= half the lookback rows -> '
                          'over77; mirror with > 77 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 6 of 17.',
                Y=dict(min_lift=0.25, min_days=5, min_called=6), make=make)


# ------------------------------------------------------------------ idea 44
def i44():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k)); po = prev_opp(ext)
        P, B = [], []
        for e, q in zip(ext, po):
            B.append((e['k'], kind_of(e)))
            if q is not None and ((e['t'] == 'T' and q['v'] < 77) or (e['t'] == 'P' and q['v'] > 23)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, the half of idea 34 without the trigger\'s own depth: ANY ws30r trough whose '
                     'previous ws30r peak stayed under 77 predicts over77; any ws30r peak whose previous ws30r trough '
                     'stayed over 23 predicts under23.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r; previous = the ws30r extremum of the other kind just '
                                                        'before it.',
                condition='ws30r trough and previous ws30r peak < 77 -> over77; ws30r peak and previous ws30r trough > '
                          '23 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.20, days held >= 5 of 7, events '
                       'called >= 10 of 17.',
                Y=dict(min_lift=0.20, min_days=5, min_called=10), make=make)


# ------------------------------------------------------------------ idea 45
def i45():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws30r'], A.L2h(k)); ok = regime34_cond(ext)
        P, B = [], []
        for e, f in zip(ext, ok):
            B.append((e['k'], kind_of(e)))
            if f and ((e['t'] == 'T' and w[e['k']] < 50) or (e['t'] == 'P' and w[e['k']] > 50)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Idea 34 plus the ws60r level: a ws30r trough at or under 23 whose previous peak stayed under 77, '
                     'known while ws60r is under 50, predicts over77; mirror (peak, ws60r over 50) predicts under23.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r.',
                condition='idea 34 condition AND (trough: ws60r[known] < 50; peak: ws60r[known] > 50). ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, days held >= 5 of 7, events called >= 9 (1min) / 8 '
                       '(3min) of 17.',
                Y={'1min': dict(min_prec=0.95, min_days=5, min_called=9), '3min': dict(min_prec=0.95, min_days=5, min_called=8)},
                make=make)


# ------------------------------------------------------------------ idea 46
def i46():
    def make(d, k):
        P1, B1 = union_preds(ext_lines(d, k, A.LINES5), past_fence_cond(d['ws60r']))
        P2, _ = regime34(A.ext_A(d['ws30r'], A.L2h(k)))
        return sorted(set(P1) | set(P2)), B1
    return dict(idea='Idea 33 OR idea 34: the ws60r past-the-fence rule on all five lines, plus the line-only ws30r rule '
                     '(trough <= 23 with previous peak < 77; mirror). Idea 34 calls the repeat over77 at 2026-09-29 '
                     '08:00:00 that idea 33 cannot; does the union call more events?',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='prediction if idea 33 OR idea 34 holds (one per known row and kind). Base = every extremum '
                          'of the five lines. ' + S2,
                yes_if='yes if on BOTH tables: events called >= 16 of 17, precision >= 0.95, days held >= 6 of 7.',
                Y=dict(min_called=16, min_prec=0.95, min_days=6), make=make)


# ------------------------------------------------------------------ idea 47
def i47():
    def make(d, k):
        return union_preds(ext_lines(d, k, A.LINES5, rule='C'), past_fence_cond(d['ws60r']))
    return dict(idea='Idea 33 with the extrema known earlier: the five lines\' extrema found by Rule C (a trough that '
                     'went under 23 is known at its cross back over 23; a peak that went over 77 at its cross back under '
                     '77), under the ws60r past-the-fence rule.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_C + ' On each line.',
                condition='any-line Rule C trough and ws60r[known] < 23 -> over77; Rule C peak and ws60r[known] > 77 -> '
                          'under23. Base = every Rule C extremum of the five lines. ' + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead >= idea '
                       '33 + 10 min (546 on 1min, 544 on 3min).',
                Y={'1min': dict(min_prec=0.95, min_called=15, min_called_lead=546),
                   '3min': dict(min_prec=0.95, min_called=15, min_called_lead=544)}, make=make)


# ------------------------------------------------------------------ idea 48
def i48():
    def make(d, k):
        L = A.L2h(k)
        ext = A.ext_A(d['ws30r'], L); ok = regime34_cond(ext)
        e15 = A.ext_A(d['ws15r'], L); k15 = A.index_known(e15)
        P, B = [], []
        for e, f in zip(ext, ok):
            B.append((e['k'], kind_of(e)))
            if not f:
                continue
            o = A.last_of(e15, k15, e['k'], e['t'])
            if o is not None and o['pos'] > e['pos']:
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, x-axis order with respect to another line: idea 34 on ws30r, and the last ws15r '
                     'extremum of the same kind (known at or before the ws30r known row) sits LATER on the x axis than '
                     'the ws30r extremum (ws30r turned first, ws15r after).',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A + ' On ws30r (trigger) and ws15r.',
                condition='idea 34 condition AND row of the last ws15r same-kind extremum > row of the ws30r extremum. '
                          + S2,
                yes_if='yes if on BOTH tables: precision >= 0.95, days held >= 5 of 7, events called >= 8 of 17.',
                Y=dict(min_prec=0.95, min_days=5, min_called=8), make=make)


# ------------------------------------------------------------------ idea 49
def i49():
    def make(d, k):
        L = A.L2h(k)
        ext = A.ext_A(d['ws30r'], L)
        e15 = A.ext_A(d['ws15r'], L); k15 = A.index_known(e15)
        P, B = [], []
        for e in ext:
            B.append((e['k'], kind_of(e)))
            if e['t'] == 'T' and e['v'] <= 23:
                o = A.last_of(e15, k15, e['k'], 'P')
                if o is not None and o['v'] < 77:
                    P.append((e['k'], kind_of(e)))
            elif e['t'] == 'P' and e['v'] >= 77:
                o = A.last_of(e15, k15, e['k'], 'T')
                if o is not None and o['v'] > 23:
                    P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, one line\'s depth read across to another: a ws30r trough at or under 23 known '
                     'while the last ws15r PEAK (known at or before) stayed under 77 predicts over77; a ws30r peak at or '
                     'over 77 while the last ws15r trough stayed over 23 predicts under23 (idea 34 with ws15r\'s last '
                     'opposite extremum in place of ws30r\'s own).',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A + ' On ws30r (trigger) and ws15r.',
                condition='ws30r trough <= 23 and last ws15r peak < 77 -> over77; ws30r peak >= 77 and last ws15r trough '
                          '> 23 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 8 of 17.',
                Y=dict(min_lift=0.25, min_days=5, min_called=8), make=make)


# ------------------------------------------------------------------ idea 50
def i50():
    def make(d, k):
        L = A.L2h(k)
        ext = A.ext_A(d['ws30r'], L); po = prev_opp(ext)
        e15 = A.ext_A(d['ws15r'], L); k15 = A.index_known(e15)
        P, B = [], []
        for e, q in zip(ext, po):
            B.append((e['k'], kind_of(e)))
            if q is None:
                continue
            if e['t'] == 'T' and q['v'] < 77:
                o = A.last_of(e15, k15, e['k'], 'P')
                if o is not None and o['v'] < 77:
                    P.append((e['k'], kind_of(e)))
            elif e['t'] == 'P' and q['v'] > 23:
                o = A.last_of(e15, k15, e['k'], 'T')
                if o is not None and o['v'] > 23:
                    P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, the depth of two lines\' last PEAK predicting over77 (and two lines\' last trough '
                     'predicting under23): any ws30r trough whose previous ws30r peak stayed under 77 AND the last ws15r '
                     'peak (known at or before) stayed under 77 predicts over77; mirror with both last troughs over 23. '
                     'Idea 44 plus ws15r.',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A + ' On ws30r (trigger) and ws15r.',
                condition='ws30r trough, previous ws30r peak < 77, last ws15r peak < 77 -> over77; ws30r peak, previous '
                          'ws30r trough > 23, last ws15r trough > 23 -> under23. ' + S2,
                yes_if='yes if on BOTH tables: precision >= idea 44 + 0.10 (0.785 on 1min, 0.832 on 3min), days held >= '
                       '5 of 7, events called >= 10 of 17.',
                Y={'1min': dict(min_prec=0.785, min_days=5, min_called=10),
                   '3min': dict(min_prec=0.832, min_days=5, min_called=10)}, make=make)


if __name__ == '__main__':
    n = int(sys.argv[1])
    A.run2(n, globals()['i%d' % n](), write='--dry' not in sys.argv)
