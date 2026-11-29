"""agent04 ideas, sitting 3 (ledger 51-75). Run: python3 ideas3.py N [--dry].
Events = data.py default (50-crossed, 17 per table). Base = every extremum of the trigger line(s) by the same extremum
rule and the same scoring, read at the same ws60r level (HIS 1129, data.base_at_level).
Most entries use S3 (a04lib.py): the S2 scoring with the ws60r swing as the horizon (stated in each entry)."""
import sys

import numpy as np

import a04lib as A
from ideas import RULE_A, RULE_C, preds_of
from ideas2 import S2, kind_of, ext_lines, union_preds, last_kind, opp, prev_opp, past_fence_cond

S3 = ('Scoring S3: a trough predicts over77, a peak predicts under23; made at the row the extremum is known. Horizon = '
      'the ws60r swing: correct if the next ws60r-to-oob (50-crossed, data.py default) is the predicted kind AND comes '
      'before ws60r\'s next cross of 50 against it after the known row (over77: before ws60r next crosses under 50; '
      'under23: before ws60r next crosses over 50). Called lead = event minus the first row of the unbroken run of '
      'correct predictions before it.')


def s3(make):
    """wrap a make(d, k) -> (preds, base) so both carry the S3 horizon."""
    def m(d, k):
        P, B = make(d, k)
        return A.with_h(d, P), A.with_h(d, B)
    return m


def known_side(d):
    w = d['ws60r']
    return lambda e: (e['t'] == 'T' and w[e['k']] > 50) or (e['t'] == 'P' and w[e['k']] < 50)


# ------------------------------------------------------------------ idea 51
def i51():
    def make(d, k):
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, known_side(d), d)
    return dict(idea='Entry 3 under the swing horizon: a ws15r trough known while ws60r is over 50 predicts over77 in '
                     'the ws60r swing it is in; a ws15r peak known while ws60r is under 50 predicts under23 in that '
                     'swing.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A + ' On ws15r.',
                condition='trough and ws60r[known row] > 50 -> over77; peak and ws60r[known row] < 50 -> under23. ' + S3,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.20, days held >= 5 of 7, events '
                       'called >= 8 of 17. Base = every ws15r extremum by Rule A, S3 scoring.',
                Y=dict(min_lift=0.20, min_days=5, min_called=8), make=s3(make), show_events=True)


def gate_last(d, cond=None):
    """kind gate (idea 26): the extremum is of the kind opposite to the last ws60r-to-oob at or before its known row."""
    import data as D
    lk = last_kind(d, D.events(d))
    return lambda e: lk[e['k']] != '' and kind_of(e) == opp(lk[e['k']]) and (cond is None or cond(e))


# ------------------------------------------------------------------ idea 52
def i52():
    def make(d, k):
        ext = A.ext_A(d['ws15r'], A.L2h(k))
        return preds_of(ext, gate_last(d, known_side(d)), d)
    return dict(idea='Idea 51 plus the kind of the last ws60r-to-oob: a ws15r trough known while ws60r is over 50 and '
                     'after an under23 predicts over77 in that ws60r swing; a ws15r peak known while ws60r is under 50 '
                     'and after an over77 predicts under23 in that swing.',
                lines=['ws15r', 'ws60r'], extremum_rule=RULE_A + ' On ws15r.',
                condition='trough, ws60r[known row] > 50, last ws60r-to-oob at or before the known row = under23 -> '
                          'over77; peak, ws60r[known row] < 50, last = over77 -> under23. ' + S3,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 5 of 7, events '
                       'called >= 8 of 17. Base = every ws15r extremum by Rule A, S3 scoring.',
                Y=dict(min_lift=0.25, min_days=5, min_called=8), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 53
def i53():
    def make(d, k):
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d, known_side(d)))
    return dict(idea='Idea 52 on the union of the five lines: a trough of any of ws3r, ws5r, ws10r, ws15r, ws30r known '
                     'while ws60r is over 50 and after an under23 predicts over77 in that ws60r swing; mirror for peaks.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough, ws60r[known row] > 50, last ws60r-to-oob = under23 -> over77; any-line peak, '
                          'ws60r[known row] < 50, last = over77 -> under23 (one prediction per known row and kind). ' + S3,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, days held >= 6 of 7, events '
                       'called >= 12 of 17. Base = every extremum of the five lines by Rule A, S3 scoring.',
                Y=dict(min_lift=0.25, min_days=6, min_called=12), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 54
def i54():
    def make(d, k):
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d))
    return dict(idea='Idea 53 without the ws60r side of 50: a trough of any of the five lines known after an under23 '
                     'predicts over77 in ws60r\'s current swing if ws60r is over 50, or its next swing over 50 if ws60r is '
                     'under 50; mirror for peaks after an over77.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough, last ws60r-to-oob = under23 -> over77; any-line peak, last = over77 -> '
                          'under23 (one prediction per known row and kind). ' + S3,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, events called >= 14 of 17, median '
                       'called lead > idea 53 (84 min on both tables).',
                Y=dict(min_lift=0.25, min_called=14, min_called_lead=84.01), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 55
def i55():
    def make(d, k):
        return union_preds(ext_lines(d, k, A.LINES5), past_fence_cond(d['ws60r']))
    return dict(idea='Idea 33 (sitting 2 top 1) under the swing horizon: a trough of any of the five lines known while '
                     'ws60r is under 23 predicts over77 in ws60r\'s next swing over 50; a peak of any of them known while '
                     'ws60r is over 77 predicts under23 in ws60r\'s next swing under 50.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough and ws60r[known row] < 23 -> over77; any-line peak and ws60r[known row] > 77 '
                          '-> under23 (one prediction per known row and kind). ' + S3,
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.30, events called >= 12 of 17, median '
                       'called lead >= idea 54 (417 min on 1min, 399 on 3min).',
                Y={'1min': dict(min_lift=0.30, min_called=12, min_called_lead=417),
                   '3min': dict(min_lift=0.30, min_called=12, min_called_lead=399)}, make=s3(make), show_events=True)


def swing_start_on_seam(d):
    """per row: True if ws60r's last cross of 50 at or before the row (either direction) is on a row that holds a ws60
    seam (data.seam_in_row(d, 60): a seam hh:00:00 falls between the previous row's read and this row's)."""
    import data as D
    x = d['ws60r']; sm = D.seam_in_row(d, 60)
    out = np.zeros(len(x), bool); cur = False
    for i in range(1, len(x)):
        if (x[i - 1] <= 50 < x[i]) or (x[i - 1] >= 50 > x[i]):
            cur = bool(sm[i])
        out[i] = cur
    return out


# ------------------------------------------------------------------ idea 56
def i56():
    def make(d, k):
        ss = swing_start_on_seam(d)
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d, lambda e: known_side(d)(e) and ss[e['k']]))
    return dict(idea='The seam jump on ws60r (HIS 1129): idea 53, and the cross of 50 that started ws60r\'s current swing '
                     'is on a ws60 seam row. A trough of any of the five lines known while ws60r is over 50, after an '
                     'under23, in a swing whose cross over 50 came on a ws60 seam row, predicts over77 in that swing; '
                     'mirror for peaks.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='idea 53 condition AND ws60r\'s last cross of 50 at or before the known row is on a row holding '
                          'a ws60 seam (data.seam_in_row(d, 60)). ' + S3,
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 10 of 17, days held >= 5 of 7.',
                Y=dict(min_prec=0.95, min_called=10, min_days=5), make=s3(make), show_events=True)


S3S = ('Scoring S3s: as S3, but the horizon is ws60r\'s next cross of 50 against the predicted kind ON a row holding a '
       'ws60 seam (data.seam_in_row(d, 60)); a cross of 50 off the seam does not end it.')


def s3s(make):
    def m(d, k):
        P, B = make(d, k)
        return A.with_h_seam(d, P), A.with_h_seam(d, B)
    return m


# ------------------------------------------------------------------ idea 57
def i57():
    def make(d, k):
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d))
    return dict(idea='The seam jump read on the horizon: idea 54 (a trough of any of the five lines known after an '
                     'under23 -> over77; mirror) with the swing horizon ended only by a ws60r cross of 50 on a ws60 seam '
                     'row (HIS 1129: the seam shows the line\'s intent; a cross of 50 between seams does not end the swing).',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough, last ws60r-to-oob = under23 -> over77; any-line peak, last = over77 -> '
                          'under23. ' + S3S, scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.30, events called >= 14 of 17, median '
                       'called lead >= idea 54 (417 min on 1min, 399 on 3min). Base = every extremum of the five lines, '
                       'S3s scoring.',
                Y={'1min': dict(min_lift=0.30, min_called=14, min_called_lead=417),
                   '3min': dict(min_lift=0.30, min_called=14, min_called_lead=399)}, make=s3s(make), show_events=True)


# ------------------------------------------------------------------ idea 58
def i58():
    def make(d, k):
        ss = swing_start_on_seam(d); w = d['ws60r']; pf = past_fence_cond(w); ks = known_side(d)
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d, lambda e: pf(e) or (ks(e) and ss[e['k']])))
    return dict(idea='Idea 55 OR idea 56: a trough of any of the five lines known after an under23 predicts over77 when '
                     'ws60r is still under 23, or when ws60r is over 50 in a swing whose cross over 50 came on a ws60 seam '
                     'row; mirror for peaks. (The far-fence part reaches far; the seam part covers the events whose '
                     'stretch held a failed swing.)',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='last ws60r-to-oob = under23 AND any-line trough AND (ws60r[known] < 23 OR (ws60r[known] > 50 '
                          'AND ws60r\'s last cross of 50 is on a ws60 seam row)) -> over77; mirror. ' + S3,
                yes_if='yes if on BOTH tables: precision >= idea 54 + 0.10 (0.839 on 1min, 0.833 on 3min), events called '
                       '>= 14 of 17, days held >= 6 of 7.',
                Y={'1min': dict(min_prec=0.839, min_called=14, min_days=6),
                   '3min': dict(min_prec=0.833, min_called=14, min_days=6)}, make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 59
def i59():
    def make(d, k):
        w = d['ws60r']; pf = past_fence_cond(w); ks = known_side(d)
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d, lambda e: pf(e) or ks(e)))
    return dict(idea='Idea 55 OR idea 53, i.e. idea 54 without the middle zone: a trough of any of the five lines known '
                     'after an under23 predicts over77 when ws60r is under 23 or over 50 at the known row (not when ws60r '
                     'is 23..50); mirror for peaks (ws60r over 77 or under 50, not 50..77).',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='last ws60r-to-oob = under23 AND any-line trough AND (ws60r[known] < 23 OR ws60r[known] > 50) '
                          '-> over77; last = over77 AND any-line peak AND (ws60r[known] > 77 OR ws60r[known] < 50) -> '
                          'under23. ' + S3,
                yes_if='yes if on BOTH tables: precision >= idea 54 + 0.10 (0.839 on 1min, 0.833 on 3min), events called '
                       '>= 14 of 17, median called lead >= 0.9 x idea 54 (375 min on 1min, 359 on 3min).',
                Y={'1min': dict(min_prec=0.839, min_called=14, min_called_lead=375),
                   '3min': dict(min_prec=0.833, min_called=14, min_called_lead=359)}, make=s3(make), show_events=True)


def fence_state(d, k, ln, lo=23, hi=77):
    """per row: 'T' if the last extremum of line ln (Rule A) known at or before the row that went past a fence is a
    trough <= lo, 'P' if it is a peak >= hi, '' if none yet."""
    ext = A.ext_A(d[ln], A.L2h(k))
    st = np.array([''] * len(d[ln]), dtype=object)
    for e in ext:
        if (e['t'] == 'T' and e['v'] <= lo) or (e['t'] == 'P' and e['v'] >= hi):
            st[e['k']:] = e['t']
    return st


# ------------------------------------------------------------------ idea 60
def i60():
    def make(d, k):
        st = fence_state(d, k, 'ws30r')
        return union_preds(ext_lines(d, k, A.LINES5), lambda e: st[e['k']] == e['t'])
    return dict(idea='Other lines only, the kind of ws30r\'s last extremum past a fence: when the last ws30r extremum '
                     'that went past a fence (trough <= 23 or peak >= 77, known at or before the row) is a trough, a '
                     'trough of any of the five lines predicts over77; when it is a peak, a peak of any of them predicts '
                     'under23.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough and last ws30r fence extremum = trough (<= 23) -> over77; any-line peak and '
                          'last ws30r fence extremum = peak (>= 77) -> under23. ' + S2,
                scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.25, events called >= 12 of 17, days '
                       'held >= 6 of 7. Base = every extremum of the five lines by Rule A, S2.',
                Y=dict(min_lift=0.25, min_called=12, min_days=6), make=make, show_events=True)


# ------------------------------------------------------------------ idea 61
def i61():
    def make(d, k):
        s15 = fence_state(d, k, 'ws15r'); s30 = fence_state(d, k, 'ws30r')
        return union_preds(ext_lines(d, k, A.LINES5), lambda e: s30[e['k']] == e['t'] and s15[e['k']] == e['t'])
    return dict(idea='Other lines only, two lines\' last extremum past a fence agree: idea 60, and the last ws15r '
                     'extremum past a fence is of the same kind as ws30r\'s (both troughs <= 23 -> any-line trough '
                     'predicts over77; both peaks >= 77 -> any-line peak predicts under23).',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough and the last fence extremum of ws30r AND of ws15r are troughs (<= 23) -> '
                          'over77; any-line peak and both are peaks (>= 77) -> under23. ' + S2,
                scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= idea 60 + 0.10 (0.798 on 1min, 0.792 on 3min), events called '
                       '>= 10 of 17, days held >= 6 of 7.',
                Y={'1min': dict(min_prec=0.798, min_called=10, min_days=6),
                   '3min': dict(min_prec=0.792, min_called=10, min_days=6)}, make=make, show_events=True)


def prev_same(ext):
    """for each extremum: the extremum of the same kind just before it in the Rule A list (None if none)."""
    last, out = {'T': None, 'P': None}, []
    for e in ext:
        out.append(last[e['t']]); last[e['t']] = e
    return out


# ------------------------------------------------------------------ idea 62
def i62():
    def make(d, k):
        ext = A.ext_A(d['ws30r'], A.L2h(k)); ps = prev_same(ext)
        P, B = [], []
        for e, q in zip(ext, ps):
            B.append((e['k'], kind_of(e)))
            if q is not None and ((e['t'] == 'T' and e['v'] > q['v']) or (e['t'] == 'P' and e['v'] < q['v'])):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Other lines only, the depth of ws30r\'s trough against its previous trough: a ws30r trough higher '
                     'than the previous ws30r trough predicts over77; a ws30r peak lower than the previous ws30r peak '
                     'predicts under23.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r; previous = the ws30r extremum of the same kind just '
                                                        'before it in the Rule A list.',
                condition='ws30r trough value > previous ws30r trough value -> over77; ws30r peak value < previous ws30r '
                          'peak value -> under23. ' + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.20, events called >= 8 of 17, days '
                       'held >= 5 of 7. Base = every ws30r extremum by Rule A, S2.',
                Y=dict(min_lift=0.20, min_called=8, min_days=5), make=make, show_events=True)


RULE_S = ('Rule S (the seam jump, HIS 1129): after a cross under 50 the line looks for a trough; it is known at the first '
          'row read 5..10 min after a seam of the line\'s own TF where the line is above its value at that seam\'s first '
          'row (post-seam direction up). Trough = the lowest row over the 2 hour lookback and after the last extremum. '
          'If the line crosses back over 50 first, known at that cross (Rule A). One trough per cross under 50; mirror '
          'for peaks (post-seam direction down).')


# ------------------------------------------------------------------ idea 63
def i63():
    def make(d, k):
        ext = A.ext_S(d, 'ws30r', A.L2h(k)); po = prev_opp(ext)
        P, B = [], []
        for e, q in zip(ext, po):
            B.append((e['k'], kind_of(e)))
            if q is not None and ((e['t'] == 'T' and e['v'] <= 23 and q['v'] < 77) or
                                  (e['t'] == 'P' and e['v'] >= 77 and q['v'] > 23)):
                P.append((e['k'], kind_of(e)))
        return P, B
    return dict(idea='Idea 34 (ws30r trough <= 23 whose previous peak stayed under 77 -> over77; mirror) with the '
                     'extremum known by the seam jump (Rule S): the ws30r trough is known 5..10 min after a ws30 seam '
                     'once ws30r rises from its post-seam value.',
                lines=['ws30r'], extremum_rule=RULE_S + ' On ws30r (seams every 30 min from midnight).',
                condition='ws30r trough <= 23 and previous ws30r peak < 77 -> over77; ws30r peak >= 77 and previous ws30r '
                          'trough > 23 -> under23. ' + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 10 of 17, median called lead > idea 34 '
                       '(394.5 min on 1min, 372 on 3min).',
                Y={'1min': dict(min_prec=0.85, min_called=10, min_called_lead=394.51),
                   '3min': dict(min_prec=0.85, min_called=10, min_called_lead=372.01)}, make=make, show_events=True)


def zone59(d):
    w = d['ws60r']; pf = past_fence_cond(w); ks = known_side(d)
    return lambda e: pf(e) or ks(e)


# ------------------------------------------------------------------ idea 64
def i64():
    def make(d, k):
        z = zone59(d); dr = A.post_seam_dir(d, 'ws60r')
        c = lambda e: z(e) and ((e['t'] == 'T' and dr[e['k']] > 0) or (e['t'] == 'P' and dr[e['k']] < 0))
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d, c))
    return dict(idea='The seam jump read on ws60r (HIS 1129): idea 59, and ws60r\'s post-seam direction points to the '
                     'predicted fence. A trough of any of the five lines (after an under23, ws60r under 23 or over 50) '
                     'predicts over77 only when ws60r, read 5..10 min after its last hh:00 seam, is above its value at '
                     'the seam\'s first row; mirror for peaks (below).',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='idea 59 condition AND ws60r post-seam direction (a04lib.post_seam_dir: sign of ws60r at the '
                          'latest row read 5..10 min after a ws60 seam minus ws60r at that seam\'s first row) = +1 for a '
                          'trough, -1 for a peak. ' + S3,
                yes_if='yes if on BOTH tables: precision >= idea 59 + 0.05 (0.892 on 1min, 0.904 on 3min), events called '
                       '>= 14 of 17, median called lead >= 0.9 x idea 59 (375 min on 1min, 359 on 3min).',
                Y={'1min': dict(min_prec=0.892, min_called=14, min_called_lead=375),
                   '3min': dict(min_prec=0.904, min_called=14, min_called_lead=359)}, make=s3(make), show_events=True)


def last_type(d, k, ln):
    """per row: 'T' / 'P' = the kind of line ln's last Rule A extremum known at or before the row ('' before any)."""
    st = np.array([''] * len(d[ln]), dtype=object)
    for e in A.ext_A(d[ln], A.L2h(k)):
        st[e['k']:] = e['t']
    return st


# ------------------------------------------------------------------ idea 65
def i65():
    def make(d, k):
        lt = {ln: last_type(d, k, ln) for ln in A.LINES5}
        allsame = lambda e: all(lt[ln][e['k']] == e['t'] for ln in A.LINES5)
        return union_preds(ext_lines(d, k, A.LINES5), allsame)
    return dict(idea='Other lines only, the five lines in the same phase on the x axis: a trough of any line predicts '
                     'over77 when, at its known row, the last extremum of EVERY one of ws3r, ws5r, ws10r, ws15r, ws30r is '
                     'a trough; a peak predicts under23 when every line\'s last extremum is a peak.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough and the last Rule A extremum of all five lines (known at or before the row) '
                          'is a trough -> over77; mirror with peaks -> under23. ' + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.20, events called >= 8 of 17, days '
                       'held >= 5 of 7. Base = every extremum of the five lines by Rule A, S2.',
                Y=dict(min_lift=0.20, min_called=8, min_days=5), make=make, show_events=True)


def fence_single(n, ln):
    def make(d, k):
        return union_preds(ext_lines(d, k, [ln]), past_fence_cond(d['ws60r']))
    return dict(idea='Idea 33 (ws60r still past the fence) on %s alone: a %s trough known while ws60r is under 23 '
                     'predicts over77; a %s peak known while ws60r is over 77 predicts under23.' % (ln, ln, ln),
                lines=[ln, 'ws60r'], extremum_rule=RULE_A + ' On %s.' % ln,
                condition='%s trough and ws60r[known row] < 23 -> over77; %s peak and ws60r[known row] > 77 -> '
                          'under23. ' % (ln, ln) + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 12 of 17, median called lead >= 450 '
                       'min (entry 10 rescored, ws15r: 452 / 450). Base = every %s extremum by Rule A, S2.' % ln,
                Y=dict(min_prec=0.95, min_called=12, min_called_lead=450), make=make, show_events=True)


# ------------------------------------------------------------------ ideas 66-68
def i66():
    return fence_single(66, 'ws30r')


def i67():
    return fence_single(67, 'ws5r')


def i68():
    return fence_single(68, 'ws10r')


# ------------------------------------------------------------------ idea 69
def i69():
    def make(d, k):
        ext = A.ext_S(d, 'ws10r', A.L2h(k))
        return preds_of(ext, past_fence_cond(d['ws60r']), d)
    return dict(idea='Idea 68 with the ws10r extremum known by the seam jump (Rule S): a ws10r trough known 5..10 min '
                     'after a ws10 seam once ws10r rises from its post-seam value, while ws60r is under 23, predicts '
                     'over77; mirror for peaks while ws60r is over 77.',
                lines=['ws10r', 'ws60r'], extremum_rule=RULE_S + ' On ws10r (seams every 10 min from midnight).',
                condition='ws10r trough (Rule S) and ws60r[known row] < 23 -> over77; ws10r peak (Rule S) and '
                          'ws60r[known row] > 77 -> under23. ' + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 12 of 17, median called lead > idea 68 '
                       '(536.5 min on 1min, 535.5 on 3min). Base = every ws10r extremum by Rule S, S2.',
                Y={'1min': dict(min_prec=0.95, min_called=12, min_called_lead=536.51),
                   '3min': dict(min_prec=0.95, min_called=12, min_called_lead=535.51)}, make=make, show_events=True)


def ext_mixed(d, k, seam_lines=('ws10r', 'ws15r', 'ws30r'), lines=A.LINES5):
    """Rule S on the seam_lines, Rule A on the other lines; each extremum tagged with its line."""
    out = []
    for ln in lines:
        ex = A.ext_S(d, ln, A.L2h(k)) if ln in seam_lines else A.ext_A(d[ln], A.L2h(k))
        for e in ex:
            e = dict(e); e['ln'] = ln; out.append(e)
    return out


# ------------------------------------------------------------------ idea 70
def i70():
    def make(d, k):
        return union_preds(ext_mixed(d, k), past_fence_cond(d['ws60r']))
    return dict(idea='Idea 33 with the seam jump on the slower lines: the five-line ws60r-past-the-fence rule, with the '
                     'ws10r, ws15r and ws30r extrema known by Rule S (5..10 min after their own seam, once the post-seam '
                     'direction turns) and the ws3r and ws5r extrema by Rule A (their bars are 3 and 5 min long, so a '
                     'read 5..10 min after their seam is not inside the bar).',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
                extremum_rule=RULE_S + ' On ws10r, ws15r, ws30r. ' + RULE_A + ' On ws3r, ws5r.',
                condition='any-line trough and ws60r[known row] < 23 -> over77; any-line peak and ws60r[known row] > 77 '
                          '-> under23 (one prediction per known row and kind). ' + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead > idea 33 '
                       '(536 min on 1min, 534 on 3min).',
                Y={'1min': dict(min_prec=0.95, min_called=15, min_called_lead=536.01),
                   '3min': dict(min_prec=0.95, min_called=15, min_called_lead=534.01)}, make=make, show_events=True)


S4 = ('Scoring S4: a trough predicts over77, a peak predicts under23; made at the row the extremum is known. Horizon = '
      'the next ws60 seam: correct if the next ws60r-to-oob is the predicted kind AND comes at or before the first row '
      'after the known row that holds a ws60 seam (data.seam_in_row(d, 60)), i.e. in the current ws60 bar or on the next '
      'seam\'s jump.')


def s4(make):
    def m(d, k):
        P, B = make(d, k)
        return A.with_h_nextseam(d, P), A.with_h_nextseam(d, B)
    return m


# ------------------------------------------------------------------ idea 71
def i71():
    def make(d, k):
        dr = A.post_seam_dir(d, 'ws60r'); ks = known_side(d)
        c = lambda e: ks(e) and ((e['t'] == 'T' and dr[e['k']] > 0) or (e['t'] == 'P' and dr[e['k']] < 0))
        return union_preds(ext_lines(d, k, A.LINES5), gate_last(d, c))
    return dict(idea='Timing to the ws60 bar (the seam jump, HIS 1129): a trough of any of the five lines known after an '
                     'under23, while ws60r is over 50 and ws60r\'s post-seam direction in its current bar is up, predicts '
                     'the over77 at or before the next ws60 seam; mirror for peaks.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='last ws60r-to-oob = under23, any-line trough, ws60r[known] > 50, ws60r post-seam direction = +1 '
                          '-> over77 by the next ws60 seam row; mirror -> under23. ' + S4, scoring='S4 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.15, events called >= 6 of 17, days '
                       'held >= 4 of 7. Base = every extremum of the five lines by Rule A, S4.',
                Y=dict(min_lift=0.15, min_called=6, min_days=4), make=s4(make), show_events=True)


def fence_pair(n, lines, why, Y):
    def make(d, k):
        return union_preds(ext_lines(d, k, lines), past_fence_cond(d['ws60r']))
    nm = ' + '.join(lines)
    return dict(idea='Idea 33 (ws60r still past the fence) on %s: a trough of either line known while ws60r is under 23 '
                     'predicts over77; a peak of either known while ws60r is over 77 predicts under23. %s' % (nm, why),
                lines=list(lines) + ['ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='trough of %s and ws60r[known row] < 23 -> over77; peak and ws60r[known row] > 77 -> under23 '
                          '(one prediction per known row and kind). ' % nm + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= %d of 17, median called lead >= %s min.'
                       % (Y['min_called'], Y['min_called_lead']),
                Y=Y, make=make, show_events=True)


# ------------------------------------------------------------------ idea 72
def i72():
    return fence_pair(72, ['ws5r', 'ws30r'], 'A fast line for the early call and the slowest line, which alone called '
                      '2026-10-03 14:00:00 (idea 66); ws5r alone missed it (idea 67).',
                      dict(min_prec=0.95, min_called=14, min_called_lead=450))


# ------------------------------------------------------------------ idea 73
def i73():
    return fence_pair(73, ['ws3r', 'ws5r'], 'The two fastest lines (13 events called each, ideas 36 and 67): does the '
                      'pair call more than either alone?', dict(min_prec=0.95, min_called=14, min_called_lead=500))


def seam_value(d, ln='ws60r'):
    """per row: line ln's value at the last row at or before it that holds a seam of ln's own TF (its post-jump read)."""
    import data as D
    x = d[ln]; sm = D.seam_in_row(d, A.TFMIN[ln])
    out = np.full(len(x), np.nan); cur = np.nan
    for i in range(len(x)):
        if sm[i]:
            cur = x[i]
        out[i] = cur
    return out


# ------------------------------------------------------------------ idea 74
def i74():
    def make(d, k):
        sv = seam_value(d)
        c = lambda e: (e['t'] == 'T' and sv[e['k']] < 23) or (e['t'] == 'P' and sv[e['k']] > 77)
        return union_preds(ext_lines(d, k, A.LINES5), c)
    return dict(idea='Idea 33 with ws60r read on its seam (HIS 1129 seam jump): a trough of any of the five lines '
                     'predicts over77 when ws60r\'s value at its last ws60 seam row (hh:00, the post-jump read) is under '
                     '23; a peak predicts under23 when that seam value is over 77. Between seams the emerging drift is '
                     'not read.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough and ws60r[last ws60 seam row at or before the known row] < 23 -> over77; '
                          'any-line peak and that value > 77 -> under23. ' + S2, scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead >= idea '
                       '33 (536 min on 1min, 534 on 3min).',
                Y={'1min': dict(min_prec=0.95, min_called=15, min_called_lead=536),
                   '3min': dict(min_prec=0.95, min_called=15, min_called_lead=534)}, make=make, show_events=True)


# ------------------------------------------------------------------ idea 75
def i75():
    return fence_pair(75, ['ws3r', 'ws30r'], 'The fastest line with the slowest line: idea 72 with ws3r in place of '
                      'ws5r (ws3r alone: idea 36, 13 called, lead 595 / 534).',
                      dict(min_prec=0.95, min_called=14, min_called_lead=500))


if __name__ == '__main__':
    n = int(sys.argv[1])
    A.run3(n, globals()['i%d' % n](), write='--dry' not in sys.argv)
