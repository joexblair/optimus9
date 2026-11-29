"""agent04 ideas, sitting 4 (ledger 76-100). Run: python3 ideas4.py N [--dry].
Events = data.py default (50-crossed, 17 per table). Base = every extremum of the trigger line(s) by the same extremum
rule and the same scoring, read at the same ws60r level (HIS 1129, data.base_at_level).
Each entry names its scoring: S2 (lasts until the next ws60r-to-oob), S3 (the ws60r swing horizon), S3s (the swing
horizon ended only by a cross of 50 on a ws60 seam row). All three are defined in a04lib.py / ideas3.py."""
import sys

import numpy as np

import a04lib as A
from ideas import RULE_A, preds_of
from ideas2 import S2, kind_of, ext_lines, union_preds, last_kind, opp, past_fence_cond
from ideas3 import S3, S3S, s3, s3s, known_side, gate_last

L5 = list(A.LINES5)
ALL6 = L5 + ['ws60r']


def stretch_start(d):
    """per row: the row of ws60r's last cross of 50 at or before it (either direction); -1 before the first."""
    w = d['ws60r']; out = np.full(len(w), -1, int); c = -1
    for i in range(len(w)):
        if i >= 1 and ((w[i - 1] <= 50 < w[i]) or (w[i - 1] >= 50 > w[i])):
            c = i
        out[i] = c
    return out


def diag(make, k, feats):
    """print correct / wrong counts of a rule's predictions split by a feature function f(d, row, kind) -> label."""
    d, ev = A.load2(k)
    P, _ = make(d, k)
    evi = np.array([e['i'] for e in ev], int); evk = [e['kind'] for e in ev]
    tab = {}
    for p in P:
        if not d['in_window'][p[0]]:
            continue
        ok, j = A._resolve(d, evi, evk, p)
        if ok is None:
            continue
        lab = feats(d, p[0], p[1])
        t = tab.setdefault(lab, [0, 0]); t[1] += 1; t[0] += int(ok)
    for lab in sorted(tab, key=str):
        print('  %s: %d/%d' % (lab, tab[lab][0], tab[lab][1]))


def s3_rule(n, idea, cond_text, extra, yes_text, Y, lines=None, scoring='S3', wrap=None):
    """idea 53 (kind gate + ws60r on the event's side of 50, five lines, Rule A) AND extra(d, k) -> f(e)."""
    lines = L5 if lines is None else lines
    def make(d, k):
        f = extra(d, k)
        return union_preds(ext_lines(d, k, lines), gate_last(d, lambda e: known_side(d)(e) and f(e)))
    w = s3 if wrap is None else wrap
    sc = S3 if scoring == 'S3' else S3S
    return dict(idea=idea, lines=list(lines) + ['ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='any-line trough, ws60r[known row] > 50, last ws60r-to-oob = under23 -> over77; any-line peak, '
                          'ws60r[known row] < 50, last = over77 -> under23 (one prediction per known row and kind); AND '
                          + cond_text + ' ' + sc, scoring=scoring + ' (a04lib.py)',
                yes_if=yes_text, Y=Y, make=w(make), show_events=True)


# ------------------------------------------------------------------ idea 76
def i76():
    def extra(d, k):
        w = d['ws60r']
        return lambda e: (w[e['k']] > 60) if e['t'] == 'T' else (w[e['k']] < 40)
    return s3_rule(76, 'Idea 53 with ws60r at least 10 points past 50 on the event side: a trough of any of the five lines '
                   'known while ws60r is over 60, after an under23, predicts over77 in that ws60r swing; a peak known '
                   'while ws60r is under 40, after an over77, predicts under23 in that swing. Steered by a split of idea '
                   '53\'s rows by ws60r\'s distance from 50 (in-sample: >= 10 points 49/49 and 48/48).',
                   'ws60r[known row] > 60 for a trough, < 40 for a peak.',
                   extra, 'yes if on BOTH tables: precision >= 0.95, events called >= 12 of 17, median called lead >= '
                   '60 min.', dict(min_prec=0.95, min_called=12, min_called_lead=60))


# ------------------------------------------------------------------ idea 77
def i77():
    def extra(d, k):
        ss = stretch_start(d); st = A.STEP[k]
        return lambda e: ss[e['k']] >= 0 and (e['k'] - ss[e['k']]) * st >= 30
    return s3_rule(77, 'Idea 53 with a position on the x axis in place of a ws60r level: a trough of any of the five lines '
                   'known at least 30 min after ws60r\'s last cross of 50 (the cross over 50 that started its swing), '
                   'after an under23, while ws60r is over 50, predicts over77 in that ws60r swing; mirror for peaks. '
                   'Steered by the idea 53 split (in-sample: >= 30 min 49/50 and 46/47).',
                   'minutes from ws60r\'s last cross of 50 (either way) at or before the known row to the known row >= 30.',
                   extra, 'yes if on BOTH tables: precision >= 0.95, events called >= 12 of 17, median called lead >= '
                   '60 min.', dict(min_prec=0.95, min_called=12, min_called_lead=60))


# ------------------------------------------------------------------ idea 78
def i78():
    def extra(d, k):
        ss = stretch_start(d); st = A.STEP[k]; w = d['ws60r']
        return lambda e: ((w[e['k']] > 60) if e['t'] == 'T' else (w[e['k']] < 40)) or \
            (ss[e['k']] >= 0 and (e['k'] - ss[e['k']]) * st >= 30)
    return s3_rule(78, 'Idea 76 OR idea 77: a trough of any of the five lines, after an under23, while ws60r is over 50, '
                   'predicts over77 in that ws60r swing when EITHER ws60r is over 60 OR ws60r crossed over 50 at least '
                   '30 min before; mirror for peaks (ws60r under 40 OR under 50 for at least 30 min). 76 calls '
                   '2026-09-29 18:08:00 that 77 misses; 77 calls 10-02 14:06 and 10-03 02:01 that 76 misses.',
                   '(ws60r[known row] > 60 for a trough / < 40 for a peak) OR (minutes since ws60r\'s last cross of 50 '
                   '>= 30).', extra, 'yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called '
                   'lead >= 60 min.', dict(min_prec=0.95, min_called=15, min_called_lead=60))


def last_ext_kind_row(d, k, ln):
    """per row: (type, known row) of line ln's last Rule A extremum known at or before that row; ('', -1) before any."""
    ex = A.ext_A(d[ln], A.L2h(k)); n = len(d[ln])
    t = np.array([''] * n, dtype=object); kr = np.full(n, -1, int)
    for e in ex:
        t[e['k']:] = e['t']; kr[e['k']:] = e['k']
    return t, kr


# ------------------------------------------------------------------ idea 79
def i79():
    def extra(d, k):
        ss = stretch_start(d); t, kr = last_ext_kind_row(d, k, 'ws10r')
        return lambda e: t[e['k']] == e['t'] and kr[e['k']] >= ss[e['k']] >= 0
    return s3_rule(79, 'Idea 53 with ws10r on the x axis after ws60r: a trough of any of the five lines (after an '
                   'under23, ws60r over 50) predicts over77 in that ws60r swing only when ws10r\'s last extremum is a '
                   'trough known at or after ws60r\'s cross over 50 that started the swing (ws10r crossed over 50 after '
                   'ws60r did); mirror for peaks. Steered by a per-line split of idea 53 (in-sample: ws10r alone 18/18 and '
                   '16/16, called 13 / 12, lead 50 / 48).',
                   'ws10r\'s last Rule A extremum at or before the known row is of the same type (trough / peak) and was '
                   'known at or after ws60r\'s last cross of 50.',
                   extra, 'yes if on BOTH tables: precision >= 0.95, events called >= 14 of 17, median called lead >= '
                   '60 min.', dict(min_prec=0.95, min_called=14, min_called_lead=60))


def stretch_start_preds(d, k, cond):
    """one prediction at each ws60r cross of 50 toward the next event's side after the kind gate: a cross over 50 after
    an under23 -> over77, a cross under 50 after an over77 -> under23; kept when cond(d, row, type 'T'/'P') is True."""
    import data as D
    w = d['ws60r']; lk = last_kind(d, D.events(d)); out = []
    for i in range(1, len(w)):
        if lk[i] == 'under23' and w[i - 1] <= 50 < w[i] and cond(i, 'T'):
            out.append((i, 'over77'))
        elif lk[i] == 'over77' and w[i - 1] >= 50 > w[i] and cond(i, 'P'):
            out.append((i, 'under23'))
    return out


# ------------------------------------------------------------------ idea 80
def i80():
    import data as D
    def make(d, k):
        sm = D.seam_in_row(d, 60); t30, _ = last_ext_kind_row(d, k, 'ws30r')
        P = stretch_start_preds(d, k, lambda i, t: sm[i] and t30[i] == t)
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='The earliest row the swing horizon allows: at ws60r\'s cross over 50 after an under23, on a ws60 seam '
                     'row (the seam jump), when ws30r\'s last extremum is a trough (ws30r turned before ws60r on the x '
                     'axis), predict the over77 in that ws60r swing; mirror (cross under 50 after an over77, seam row, '
                     'ws30r\'s last extremum a peak) for the under23. Steered by a split of the 40 / 31 kind-gated ws60r '
                     'crosses of 50 (in-sample: seam + ws30r same type 10/13 and 11/14; all 15/40 and 15/31).',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r. The ws30r trough (peak) is known at or before '
                     'the ws60r cross row; the prediction is known at that ws60r cross row.',
                condition='row i: ws60r[i-1] <= 50 < ws60r[i], last ws60r-to-oob = under23, data.seam_in_row(d, 60)[i], '
                          'ws30r\'s last Rule A extremum known at or before i is a trough -> over77; mirror (cross under 50, '
                          'after over77, seam row, last ws30r extremum a peak) -> under23. ' + S3 + ' Base = every ws30r '
                          'extremum by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= level-matched base + 0.30, events called >= 8 of 17, median '
                       'called lead >= 110 min.', Y=dict(min_lift=0.30, min_called=8, min_called_lead=110),
                make=s3(make), show_events=True)


def last_ext_full(d, k, ln):
    """per row: type, value of line ln's last Rule A extremum known at or before that row."""
    ex = A.ext_A(d[ln], A.L2h(k)); n = len(d[ln])
    t = np.array([''] * n, dtype=object); v = np.full(n, np.nan)
    for e in ex:
        t[e['k']:] = e['t']; v[e['k']:] = e['v']
    return t, v


# ------------------------------------------------------------------ idea 81
def i81():
    import data as D
    def make(d, k):
        sm = D.seam_in_row(d, 60); t30, v30 = last_ext_full(d, k, 'ws30r')
        deep = lambda i, t: (v30[i] <= 23) if t == 'T' else (v30[i] >= 77)
        P = stretch_start_preds(d, k, lambda i, t: sm[i] and t30[i] == t and deep(i, t))
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Idea 80 plus the depth of ws30r\'s last extremum (his cause: the depth of a line\'s last peak or '
                     'trough): at ws60r\'s seam-row cross over 50 after an under23, when ws30r\'s last extremum is a trough '
                     'at or under 23, predict the over77 in that ws60r swing; mirror (peak at or over 77) for the under23. '
                     'Steered by idea 80\'s 3 wrongs (2 had a shallow ws30r extremum: 69.8, 25.1).',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r. Known at or before the ws60r cross row; the '
                     'prediction is known at that row.',
                condition='idea 80 condition AND the last ws30r trough <= 23 (peak >= 77). ' + S3 + ' Base = every ws30r '
                          'extremum by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 9 of 17, median called lead >= 110 min.',
                Y=dict(min_prec=0.85, min_called=9, min_called_lead=110), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 82
def i82():
    spec78, spec81 = i78(), i81()
    def make(d, k):
        P1, B1 = spec78['make'](d, k); P2, _ = spec81['make'](d, k)
        return sorted(set(P1) | set(P2)), B1
    return dict(idea='Idea 78 OR idea 81: the ceiling-lead prediction at ws60r\'s seam-row cross of 50 (idea 81, ws30r\'s '
                     'last extremum past the fence) plus the five-line extrema known later in the swing (idea 78, ws60r '
                     'over 60 / under 40 or the swing at least 30 min old). Both kind-gated, both S3.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='a prediction of idea 78 or of idea 81 (union, one per row and kind). ' + S3 + ' Base = every '
                          'extremum of the five lines by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead >= 110 min.',
                Y=dict(min_prec=0.95, min_called=15, min_called_lead=110), make=make, show_events=True)


def seam_cross_line(n, ln, why, Y):
    import data as D
    def make(d, k):
        sm = D.seam_in_row(d, 60); t_, v_ = last_ext_full(d, k, ln)
        deep = lambda i, t: (v_[i] <= 23) if t == 'T' else (v_[i] >= 77)
        P = stretch_start_preds(d, k, lambda i, t: sm[i] and t_[i] == t and deep(i, t))
        B = union_preds(ext_lines(d, k, [ln]), lambda e: True)[1]
        return P, B
    return dict(idea='Idea 81 on %s in place of ws30r: at ws60r\'s seam-row cross over 50 after an under23, when %s\'s '
                     'last extremum is a trough at or under 23, predict the over77 in that ws60r swing; mirror (peak at or '
                     'over 77) for the under23. %s' % (ln, ln, why),
                lines=[ln, 'ws60r'], extremum_rule=RULE_A + ' On %s. Known at or before the ws60r cross row; the '
                     'prediction is known at that row.' % ln,
                condition='row i: ws60r[i-1] <= 50 < ws60r[i], last ws60r-to-oob = under23, data.seam_in_row(d, 60)[i], '
                          '%s\'s last Rule A extremum known at or before i is a trough <= 23 -> over77; mirror (cross under '
                          '50, after over77, seam row, last %s extremum a peak >= 77) -> under23. ' % (ln, ln) + S3 +
                          ' Base = every %s extremum by Rule A under S3 (level-matched).' % ln,
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= %.2f, events called >= %d of 17, median called lead >= %d min.'
                       % (Y['min_prec'], Y['min_called'], Y['min_called_lead']), Y=Y, make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 83
def i83():
    return seam_cross_line(83, 'ws15r', 'Is idea 81 specific to ws30r?', dict(min_prec=0.85, min_called=9, min_called_lead=110))


def seam_rows_in_stretch(d, k, cond):
    """one prediction at the FIRST ws60 seam row of each kind-gated ws60r stretch: the first row holding a ws60 seam
    (data.seam_in_row(d, 60)) at or after ws60r's cross over 50 after an under23 while ws60r is still over 50 (mirror:
    under 50 after an over77). Kept when cond(row, type) is True. The stretch-start row itself counts if it holds the seam."""
    import data as D
    w = d['ws60r']; lk = last_kind(d, D.events(d)); sm = D.seam_in_row(d, 60); out = []; done = -1
    ss = stretch_start(d)
    for i in range(1, len(w)):
        if not sm[i] or ss[i] < 0 or ss[i] == done:
            continue
        if lk[i] == 'under23' and w[i] > 50:
            done = ss[i]
            if cond(i, 'T'):
                out.append((i, 'over77'))
        elif lk[i] == 'over77' and w[i] < 50:
            done = ss[i]
            if cond(i, 'P'):
                out.append((i, 'under23'))
    return out


# ------------------------------------------------------------------ idea 84
def i84():
    def make(d, k):
        t30, v30 = last_ext_full(d, k, 'ws30r')
        deep = lambda i, t: (v30[i] <= 23) if t == 'T' else (v30[i] >= 77)
        P = seam_rows_in_stretch(d, k, lambda i, t: t30[i] == t and deep(i, t))
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Idea 81 read at the first ws60 seam inside the swing (the seam jump: the post-jump value shows the '
                     'line\'s intent): at the first ws60 seam row where ws60r is over 50 after an under23 (in each swing '
                     'over 50), when ws30r\'s last extremum is a trough at or under 23, predict the over77 in that ws60r '
                     'swing; mirror for the under23. A swing that starts on the seam is read at its start (as idea 81); '
                     'one that starts off the seam is read at its first hh:00.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r. Known at or before the seam row; the '
                     'prediction is known at that seam row.',
                condition='row i = the first row holding a ws60 seam with ws60r[i] > 50 since ws60r\'s last cross over 50, '
                          'last ws60r-to-oob = under23, ws30r\'s last Rule A extremum a trough <= 23 -> over77; mirror '
                          '(ws60r < 50 since its last cross under 50, after over77, last ws30r extremum a peak >= 77) -> '
                          'under23. ' + S3 + ' Base = every ws30r extremum by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 12 of 17, median called lead >= 110 min.',
                Y=dict(min_prec=0.85, min_called=12, min_called_lead=110), make=s3(make), show_events=True)


def mid_seam_preds(d, k, cond):
    """a prediction at every ws60 seam row (data.seam_in_row(d, 60)) where ws60r is in the middle zone on the far side of
    50: 23 <= ws60r <= 50 after an under23 (-> over77), 50 <= ws60r <= 77 after an over77 (-> under23); kept when
    cond(row, type) is True."""
    import data as D
    w = d['ws60r']; lk = last_kind(d, D.events(d)); sm = D.seam_in_row(d, 60); out = []
    for i in range(1, len(w)):
        if not sm[i]:
            continue
        if lk[i] == 'under23' and 23 <= w[i] <= 50 and cond(i, 'T'):
            out.append((i, 'over77'))
        elif lk[i] == 'over77' and 50 <= w[i] <= 77 and cond(i, 'P'):
            out.append((i, 'under23'))
    return out


def deep30(d, k):
    t30, v30 = last_ext_full(d, k, 'ws30r')
    return lambda i, t: t30[i] == t and ((v30[i] <= 23) if t == 'T' else (v30[i] >= 77))


# ------------------------------------------------------------------ idea 85
def i85():
    def make(d, k):
        P = mid_seam_preds(d, k, deep30(d, k))
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Before ws60r crosses 50: at each ws60 seam row (hh:00) while ws60r is 23..50 after an under23, when '
                     'ws30r\'s last extremum is a trough at or under 23, predict the over77 in ws60r\'s next swing over 50; '
                     'mirror (ws60r 50..77 after an over77, ws30r\'s last extremum a peak at or over 77) for the under23. '
                     'Steered by a split of the 53 / 52 kind-gated middle-zone seam rows (in-sample: 19/22 and 18/21).',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r. Known at or before the seam row; the '
                     'prediction is known at the seam row.',
                condition='row i holds a ws60 seam, last ws60r-to-oob = under23, 23 <= ws60r[i] <= 50, ws30r\'s last Rule A '
                          'extremum at or before i is a trough <= 23 -> over77; mirror -> under23. ' + S3 + ' Base = every '
                          'ws30r extremum by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.80, events called >= 8 of 17, median called lead >= 150 min.',
                Y=dict(min_prec=0.80, min_called=8, min_called_lead=150), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 86
def i86():
    spec82, spec85 = i82(), i85()
    def make(d, k):
        P1, B1 = spec82['make'](d, k); P2, _ = spec85['make'](d, k)
        return sorted(set(P1) | set(P2)), B1
    return dict(idea='Idea 82 OR idea 85: the hh:00 reads while ws60r is still 23..50 (50..77) with ws30r\'s last extremum '
                     'past the fence (idea 85), then the seam-row cross of 50 (idea 81), then the five-line extrema later '
                     'in the swing (idea 78). All kind-gated, all S3.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='a prediction of idea 82 or of idea 85 (union, one per row and kind). ' + S3 + ' Base = every '
                          'extremum of the five lines by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.90, events called >= 15 of 17, median called lead >= 180 min.',
                Y=dict(min_prec=0.90, min_called=15, min_called_lead=180), make=make, show_events=True)


def strip_h(P):
    return [(p[0], p[1]) for p in P]


# ------------------------------------------------------------------ idea 87
def i87():
    spec86 = i86()
    def make(d, k):
        P, B = spec86['make'](d, k)
        return A.with_h_seam(d, strip_h(P)), A.with_h_seam(d, strip_h(B))
    return dict(idea='Idea 86 with the swing horizon read on the seam (S3s): the same predictions, but a ws60r cross of 50 '
                     'against the predicted kind ends the prediction only on a row holding a ws60 seam (HIS 1129: between '
                     'seams the emerging value drifts; idea 86\'s wrong at 2026-10-03 10:00:00 met a 1-row cross).',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='a prediction of idea 82 or of idea 85 (union, one per row and kind). ' + S3S + ' Base = every '
                          'extremum of the five lines by Rule A under S3s (level-matched).',
                scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead >= 200 min.',
                Y=dict(min_prec=0.95, min_called=15, min_called_lead=200), make=make, show_events=True)


# ------------------------------------------------------------------ idea 88
def i88():
    spec86 = i86()
    def make(d, k):
        P, B = spec86['make'](d, k)
        P33 = union_preds(ext_lines(d, k, L5), past_fence_cond(d['ws60r']))[0]
        P = sorted(set(strip_h(P)) | set(P33))
        return A.with_h_seam(d, P), A.with_h_seam(d, strip_h(B))
    return dict(idea='Idea 87 plus idea 33 (a trough of any of the five lines known while ws60r is still under 23; a peak '
                     'while ws60r is over 77), all under S3s: does the far-fence call keep its ~536 min lead when it must '
                     'come in the next seam-read swing?',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='a prediction of idea 82, 85 or 33 (union, one per row and kind). ' + S3S + ' Base = every '
                          'extremum of the five lines by Rule A under S3s (level-matched).',
                scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 15 of 17, median called lead >= 400 min.',
                Y=dict(min_prec=0.95, min_called=15, min_called_lead=400), make=make, show_events=True)


def chain_preds(d, k, lines):
    """the idea 88 chain on a set of lines (ws30r must be in it for the ws30r reads): far-fence (idea 33) on `lines`,
    hh:00 middle-zone reads (idea 85) and the seam-row cross of 50 (idea 81) from ws30r, and the in-swing extrema
    (idea 78) of `lines`. Returns (row, kind) without a horizon."""
    import data as D
    w = d['ws60r']; ss = stretch_start(d); st = A.STEP[k]; sm = D.seam_in_row(d, 60)
    exts = ext_lines(d, k, lines)
    P = set(union_preds(exts, past_fence_cond(w))[0])
    f78 = lambda e: ((w[e['k']] > 60) if e['t'] == 'T' else (w[e['k']] < 40)) or \
        (ss[e['k']] >= 0 and (e['k'] - ss[e['k']]) * st >= 30)
    P |= set(union_preds(exts, gate_last(d, lambda e: known_side(d)(e) and f78(e)))[0])
    if 'ws30r' in lines:
        dp = deep30(d, k)
        P |= set(mid_seam_preds(d, k, dp))
        P |= set(stretch_start_preds(d, k, lambda i, t: sm[i] and dp(i, t)))
    return sorted(P), union_preds(exts, lambda e: True)[1]


def chain_spec(n, lines, why, Y):
    def make(d, k):
        P, B = chain_preds(d, k, lines)
        return A.with_h_seam(d, P), A.with_h_seam(d, B)
    nm = ' + '.join(lines)
    return dict(idea='The idea 88 chain on %s: far-fence extrema (idea 33), the hh:00 middle-zone and seam-row-cross reads '
                     'of ws30r\'s last extremum past the fence (ideas 85, 81), and the in-swing extrema (idea 78), all '
                     'kind-gated where the parts are, all S3s. %s' % (nm, why),
                lines=list(lines) + ['ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='a prediction of idea 33, 78, 81 or 85 restricted to %s (union, one per row and kind). ' % nm +
                          S3S + ' Base = every extremum of %s by Rule A under S3s (level-matched).' % nm,
                scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= %.2f, events called >= %d of 17, median called lead >= %d min.'
                       % (Y['min_prec'], Y['min_called'], Y['min_called_lead']), Y=Y, make=make, show_events=True)


# ------------------------------------------------------------------ idea 89
def i89():
    return chain_spec(89, ['ws3r', 'ws30r'], 'The fastest and the slowest line (idea 75\'s pair).',
                      dict(min_prec=0.95, min_called=15, min_called_lead=450))


# ------------------------------------------------------------------ idea 90
def i90():
    return chain_spec(90, ['ws30r'], 'One line: does ws30r alone (its far-fence extrema, its last extremum past the fence '
                      'at hh:00, its in-swing extrema) call as many events as the pair?',
                      dict(min_prec=0.95, min_called=14, min_called_lead=400))


def fresh30(d, k, ev_rows):
    """deep30, and the ws30r extremum was KNOWN at or after the last ws60r-to-oob (a new extremum for the new interval)."""
    ex = A.ext_A(d['ws30r'], A.L2h(k)); n = len(d['ws30r'])
    t = np.array([''] * n, dtype=object); v = np.full(n, np.nan); kr = np.full(n, -1, int)
    for e in ex:
        t[e['k']:] = e['t']; v[e['k']:] = e['v']; kr[e['k']:] = e['k']
    lev = np.full(n, -1, int)
    for r in ev_rows:
        lev[r:] = r
    return lambda i, tt: t[i] == tt and ((v[i] <= 23) if tt == 'T' else (v[i] >= 77)) and kr[i] >= lev[i] >= 0


# ------------------------------------------------------------------ idea 91
def i91():
    import data as D
    def make(d, k):
        w = d['ws60r']; ss = stretch_start(d); st = A.STEP[k]; sm = D.seam_in_row(d, 60)
        exts = ext_lines(d, k, L5)
        P = set(union_preds(exts, past_fence_cond(w))[0])
        f78 = lambda e: ((w[e['k']] > 60) if e['t'] == 'T' else (w[e['k']] < 40)) or \
            (ss[e['k']] >= 0 and (e['k'] - ss[e['k']]) * st >= 30)
        P |= set(union_preds(exts, gate_last(d, lambda e: known_side(d)(e) and f78(e)))[0])
        dp = fresh30(d, k, [e['i'] for e in D.events(d)])
        P |= set(mid_seam_preds(d, k, dp))
        P |= set(stretch_start_preds(d, k, lambda i, t: sm[i] and dp(i, t)))
        P = sorted(P); B = union_preds(exts, lambda e: True)[1]
        return A.with_h_seam(d, P), A.with_h_seam(d, B)
    return dict(idea='Idea 88 with a new ws30r extremum for each interval (his rule: a new extremum for each peak and '
                     'trough): the hh:00 middle-zone and seam-row-cross reads (ideas 85, 81) count only when ws30r\'s last '
                     'extremum past the fence was KNOWN at or after the last ws60r-to-oob. Idea 88\'s wrong at 2026-09-28 '
                     '17:00:00 read a ws30r peak known before the over77 it belonged to.',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='idea 88 condition, with the ws30r reads of ideas 81 and 85 also requiring the ws30r extremum\'s '
                          'known row >= the row of the last ws60r-to-oob. ' + S3S + ' Base = every extremum of the five '
                          'lines by Rule A under S3s (level-matched).',
                scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.99, events called >= 15 of 17, median called lead >= 500 min.',
                Y=dict(min_prec=0.99, min_called=15, min_called_lead=500), make=make, show_events=True)


# ------------------------------------------------------------------ idea 92
def i92():
    def make(d, k):
        w = d['ws60r']
        ext = ext_lines(d, k, ['ws30r'])
        mid = lambda e: (e['t'] == 'T' and 23 <= w[e['k']] <= 50 and e['v'] <= 23) or \
            (e['t'] == 'P' and 50 <= w[e['k']] <= 77 and e['v'] >= 77)
        P, B = union_preds(ext, gate_last(d, mid))
        return A.with_h_seam(d, P), A.with_h_seam(d, B)
    return dict(idea='Idea 85 read at the ws30r extremum\'s own known row instead of at hh:00: a ws30r trough at or under 23, '
                     'known (its cross over 50) while ws60r is 23..50 after an under23, predicts the over77 in ws60r\'s next '
                     'seam-read swing over 50; mirror (peak at or over 77, ws60r 50..77, after an over77) for the under23.',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r.',
                condition='ws30r trough <= 23, 23 <= ws60r[known row] <= 50, last ws60r-to-oob = under23 -> over77; mirror '
                          '-> under23. ' + S3S + ' Base = every ws30r extremum by Rule A under S3s (level-matched).',
                scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 8 of 17, median called lead >= 200 min.',
                Y=dict(min_prec=0.85, min_called=8, min_called_lead=200), make=make, show_events=True)


def chain_fresh_preds(d, k, lines):
    """idea 91's chain on `lines` (ws30r reads with the new-extremum-per-interval rule)."""
    import data as D
    w = d['ws60r']; ss = stretch_start(d); st = A.STEP[k]; sm = D.seam_in_row(d, 60)
    exts = ext_lines(d, k, lines)
    P = set(union_preds(exts, past_fence_cond(w))[0])
    f78 = lambda e: ((w[e['k']] > 60) if e['t'] == 'T' else (w[e['k']] < 40)) or \
        (ss[e['k']] >= 0 and (e['k'] - ss[e['k']]) * st >= 30)
    P |= set(union_preds(exts, gate_last(d, lambda e: known_side(d)(e) and f78(e)))[0])
    if 'ws30r' in lines:
        dp = fresh30(d, k, [e['i'] for e in D.events(d)])
        P |= set(mid_seam_preds(d, k, dp))
        P |= set(stretch_start_preds(d, k, lambda i, t: sm[i] and dp(i, t)))
    return sorted(P), union_preds(exts, lambda e: True)[1]


def chain_fresh_spec(n, lines, why, Y):
    def make(d, k):
        P, B = chain_fresh_preds(d, k, lines)
        return A.with_h_seam(d, P), A.with_h_seam(d, B)
    nm = ' + '.join(lines)
    return dict(idea='The idea 91 chain on %s: far-fence extrema (idea 33), the hh:00 middle-zone and seam-row-cross reads '
                     'of ws30r\'s last extremum past the fence known after the last ws60r-to-oob (ideas 85, 81, 91), and '
                     'the in-swing extrema (idea 78), all S3s. %s' % (nm, why),
                lines=list(lines) + ['ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='idea 91 condition restricted to %s (union, one per row and kind). ' % nm + S3S +
                          ' Base = every extremum of %s by Rule A under S3s (level-matched).' % nm,
                scoring='S3s (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= %.2f, events called >= %d of 17, median called lead >= %d min.'
                       % (Y['min_prec'], Y['min_called'], Y['min_called_lead']), Y=Y, make=make, show_events=True)


# ------------------------------------------------------------------ idea 93
def i93():
    return chain_fresh_spec(93, ['ws3r', 'ws30r'], 'Idea 89\'s pair with the new-extremum rule.',
                            dict(min_prec=0.98, min_called=15, min_called_lead=500))


# ------------------------------------------------------------------ idea 94
def i94():
    return chain_fresh_spec(94, ['ws5r', 'ws30r'], 'ws5r in place of ws3r (idea 72\'s pair).',
                            dict(min_prec=0.98, min_called=15, min_called_lead=500))


# ------------------------------------------------------------------ idea 95
def i95():
    def make(d, k):
        d30 = deep30(d, k); t15, v15 = last_ext_full(d, k, 'ws15r')
        d15 = lambda i, t: t15[i] == t and ((v15[i] <= 23) if t == 'T' else (v15[i] >= 77))
        P = mid_seam_preds(d, k, lambda i, t: d30(i, t) and d15(i, t))
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Idea 85 with the depth of two lines\' last extremum (his cause: the depth of multiple lines\' last peak '
                     'or trough): at each hh:00 while ws60r is 23..50 after an under23, when the last extremum of BOTH ws30r '
                     'and ws15r is a trough at or under 23, predict the over77 in ws60r\'s next swing over 50; mirror.',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws15r and ws30r. Known at or before the '
                     'seam row; the prediction is known at the seam row.',
                condition='idea 85 condition AND ws15r\'s last Rule A extremum at or before the row is a trough <= 23 (a '
                          'peak >= 77 for the mirror). ' + S3 + ' Base = every ws30r extremum by Rule A under S3 '
                          '(level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.95, events called >= 8 of 17, median called lead >= 200 min.',
                Y=dict(min_prec=0.95, min_called=8, min_called_lead=200), make=s3(make), show_events=True)


def mid_seam_preds_tf(d, k, cond, tf):
    """mid_seam_preds read at every seam of tf minutes (data.seam_in_row(d, tf)) instead of the ws60 seam."""
    import data as D
    w = d['ws60r']; lk = last_kind(d, D.events(d)); sm = D.seam_in_row(d, tf); out = []
    for i in range(1, len(w)):
        if not sm[i]:
            continue
        if lk[i] == 'under23' and 23 <= w[i] <= 50 and cond(i, 'T'):
            out.append((i, 'over77'))
        elif lk[i] == 'over77' and 50 <= w[i] <= 77 and cond(i, 'P'):
            out.append((i, 'under23'))
    return out


# ------------------------------------------------------------------ idea 96
def i96():
    def make(d, k):
        P = mid_seam_preds_tf(d, k, deep30(d, k), 30)
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Idea 85 read on ws30r\'s own seam (every 30 min, hh:00 and hh:30) instead of the ws60 seam: while '
                     'ws60r is 23..50 after an under23 and ws30r\'s last extremum is a trough at or under 23, predict the '
                     'over77 in ws60r\'s next swing over 50; mirror. Does a read twice an hour call earlier?',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r. Known at or before the read row.',
                condition='row i holds a ws30 seam (data.seam_in_row(d, 30)), last ws60r-to-oob = under23, 23 <= ws60r[i] '
                          '<= 50, ws30r\'s last Rule A extremum a trough <= 23 -> over77; mirror -> under23. ' + S3 +
                          ' Base = every ws30r extremum by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 10 of 17, median called lead >= 250 min '
                       '(idea 85: 243).',
                Y=dict(min_prec=0.85, min_called=10, min_called_lead=250), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 97
def i97():
    from ideas2 import prev_opp
    import data as D
    def make(d, k):
        ex = A.ext_A(d['ws30r'], A.L2h(k)); po = prev_opp(ex); n = len(d['ws30r'])
        st = np.array([''] * n, dtype=object)          # the idea 34 state of ws30r's last extremum, per row
        for e, q in zip(ex, po):
            ok = q is not None and ((e['t'] == 'T' and e['v'] <= 23 and q['v'] < 77) or
                                    (e['t'] == 'P' and e['v'] >= 77 and q['v'] > 23))
            st[e['k']:] = e['t'] if ok else ''
        sm = D.seam_in_row(d, 60)
        P = [(i, 'over77' if st[i] == 'T' else 'under23') for i in range(n) if sm[i] and st[i] != '']
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Other lines only, idea 34 read as a state at hh:00: at each ws60 seam row where ws30r\'s last '
                     'extremum is a trough at or under 23 whose previous ws30r peak stayed under 77, predict over77; where '
                     'it is a peak at or over 77 whose previous trough stayed over 23, predict under23. No ws60r value is '
                     'read (the hh:00 rows are the clock only). Idea 85 against idea 92 showed the hh:00 state read calls '
                     'more events than the extremum\'s own known row.',
                lines=['ws30r'], extremum_rule=RULE_A + ' On ws30r. Known at or before the seam row; the prediction is '
                     'known at the seam row.',
                condition='row i holds a ws60 seam; ws30r\'s last Rule A extremum at or before i passes the idea 34 test '
                          '(trough <= 23 with previous peak < 77 -> over77; peak >= 77 with previous trough > 23 -> '
                          'under23). ' + S2 + ' Base = every ws30r extremum by Rule A under S2 (level-matched).',
                scoring='S2 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 11 of 17, median called lead >= 394.5 '
                       'min (idea 34 on 1min).',
                Y=dict(min_prec=0.85, min_called=11, min_called_lead=394.5), make=make, show_events=True)


# ------------------------------------------------------------------ idea 98
def i98():
    import data as D
    def make(d, k):
        evr = [e['i'] for e in D.events(d)]
        ex = A.ext_A(d['ws30r'], A.L2h(k)); n = len(d['ws30r'])
        t = np.array([''] * n, dtype=object); kr = np.full(n, -1, int)
        for e in ex:
            t[e['k']:] = e['t']; kr[e['k']:] = e['k']
        lev = np.full(n, -1, int)
        for r in evr:
            lev[r:] = r
        x30, w = d['ws30r'], d['ws60r']
        cond = lambda i, tt: t[i] == tt and kr[i] >= lev[i] >= 0 and ((x30[i] > w[i]) if tt == 'T' else (x30[i] < w[i]))
        P = mid_seam_preds(d, k, cond)
        B = union_preds(ext_lines(d, k, ['ws30r']), lambda e: True)[1]
        return P, B
    return dict(idea='Idea 85 with the position of ws30r against ws60r in place of the depth: at each hh:00 while ws60r is '
                     '23..50 after an under23, when ws30r\'s last extremum is a trough (any depth) known after the last '
                     'ws60r-to-oob and ws30r sits ABOVE ws60r, predict the over77 in ws60r\'s next swing over 50; mirror '
                     '(last extremum a peak, ws30r below ws60r). Is the depth needed, or only the lines\' order?',
                lines=['ws30r', 'ws60r'], extremum_rule=RULE_A + ' On ws30r. Known at or before the seam row.',
                condition='row i holds a ws60 seam, last ws60r-to-oob = under23, 23 <= ws60r[i] <= 50, ws30r\'s last Rule A '
                          'extremum a trough known at or after the last event row, ws30r[i] > ws60r[i] -> over77; mirror -> '
                          'under23. ' + S3 + ' Base = every ws30r extremum by Rule A under S3 (level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.85, events called >= 10 of 17, median called lead >= 243 min '
                       '(idea 85).',
                Y=dict(min_prec=0.85, min_called=10, min_called_lead=243), make=s3(make), show_events=True)


# ------------------------------------------------------------------ idea 99
def i99():
    return chain_fresh_spec(99, ['ws3r', 'ws5r', 'ws30r'], 'Idea 37\'s triple: ws3r + ws30r lost lead on 2026-10-04 '
                            '21:08:00 (56 min, idea 93) and ws5r + ws30r on 2026-10-01 06:00:00 (70 min, idea 94).',
                            dict(min_prec=0.98, min_called=15, min_called_lead=500))


# ------------------------------------------------------------------ idea 100
def i100():
    spec91 = i91()
    def make(d, k):
        P, B = spec91['make'](d, k)
        return A.with_h(d, strip_h(P)), A.with_h(d, strip_h(B))
    return dict(idea='Idea 91 (the five-line chain, new ws30r extremum per interval) under the strict swing horizon S3: '
                     'any ws60r cross of 50 against the predicted kind ends a prediction, on the seam or off it. How much of '
                     'the chain\'s lead rests on reading the swing at the seam (S3s)?',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=RULE_A + ' On each line.',
                condition='idea 91 predictions. ' + S3 + ' Base = every extremum of the five lines by Rule A under S3 '
                          '(level-matched).',
                scoring='S3 (a04lib.py)',
                yes_if='yes if on BOTH tables: precision >= 0.90, events called >= 15 of 17, median called lead >= 300 min.',
                Y=dict(min_prec=0.90, min_called=15, min_called_lead=300), make=make, show_events=True)


if __name__ == '__main__':
    n = int(sys.argv[1])
    A.run3(n, globals()['i%d' % n](), write='--dry' not in sys.argv, script='ideas4.py')
