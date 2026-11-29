"""agent04 ideas, one function per ledger entry. Run: python3 ideas.py N   (writes ledger entry N).
Every idea uses the scoring in a04lib.py (the prediction lasts until the next ws60r-to-oob; correct if that event is
the predicted kind; trough -> over77, peak -> under23)."""
import sys

import numpy as np

import a04lib as A

SCORE = ('Scoring: a trough predicts over77, a peak predicts under23; the prediction is made at the row the extremum '
         'is known and lasts until the next ws60r-to-oob; correct if that next event is the predicted kind.')
RULE_A = ('Rule A: at each cross over 50 of the line (prev <= 50 < this row) the trough is the lowest row of the line '
          'over the 2 hour lookback (rows T-2h .. T); at each cross under 50 (prev >= 50 > this row) the peak is the '
          'highest row over T-2h .. T. Known at that cross row. Skipped if it is the same row as the last trough '
          '(peak) found (a new extremum for each peak and trough).')


def preds_of(ext, cond, d):
    """ext -> (preds where cond(e) is True, base preds = every extremum)."""
    P, B = [], []
    for e in ext:
        kind = 'over77' if e['t'] == 'T' else 'under23'
        B.append((e['k'], kind))
        if cond(e):
            P.append((e['k'], kind))
    return P, B


# ------------------------------------------------------------------ idea 1
def i1():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and e['v'] <= 20) or (e['t'] == 'P' and e['v'] >= 80), d)
    return dict(idea='The depth of a ws30r extremum: a ws30r trough at or under 20 predicts over77, a ws30r peak at or '
                     'over 80 predicts under23.',
                lines=['ws30r'], extremum_rule=RULE_A,
                condition='trough value <= 20 -> over77; peak value >= 80 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base precision + 0.10, days held >= 5 of 7, and events '
                       'predicted >= 25% of events. Base = every ws30r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.25), make=make)


# ------------------------------------------------------------------ idea 2
def i2():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws30r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] > 50) or (e['t'] == 'P' and w[e['k']] < 50), d)
    return dict(idea='The position of ws60r when a ws30r extremum is known: a ws30r trough known while ws60r is over 50 '
                     'predicts over77; a ws30r peak known while ws60r is under 50 predicts under23.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough and ws60r[known row] > 50 -> over77; peak and ws60r[known row] < 50 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base precision + 0.10, days held >= 5 of 7, and events '
                       'predicted >= 25% of events. Base = every ws30r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.25), make=make)


def ws60_side(line, rule='A', delta=None):
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d[line], A.L2h(k)) if rule == 'A' else A.ext_B(d[line], A.L2h(k), delta)
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] > 50) or (e['t'] == 'P' and w[e['k']] < 50), d)
    return make


# ------------------------------------------------------------------ idea 3
def i3():
    return dict(idea='Same as idea 2 on ws15r: a ws15r trough known while ws60r is over 50 predicts over77; a ws15r peak '
                     'known while ws60r is under 50 predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough and ws60r[known row] > 50 -> over77; peak and ws60r[known row] < 50 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base precision + 0.10, days held >= 5 of 7, and events '
                       'predicted >= 25% of events. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.25), make=ws60_side('ws15r'))


# ------------------------------------------------------------------ idea 4
def i4():
    return dict(idea='Same as idea 3 on ws10r: a ws10r trough known while ws60r is over 50 predicts over77; a ws10r peak '
                     'known while ws60r is under 50 predicts under23.',
                lines=['ws10r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough and ws60r[known row] > 50 -> over77; peak and ws60r[known row] < 50 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base precision + 0.10, days held >= 5 of 7, and events '
                       'predicted >= 25% of events. Base = every ws10r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.25), make=ws60_side('ws10r'))


def side_by(line, ref, lvl=50):
    def make(d, k):
        w = d[ref]
        ext = A.ext_A(d[line], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] > lvl) or (e['t'] == 'P' and w[e['k']] < lvl), d)
    return make


# ------------------------------------------------------------------ idea 5
def i5():
    return dict(idea='The side of ws30r (not ws60r) when a ws15r extremum is known: a ws15r trough known while ws30r is '
                     'over 50 predicts over77; a ws15r peak known while ws30r is under 50 predicts under23.',
                lines=['ws15r', 'ws30r'], extremum_rule=RULE_A,
                condition='trough and ws30r[known row] > 50 -> over77; peak and ws30r[known row] < 50 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 5 of 7, events predicted >= 25%, '
                       'AND median lead >= idea 3 (83 min on 1min, 84 min on 3min). Base = every ws15r extremum by Rule A.',
                Y={'1min': dict(min_lift=0.10, min_days=5, min_cov=0.25, min_lead=83),
                   '3min': dict(min_lift=0.10, min_days=5, min_cov=0.25, min_lead=84)}, make=side_by('ws15r', 'ws30r'))


# ------------------------------------------------------------------ idea 6
def i6():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] > 50 and e['v'] > 23) or
                        (e['t'] == 'P' and w[e['k']] < 50 and e['v'] < 77), d)
    return dict(idea='Idea 3 plus the depth of the ws15r extremum: a ws15r trough that stayed over 23, known while ws60r '
                     'is over 50, predicts over77; a ws15r peak that stayed under 77, known while ws60r is under 50, '
                     'predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value > 23 and ws60r[known] > 50 -> over77; peak value < 77 and ws60r[known] < 50 '
                          '-> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= idea 3 precision + 0.05 (0.828 on 1min, 0.770 on 3min) and '
                       'days held >= 5 of 7 (vs base = every ws15r extremum by Rule A).',
                Y={'1min': dict(min_prec=0.828, min_days=5), '3min': dict(min_prec=0.770, min_days=5)}, make=make)


# ------------------------------------------------------------------ idea 7
def i7():
    def make(d, k):
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and e['v'] > 23) or (e['t'] == 'P' and e['v'] < 77), d)
    return dict(idea='Depth alone on ws15r (no ws60r read): a ws15r trough that stayed over 23 predicts over77; a ws15r '
                     'peak that stayed under 77 predicts under23.',
                lines=['ws15r'], extremum_rule=RULE_A,
                condition='trough value > 23 -> over77; peak value < 77 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 5 of 7, events predicted >= 25%. '
                       'Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.25), make=make)


def shallow_side(line, ref='ws60r', lvl=50, fence=(23, 77)):
    def make(d, k):
        w = d[ref]
        ext = A.ext_A(d[line], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] > lvl and e['v'] > fence[0]) or
                        (e['t'] == 'P' and w[e['k']] < lvl and e['v'] < fence[1]), d)
    return make


# ------------------------------------------------------------------ idea 8
def i8():
    return dict(idea='Idea 6 on ws30r: a ws30r trough that stayed over 23, known while ws60r is over 50, predicts over77; '
                     'a ws30r peak that stayed under 77, known while ws60r is under 50, predicts under23.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value > 23 and ws60r[known] > 50 -> over77; peak value < 77 and ws60r[known] < 50 '
                          '-> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.20, days held >= 5 of 7, and median lead >= 74 min '
                       '(idea 6, 1min) / 76.5 min (idea 6, 3min). Base = every ws30r extremum by Rule A.',
                Y={'1min': dict(min_lift=0.20, min_days=5, min_lead=74), '3min': dict(min_lift=0.20, min_days=5, min_lead=76.5)},
                make=shallow_side('ws30r'))


# ------------------------------------------------------------------ idea 9
def i9():
    return dict(idea='Idea 6 on ws10r: a ws10r trough that stayed over 23, known while ws60r is over 50, predicts over77; '
                     'a ws10r peak that stayed under 77, known while ws60r is under 50, predicts under23.',
                lines=['ws10r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value > 23 and ws60r[known] > 50 -> over77; peak value < 77 and ws60r[known] < 50 '
                          '-> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.80, days held >= 5 of 7, events predicted >= 20%. '
                       'Base = every ws10r extremum by Rule A.',
                Y=dict(min_prec=0.80, min_days=5, min_cov=0.20), make=shallow_side('ws10r'))


# ------------------------------------------------------------------ idea 10
def i10():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] < 23) or (e['t'] == 'P' and w[e['k']] > 77), d)
    return dict(idea='ws60r already past the fence: a ws15r trough known while ws60r is under 23 predicts over77; a ws15r '
                     'peak known while ws60r is over 77 predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough and ws60r[known] < 23 -> over77; peak and ws60r[known] > 77 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 4 of 7, and fresh-event median '
                       'lead >= 200 min. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=4, min_fresh_lead=200), make=make)


# ------------------------------------------------------------------ idea 11
def i11():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] < 23 and e['v'] <= 23) or
                        (e['t'] == 'P' and w[e['k']] > 77 and e['v'] >= 77), d)
    return dict(idea='Idea 10 plus depth: a ws15r trough at or under 23 known while ws60r is under 23 predicts over77; a '
                     'ws15r peak at or over 77 known while ws60r is over 77 predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value <= 23 and ws60r[known] < 23 -> over77; peak value >= 77 and ws60r[known] > 77 '
                          '-> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 4 of 7, and fresh-event median '
                       'lead >= 200 min. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=4, min_fresh_lead=200), make=make)


# ------------------------------------------------------------------ idea 12
def i12():
    def make(d, k):
        w, m = d['ws60r'], d['ws30r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] < 23 and m[e['k']] < 23 and e['v'] <= 23) or
                        (e['t'] == 'P' and w[e['k']] > 77 and m[e['k']] > 77 and e['v'] >= 77), d)
    return dict(idea='Three lines past the fence: a ws15r trough at or under 23 known while ws30r AND ws60r are under 23 '
                     'predicts over77; the mirror (all three at or over 77) predicts under23. Steered by the rows of idea '
                     '11 (in-sample).',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value <= 23, ws30r[known] < 23, ws60r[known] < 23 -> over77; peak value >= 77, '
                          'ws30r[known] > 77, ws60r[known] > 77 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.80, days held >= 4 of 7, fresh-event median lead >= 200 '
                       'min, fresh events predicted >= 5. Base = every ws15r extremum by Rule A.',
                Y=dict(min_prec=0.80, min_days=4, min_fresh_lead=200, min_fresh=5), make=make)


# ------------------------------------------------------------------ idea 13
def i13():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws30r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and w[e['k']] < 23 and e['v'] <= 23) or
                        (e['t'] == 'P' and w[e['k']] > 77 and e['v'] >= 77), d)
    return dict(idea='Idea 11 with ws30r as the trigger line: a ws30r trough at or under 23 known while ws60r is under 23 '
                     'predicts over77; a ws30r peak at or over 77 known while ws60r is over 77 predicts under23.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value <= 23 and ws60r[known] < 23 -> over77; peak value >= 77 and ws60r[known] > 77 '
                          '-> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.75, days held >= 4 of 7, fresh-event median lead >= 200 '
                       'min, fresh events predicted >= 5. Base = every ws30r extremum by Rule A.',
                Y=dict(min_prec=0.75, min_days=4, min_fresh_lead=200, min_fresh=5), make=make)


# ------------------------------------------------------------------ idea 14
def i14():
    def make(d, k):
        w = d['ws60r']
        L = A.L2h(k)
        ext = A.ext_A(d['ws15r'], L)
        e30 = A.ext_A(d['ws30r'], L); ks30 = A.index_known(e30)
        def cond(e):
            if e['t'] == 'T' and w[e['k']] > 50:
                o = A.last_of(e30, ks30, e['k'], 'T'); return o is not None and o['v'] > 23
            if e['t'] == 'P' and w[e['k']] < 50:
                o = A.last_of(e30, ks30, e['k'], 'P'); return o is not None and o['v'] < 77
            return False
        return preds_of(ext, cond, d)
    return dict(idea='The depth of the last ws30r extremum: a ws15r trough known while ws60r is over 50 AND the last ws30r '
                     'trough (known at or before) stayed over 23 predicts over77; mirror with the last ws30r peak under 77.',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' Same rule for ws30r.',
                condition='ws15r trough, ws60r[known] > 50, last ws30r trough value > 23 -> over77; ws15r peak, '
                          'ws60r[known] < 50, last ws30r peak value < 77 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= idea 3 + 0.05 (0.828 / 0.770) and days held >= 5 of 7. '
                       'Base = every ws15r extremum by Rule A.',
                Y={'1min': dict(min_prec=0.828, min_days=5), '3min': dict(min_prec=0.770, min_days=5)}, make=make)


def last30_deep(trig='ws15r', ref='ws30r', fence=(23, 77), own=None):
    def make(d, k):
        w = d['ws60r']
        L = A.L2h(k)
        ext = A.ext_A(d[trig], L)
        e30 = A.ext_A(d[ref], L); ks30 = A.index_known(e30)
        def cond(e):
            if own is not None and not ((e['t'] == 'T' and e['v'] > own[0]) or (e['t'] == 'P' and e['v'] < own[1])):
                return False
            if e['t'] == 'T' and w[e['k']] > 50:
                o = A.last_of(e30, ks30, e['k'], 'T'); return o is not None and o['v'] <= fence[0]
            if e['t'] == 'P' and w[e['k']] < 50:
                o = A.last_of(e30, ks30, e['k'], 'P'); return o is not None and o['v'] >= fence[1]
            return False
        return preds_of(ext, cond, d)
    return make


# ------------------------------------------------------------------ idea 15
def i15():
    return dict(idea='The deep last ws30r extremum: a ws15r trough known while ws60r is over 50 AND the last ws30r trough '
                     '(known at or before) went to or under 23 predicts over77; mirror with the last ws30r peak at or '
                     'over 77. Steered by idea 14 (its complement).',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' Same rule for ws30r.',
                condition='ws15r trough, ws60r[known] > 50, last ws30r trough value <= 23 -> over77; ws15r peak, '
                          'ws60r[known] < 50, last ws30r peak value >= 77 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.82, days held >= 5 of 7, and events predicted >= 15% of '
                       'events. Base = every ws15r extremum by Rule A.',
                Y=dict(min_prec=0.82, min_days=5, min_cov=0.15), make=last30_deep())


# ------------------------------------------------------------------ idea 16
def i16():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: (e['t'] == 'T' and e['v'] <= 23 and 23 <= w[e['k']] <= 50) or
                        (e['t'] == 'P' and e['v'] >= 77 and 50 <= w[e['k']] <= 77), d)
    return dict(idea='Deep ws15r extremum with ws60r inside the fence on the same side: a ws15r trough at or under 23 '
                     'known while ws60r is from 23 to 50 predicts over77; a ws15r peak at or over 77 known while ws60r '
                     'is from 50 to 77 predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='trough value <= 23 and 23 <= ws60r[known] <= 50 -> over77; peak value >= 77 and '
                          '50 <= ws60r[known] <= 77 -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 4 of 7, fresh events predicted '
                       '>= 4 with fresh median lead >= 120 min. Base = every ws15r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=4, min_fresh=4, min_fresh_lead=120), make=make)


def not16(e, w):
    return not ((e['t'] == 'T' and e['v'] <= 23 and 23 <= w[e['k']] <= 50) or
                (e['t'] == 'P' and e['v'] >= 77 and 50 <= w[e['k']] <= 77))


# ------------------------------------------------------------------ idea 17
def i17():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: not16(e, w), d)
    return dict(idea='Every ws15r extremum EXCEPT the idea 16 set: drop a ws15r trough at or under 23 known while ws60r '
                     'is 23..50, and a ws15r peak at or over 77 known while ws60r is 50..77; every other trough predicts '
                     'over77 and every other peak predicts under23.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='not (trough <= 23 and 23 <= ws60r[known] <= 50) and not (peak >= 77 and 50 <= ws60r[known] '
                          '<= 77). ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 5 of 7, events predicted >= 25%, '
                       'and median lead >= idea 3 (83 min 1min / 84 min 3min). Base = every ws15r extremum by Rule A.',
                Y={'1min': dict(min_lift=0.10, min_days=5, min_cov=0.25, min_lead=83),
                   '3min': dict(min_lift=0.10, min_days=5, min_cov=0.25, min_lead=84)}, make=make)


def zone_rule(e, w):
    """inside the fence (23 <= ws60r <= 77): trough only if ws60r > 50, peak only if ws60r < 50; past the fence: all."""
    z = w[e['k']]
    if 23 <= z <= 77:
        return (e['t'] == 'T' and z > 50) or (e['t'] == 'P' and z < 50)
    return True


# ------------------------------------------------------------------ idea 18
def i18():
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: zone_rule(e, w), d)
    return dict(idea='ws60r zone rule on ws15r extrema: while ws60r is inside the fence (23..77) a ws15r trough counts '
                     'only if ws60r is over 50 and a peak only if ws60r is under 50; while ws60r is past the fence '
                     '(under 23 or over 77) every ws15r extremum counts. Steered by the idea 17 breakdown (in-sample).',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A,
                condition='23 <= ws60r[known] <= 77: trough if ws60r > 50 -> over77, peak if ws60r < 50 -> under23; '
                          'ws60r[known] < 23 or > 77: every trough -> over77, every peak -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.70, days held >= 5 of 7, events predicted >= 35%, and '
                       'fresh-event median lead >= 200 min. Base = every ws15r extremum by Rule A.',
                Y=dict(min_prec=0.70, min_days=5, min_cov=0.35, min_fresh_lead=200), make=make)


def zone_on(line):
    def make(d, k):
        w = d['ws60r']
        ext = A.ext_A(d[line], A.L2h(k))
        return preds_of(ext, lambda e: zone_rule(e, w), d)
    return make


# ------------------------------------------------------------------ idea 19
def i19():
    return dict(idea='Idea 18 zone rule on ws10r extrema (is the zone rule general, or a ws15r fit?).',
                lines=['ws10r', 'ws60r'], extremum_rule=RULE_A,
                condition='23 <= ws60r[known] <= 77: ws10r trough if ws60r > 50 -> over77, peak if ws60r < 50 -> '
                          'under23; ws60r[known] < 23 or > 77: every ws10r trough -> over77, peak -> under23. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 5 of 7, events predicted >= 35%. '
                       'Base = every ws10r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.35), make=zone_on('ws10r'))


def zone_rule30(e, w, m):
    """idea 18 zone rule, but past the fence an opposite-side extremum (trough with ws60r < 23, peak with ws60r > 77)
    counts only if ws30r is past the same fence at the known row."""
    z = w[e['k']]
    if 23 <= z <= 77:
        return (e['t'] == 'T' and z > 50) or (e['t'] == 'P' and z < 50)
    if z < 23:
        return e['t'] == 'P' or m[e['k']] < 23
    return e['t'] == 'T' or m[e['k']] > 77


# ------------------------------------------------------------------ idea 20
def i20():
    def make(d, k):
        w, m = d['ws60r'], d['ws30r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: zone_rule30(e, w, m), d)
    return dict(idea='Idea 18 plus ws30r past the fence: while ws60r is under 23 a ws15r trough counts only if ws30r is '
                     'also under 23 (peaks always count); while ws60r is over 77 a ws15r peak counts only if ws30r is '
                     'also over 77 (troughs always count); inside the fence the side of 50 as in idea 18.',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A,
                condition='inside 23..77: trough if ws60r > 50, peak if ws60r < 50; ws60r < 23: peak, or trough with '
                          'ws30r < 23; ws60r > 77: trough, or peak with ws30r > 77. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= idea 18 + 0.03 (0.748 / 0.738), days held >= 6 of 7, '
                       'events predicted >= 35%, fresh median lead >= 200 min.',
                Y={'1min': dict(min_prec=0.748, min_days=6, min_cov=0.35, min_fresh_lead=200),
                   '3min': dict(min_prec=0.738, min_days=6, min_cov=0.35, min_fresh_lead=200)}, make=make)


RULE_C = ('Rule C: as Rule A, but a trough that went under 23 is known at the first cross back over 23 (prev <= 23 < '
          'this row) after the cross under 50; a peak that went over 77 is known at the first cross back under 77. '
          'Extremum = lowest (highest) row over the 2 hour lookback and after the last opposite extremum. Otherwise '
          'known at the cross of 50. One trough per cross under 50, one peak per cross over 50.')


# ------------------------------------------------------------------ idea 21
def i21():
    def make(d, k):
        w, m = d['ws60r'], d['ws30r']
        ext = A.ext_C(d['ws15r'], A.L2h(k))
        return preds_of(ext, lambda e: zone_rule30(e, w, m), d)
    return dict(idea='Idea 20 with Rule C (a ws15r trough under 23 is known at its cross back over 23, a peak over 77 at '
                     'its cross back under 77) to know the extremum earlier.',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_C,
                condition='idea 20 condition, read at the Rule C known row. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.75, days held >= 6 of 7, events predicted >= 35%, median '
                       'lead > idea 20 (100 / 93 min) and fresh median lead >= idea 20 (240 / 262.5 min).',
                Y={'1min': dict(min_prec=0.75, min_days=6, min_cov=0.35, min_lead=100.5, min_fresh_lead=240),
                   '3min': dict(min_prec=0.75, min_days=6, min_cov=0.35, min_lead=93.5, min_fresh_lead=262.5)}, make=make)


def union_zone30(lines):
    def make(d, k):
        w, m = d['ws60r'], d['ws30r']
        P, B = [], []
        for ln in lines:
            p, b = preds_of(A.ext_A(d[ln], A.L2h(k)), lambda e: zone_rule30(e, w, m), d)
            P += p; B += b
        return sorted(set(P)), sorted(set(B))
    return make


# ------------------------------------------------------------------ idea 22
def i22():
    return dict(idea='Idea 20 rule on the union of ws15r and ws30r extrema: an extremum of either line that passes the '
                     'idea 20 condition is a prediction.',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' Applied to ws15r and to ws30r.',
                condition='idea 20 condition on each ws15r and each ws30r extremum. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.75, days held >= 6 of 7, events predicted > idea 20 '
                       '(31 / 29), fresh median lead >= 240 / 262.5 min.',
                Y={'1min': dict(min_prec=0.75, min_days=6, min_cov=32 / 72, min_fresh_lead=240),
                   '3min': dict(min_prec=0.75, min_days=6, min_cov=30 / 56, min_fresh_lead=262.5)},
                make=union_zone30(['ws15r', 'ws30r']))


# ------------------------------------------------------------------ idea 23
def i23():
    def make(d, k):
        w, m = d['ws60r'], d['ws30r']
        L = A.L2h(k)
        ext = A.ext_A(d['ws15r'], L)
        e30 = A.ext_A(d['ws30r'], L); ks30 = A.index_known(e30)
        def cond(e):
            if not zone_rule30(e, w, m):
                return False
            o = A.last_of(e30, ks30, e['k'], e['t'])
            return o is not None and e['pos'] > o['pos']
        return preds_of(ext, cond, d)
    return dict(idea='Position on the x axis: idea 20, and the ws15r extremum sits LATER in time than the last ws30r '
                     'extremum of the same kind (the ws30r trough came first, then the ws15r trough).',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' Same rule for ws30r.',
                condition='idea 20 condition AND ws15r extremum row > row of the last ws30r extremum of the same kind '
                          'known at or before the ws15r known row. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= idea 20 + 0.03 (0.820 / 0.784), days held >= 6 of 7, events '
                       'predicted >= 30%.',
                Y={'1min': dict(min_prec=0.820, min_days=6, min_cov=0.30),
                   '3min': dict(min_prec=0.784, min_days=6, min_cov=0.30)}, make=make)


# ------------------------------------------------------------------ idea 24
def i24():
    return dict(idea='Idea 20 rule on ws3r extrema (ws3r is the line Joe added): an ws3r extremum that passes the idea '
                     '20 condition is a prediction.',
                lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' Applied to ws3r.',
                condition='idea 20 condition on each ws3r extremum. ' + SCORE,
                yes_if='yes if on BOTH tables: precision >= base + 0.10, days held >= 5 of 7, events predicted >= 35%, '
                       'fresh median lead >= 200 min. Base = every ws3r extremum by Rule A.',
                Y=dict(min_lift=0.10, min_days=5, min_cov=0.35, min_fresh_lead=200), make=union_zone30(['ws3r']))


# ------------------------------------------------------------------ idea 25
def i25():
    def make(d, k):
        w, m = d['ws60r'], d['ws30r']
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        def cond(e):
            if not zone_rule30(e, w, m):
                return False
            if 23 <= w[e['k']] <= 77:
                return (e['t'] == 'T' and e['v'] > 23) or (e['t'] == 'P' and e['v'] < 77)
            return True
        return preds_of(ext, cond, d)
    return dict(idea='Idea 20 plus depth inside the fence: while ws60r is 23..77 only a ws15r trough that stayed over 23 '
                     '(ws60r > 50) or a ws15r peak that stayed under 77 (ws60r < 50) counts; past the fence as idea 20. '
                     'Steered by the idea 17 breakdown (in-sample).',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A,
                condition='idea 20 condition AND, when 23 <= ws60r[known] <= 77, trough value > 23 / peak value < 77. '
                          + SCORE,
                yes_if='yes if on BOTH tables: precision >= 0.83, days held >= 6 of 7, events predicted >= 30%, '
                       'fresh median lead >= 200 min.',
                Y=dict(min_prec=0.83, min_days=6, min_cov=0.30, min_fresh_lead=200), make=make)


if __name__ == '__main__':
    n = int(sys.argv[1])
    spec = globals()['i%d' % n]()
    A.run(n, spec['idea'], spec['lines'], spec['extremum_rule'], spec['condition'], spec['yes_if'], spec['Y'],
          spec['make'], write='--dry' not in sys.argv)
