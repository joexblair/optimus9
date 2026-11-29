"""agent06 ideas, sitting 3 (ledger 51-75) - HIS 1129 rules (D.events 50-crossed, base at ws60r's own level, h6b),
plus the seam jump (BRIEF READ FIRST item 4, h6c). One function per entry: returns meta, f(d) -> (preds, base_preds),
yes(r1, r3).

run:  python3 ideas3.py N ["learned text"]  [--dry]
"""
import sys
import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import h6, h6b, h6c, ideas as I1, ideas2 as I2  # noqa: E402

STD_YES = h6b.STD_YES
std_yes = h6b.std_yes
E1_TXT = I1.E1_TXT
W60_TXT = I2.W60_TXT
S1_TXT = I2.S1_TXT
SEAM_TXT = ('seam read (h6c): for a line, r0 = the first row read after its own TF seam (midnight grid), pre = the row '
            'before r0, r10 = the last row of that seam bar read <= 10 min after the seam (9.92 min on both tables for '
            'ws15r / ws30r / ws60r); jump = x[r0] - x[pre] (known at r0); post-jump direction = x[r10] - x[r0] (known '
            'at r10); the condition reads the latest seam read known at or before T')
w60, quick, lastev_opp, last_deep, phases, exs = I2.w60, I2.quick, I2.lastev_opp, I2.last_deep, I2.phases, I2.exs
n50_since_ev, deep60 = I2.n50_since_ev, I2.deep60
I = {}


def idea(n):
    def w(f):
        I[n] = f
        return f
    return w


def g29(d, e):
    return lastev_opp(d, e['known'], e['side'])


def g40(d, e):
    ph = phases(d); T, s = e['known'], e['side']
    return g29(d, e) and quick(d, e) and (
        (ph['ws15r'][T] == s and ph['ws30r'][T] == s) or last_deep(d, 'ws30r', T, s))


def g49(d, e):
    ph = phases(d); T, s = e['known'], e['side']
    return g29(d, e) and quick(d, e) and (
        (ph['ws15r'][T] == s and ph['ws30r'][T] == s) or last_deep(d, 'ws30r', T, s) or n50_since_ev(d, T) >= 2)


def on(pred, keep):
    """W60 predictions from `pred`'s E1 extrema kept by keep(d, e); base = every E1 extremum of `pred`, same window."""
    def f(d):
        ex = h6.ext_close(d, pred)
        return w60(d, ex, lambda e: keep(d, e)), w60(d, ex)
    return f


def yes_min(p1, p3, extra=None):
    def y(r1, r3):
        ok = std_yes(r1, r3) and r1['precision'] >= p1 and r3['precision'] >= p3
        return ok and (extra(r1, r3) if extra else True)
    return y


@idea(51)
def i51():
    meta = dict(idea='seam jump on ws60r: idea 29 kept only when ws60r\'s latest post-jump direction (the 10 min after '
                     'its latest hh:00 seam) points the predicted way',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws60r\'s latest post-jump '
                          'direction > 0 -> over77; a ws10r peak while the latest is an over77 AND that direction < 0 -> '
                          'under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min')
    k = lambda d, e: g29(d, e) and h6c.seam_agree(d, 'ws60r', e['known'], e['side'])
    return meta, on('ws10r', k), yes_min(0.829, 0.817)


@idea(52)
def i52():
    meta = dict(idea='seam jump on ws60r, the jump itself: idea 29 kept only when ws60r\'s latest seam jump (the step '
                     'from the last read before its hh:00 seam to the first read after) points the predicted way',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws60r\'s latest seam jump > 0 '
                          '-> over77; a ws10r peak while the latest is an over77 AND that jump < 0 -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min')
    k = lambda d, e: g29(d, e) and h6c.seam_agree(d, 'ws60r', e['known'], e['side'], what='jump')
    return meta, on('ws10r', k), yes_min(0.829, 0.817)


def jump60(d, e):
    return h6c.seam_agree(d, 'ws60r', e['known'], e['side'], what='jump')


@idea(53)
def i53():
    meta = dict(idea='idea 52 (ws60r latest seam jump agrees) plus idea 39\'s quick return of the ws10r extremum',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws60r\'s latest seam jump > 0 '
                          'AND (known row - trough row) <= 60 min -> over77; peaks mirror (jump < 0) -> under23; '
                          + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision > idea 52 (0.909 1min, 0.868 3min) AND events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and jump60(d, e) and quick(d, e)
    return meta, on('ws10r', k), yes_min(0.9091, 0.8685, lambda a, b: a['events_predicted'] >= 14 and
                                         b['events_predicted'] >= 14)


@idea(54)
def i54():
    meta = dict(idea='seam jump on ws30r: idea 29 kept only when ws30r\'s latest seam jump (its hh:00 / hh:30 seam) points '
                     'the predicted way',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r\'s latest seam jump > 0 '
                          '-> over77; peaks mirror (jump < 0) -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min')
    k = lambda d, e: g29(d, e) and h6c.seam_agree(d, 'ws30r', e['known'], e['side'], what='jump')
    return meta, on('ws10r', k), yes_min(0.829, 0.817)


def g53(d, e):
    return g29(d, e) and jump60(d, e) and quick(d, e)


@idea(55)
def i55():
    meta = dict(idea='idea 53\'s gates (alternation + ws60r latest seam jump + quick return) on ws5r extrema',
                lines=['ws5r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws5r); ' + SEAM_TXT + ' (on ws60r)',
                condition='a ws5r trough while the latest ws60r-to-oob is an under23 AND ws60r\'s latest seam jump > 0 '
                          'AND (known row - trough row) <= 60 min -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws5r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead > idea 53 (238 1min, 300 3min)')
    return meta, on('ws5r', g53), yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] > 238 and
                                          b['median_lead_min'] > 300)


@idea(56)
def i56():
    meta = dict(idea='idea 53 with a big ws60r seam jump only: the latest jump points the predicted way AND |jump| >= 6.32 '
                     '(his measured median ws60r seam step, BRIEF item 4)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws60r\'s latest seam jump >= '
                          '+6.32 AND (known row - trough row) <= 60 min -> over77; peaks mirror (jump <= -6.32) -> '
                          'under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision > idea 53 (0.943 1min, 0.967 3min) AND events_predicted >= 14 on both')

    def k(d, e):
        _, lp, lj, _ = h6c.seams(d, 'ws60r')
        v = lj[e['known']]
        return g29(d, e) and quick(d, e) and np.isfinite(v) and v * e['side'] >= 6.32
    return meta, on('ws10r', k), yes_min(0.9429, 0.9667, lambda a, b: a['events_predicted'] >= 14 and
                                         b['events_predicted'] >= 14)


@idea(57)
def i57():
    meta = dict(idea='idea 49 (alternation + quick return + ANY of ws15r/ws30r 50-side, ws30r deep last extremum, ws60r '
                     'crossed 50 >= 2 times since the latest event) plus the ws60r latest seam jump gate (52)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r); ' + SEAM_TXT +
                                                                         ' (on ws60r)',
                condition='idea 49\'s rule AND ws60r\'s latest seam jump points the predicted way (> 0 for a trough, < 0 '
                          'for a peak); ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision > idea 49 (0.941 1min, 0.931 3min) AND events_predicted >= 14 on both')
    k = lambda d, e: g49(d, e) and jump60(d, e)
    return meta, on('ws10r', k), yes_min(0.9412, 0.9311, lambda a, b: a['events_predicted'] >= 14 and
                                         b['events_predicted'] >= 14)


def last_ev_row(d, T):
    j = d['nxt'][T]
    if j == 0:
        return -1
    return int(d['ev_i'][j - 1]) if j > 0 else int(d['ev_i'][-1])


def refire_seam(d, pred, keep_ext, line='ws60r'):
    """53-style predictions at the predictor's known rows, PLUS a re-fire at each later `line` seam row r0 whose jump
    points the predicted way, while the predictor's latest E1 extremum (known after the latest ws60r-to-oob, at or
    before r0) is of the side opposite the latest event and passes keep_ext(d, e)."""
    ex = h6.ext_close(d, pred)
    S, lp, lj, _ = h6c.seams(d, line)
    base = [(e['known'], e['side']) for e in ex if g29(d, e) and keep_ext(d, e) and jump60(d, e)]
    kn = np.array([e['known'] for e in ex])
    for s in S:
        r0 = s['r0']
        if not d['in_window'][r0]:
            continue
        side = -int(d['lastev'][r0])
        if side == 0 or s['jump'] * side <= 0:
            continue
        a = last_ev_row(d, r0)
        idx = np.flatnonzero(kn <= r0)
        for i in idx[::-1]:
            e = ex[i]
            if e['known'] <= a:
                break
            if e['side'] == side:
                if keep_ext(d, e):
                    base.append((r0, side))
                break
    e60 = I2.w60_end(d); n = len(d['ws60r'])
    out = []
    for T, s in base:
        end = int(e60[s][T])
        out.append((T, s, end if end < n else None))
    return out, w60(d, ex)


@idea(58)
def i58():
    meta = dict(idea='idea 53 re-fired at each later ws60r seam: when ws60r\'s seam jump turns the predicted way after the '
                     'ws10r extremum is known, the prediction is made at that seam row',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws60r)',
                condition='idea 53\'s predictions, PLUS at each ws60r seam row r0 whose jump is > 0 (< 0) while the '
                          'latest ws60r-to-oob is an under23 (over77): if ws10r\'s latest E1 extremum known in (latest '
                          'event row, r0] is a trough (peak) with (known row - its row) <= 60 min -> over77 (under23) known '
                          'at r0; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.93 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead > idea 53 (238 1min, 300 3min)')
    return meta, (lambda d: refire_seam(d, 'ws10r', lambda d, e: quick(d, e))), yes_min(
        0.93, 0.93, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
        a['median_lead_min'] > 238 and b['median_lead_min'] > 300)


@idea(59)
def i59():
    meta = dict(idea='idea 31 (alternation + ws30r deep last extremum, the long-lead depth gate) plus the ws60r latest '
                     'seam jump gate (52)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws30r); ' + SEAM_TXT +
                                                                ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r\'s latest E1 trough <= 20 '
                          'AND ws60r\'s latest seam jump > 0 -> over77; peaks mirror (ws30r latest peak >= 80, jump < 0) '
                          '-> under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.95 on both tables AND median lead >= 345 on both (idea 31 3min)')
    k = lambda d, e: g29(d, e) and last_deep(d, 'ws30r', e['known'], e['side']) and jump60(d, e)
    return meta, on('ws10r', k), yes_min(0.95, 0.95, lambda a, b: a['median_lead_min'] >= 345 and
                                         b['median_lead_min'] >= 345)


@idea(60)
def i60():
    meta = dict(idea='idea 33 (alternation + ws15r deep last extremum, the 450-min-lead gate) plus the ws60r latest seam '
                     'jump gate (52)',
                lines=['ws10r', 'ws15r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r and ws15r); ' + SEAM_TXT +
                                                                ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws15r\'s latest E1 trough <= 20 '
                          'AND ws60r\'s latest seam jump > 0 -> over77; peaks mirror (ws15r latest peak >= 80, jump < 0) '
                          '-> under23; ' + W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 345 on both')
    k = lambda d, e: g29(d, e) and last_deep(d, 'ws15r', e['known'], e['side']) and jump60(d, e)
    return meta, on('ws10r', k), yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 345 and
                                         b['median_lead_min'] >= 345)


FIVE = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')


def n_deep(d, T, s, lo=20, hi=80, lines=FIVE):
    return sum(1 for l in lines if last_deep(d, l, T, s, lo, hi))


@idea(61)
def i61():
    meta = dict(idea='depth of several lines at once: idea 29 kept only when at least 3 of the 5 lines (ws3r, ws5r, ws10r, '
                     'ws15r, ws30r) have their latest same-kind extremum deep (trough <= 20 / peak >= 80)',
                lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'],
                extremum_rule=E1_TXT + ' (on each of the 5 lines; the predictor is ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND >= 3 of the 5 lines\' latest E1 '
                          'troughs known at or before T are <= 20 -> over77; peaks mirror (>= 80) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) AND events_predicted >= 10 on both')
    k = lambda d, e: g29(d, e) and n_deep(d, e['known'], e['side']) >= 3
    return meta, on('ws10r', k), yes_min(0.829, 0.817, lambda a, b: a['events_predicted'] >= 10 and
                                         b['events_predicted'] >= 10)


@idea(62)
def i62():
    meta = dict(idea='idea 53 with a depth branch: the ws60r seam jump may point against the prediction when ws15r\'s AND '
                     'ws30r\'s latest same-kind extrema are both deep (idea 34\'s pair)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r); ' +
                SEAM_TXT + ' (on ws60r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND EITHER ws60r\'s latest seam jump > 0 OR (ws15r\'s and ws30r\'s latest E1 troughs both '
                          '<= 20) -> over77; peaks mirror (jump < 0, or both latest peaks >= 80) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window. The branch was picked after a scan of 53\'s '
                          'dropped jump-against predictions (the correct ones sat with deep ws15r / ws30r extrema)',
                yes_if=STD_YES + '; AND precision >= 0.93 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead > idea 53 (238 1min, 300 3min)')
    k = lambda d, e: g29(d, e) and quick(d, e) and (jump60(d, e) or (
        last_deep(d, 'ws15r', e['known'], e['side']) and last_deep(d, 'ws30r', e['known'], e['side'])))
    return meta, on('ws10r', k), yes_min(0.93, 0.93, lambda a, b: a['events_predicted'] >= 14 and
                                         b['events_predicted'] >= 14 and a['median_lead_min'] > 238 and
                                         b['median_lead_min'] > 300)


@idea(63)
def i63():
    meta = dict(idea='an extremum known at the seam: ws30r troughs / peaks found by E-seam (known at a ws30r seam whose jump '
                     'turns away from the extremum, before the 50 re-cross), gated by alternation, W60 window',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r: seams at hh:00 / hh:30)',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 -> over77; a ws30r E-seam '
                          'peak while the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws30r E-seam '
                          'extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.85 on both tables AND median lead >= 345 on both')

    def f(d):
        ex = h6c.ext_seam(d, 'ws30r')
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.85, 0.85, lambda a, b: a['median_lead_min'] >= 345 and b['median_lead_min'] >= 345)


def deep_self(e, lo=20, hi=80):
    return I2.deep(e, lo, hi)


@idea(64)
def i64():
    meta = dict(idea='idea 63 kept only when the ws30r E-seam extremum itself is deep (trough <= 20 / peak >= 80)',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r)',
                condition='a ws30r E-seam trough <= 20 while the latest ws60r-to-oob is an under23 -> over77; a ws30r '
                          'E-seam peak >= 80 while the latest is an over77 -> under23; ' + W60_TXT + '; base = every '
                          'ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.92 on both tables AND median lead >= 345 on both')

    def f(d):
        ex = h6c.ext_seam(d, 'ws30r')
        return w60(d, ex, lambda e: g29(d, e) and deep_self(e)), w60(d, ex)
    return meta, f, yes_min(0.92, 0.92, lambda a, b: a['median_lead_min'] >= 345 and b['median_lead_min'] >= 345)


@idea(65)
def i65():
    meta = dict(idea='idea 63 kept only when ws60r went deep past the oob after the latest ws60r-to-oob (idea 46\'s '
                     'gate: trough prediction needs ws60r\'s lowest since the latest under23 <= 10; peak needs the '
                     'highest since the latest over77 >= 90)',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r); ws60r\'s running extreme from the '
                                                                        'latest ws60r-to-oob row to T',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 AND min(ws60r over [that '
                          'event row, T]) <= 10 -> over77; peaks mirror (max >= 90) -> under23; ' + W60_TXT +
                          '; base = every ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.92 on both tables AND median lead >= 345 on both')

    def f(d):
        ex = h6c.ext_seam(d, 'ws30r')
        return w60(d, ex, lambda e: g29(d, e) and deep60(d, e['known'], e['side'])), w60(d, ex)
    return meta, f, yes_min(0.92, 0.92, lambda a, b: a['median_lead_min'] >= 345 and b['median_lead_min'] >= 345)


@idea(66)
def i66():
    meta = dict(idea='idea 63 on ws15r: ws15r troughs / peaks found by E-seam (known at a ws15r seam whose jump turns away '
                     'from the extremum), gated by alternation, W60 window',
                lines=['ws15r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws15r: seams every 15 min)',
                condition='a ws15r E-seam trough while the latest ws60r-to-oob is an under23 -> over77; a ws15r E-seam '
                          'peak while the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws15r E-seam '
                          'extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.85 on both tables AND median lead >= 345 on both')

    def f(d):
        ex = h6c.ext_seam(d, 'ws15r')
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.85, 0.85, lambda a, b: a['median_lead_min'] >= 345 and b['median_lead_min'] >= 345)


@idea(67)
def i67():
    meta = dict(idea='two predictor lines together: idea 53 (ws10r E1, alternation + ws60r seam jump + quick return) OR '
                     'idea 63 (ws30r E-seam, alternation)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + h6c.ESEAM_TXT +
                                                                ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='the predictions of idea 53 together with those of idea 63 (a row predicted by both counts '
                          'once); ' + W60_TXT + '; base = every ws10r E1 extremum and every ws30r E-seam extremum, same '
                          'window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead > 300 on both')

    def f(d):
        a = h6.ext_close(d, 'ws10r'); b = h6c.ext_seam(d, 'ws30r')
        return (w60(d, a, lambda e: g53(d, e)) + w60(d, b, lambda e: g29(d, e))), (w60(d, a) + w60(d, b))
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
                            a['median_lead_min'] > 300 and b['median_lead_min'] > 300)


@idea(68)
def i68():
    meta = dict(idea='idea 53 (ws10r E1, alternation + ws60r seam jump + quick return) OR idea 64 (ws30r E-seam extremum, '
                     'deep: trough <= 20 / peak >= 80, alternation)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + h6c.ESEAM_TXT +
                                                                ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='the predictions of idea 53 together with those of idea 64 (a row predicted by both counts '
                          'once); ' + W60_TXT + '; base = every ws10r E1 extremum and every ws30r E-seam extremum, same '
                          'window',
                yes_if=STD_YES + '; AND precision >= 0.92 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead > 300 on both')

    def f(d):
        a = h6.ext_close(d, 'ws10r'); b = h6c.ext_seam(d, 'ws30r')
        return (w60(d, a, lambda e: g53(d, e)) + w60(d, b, lambda e: g29(d, e) and deep_self(e))), (w60(d, a) + w60(d, b))
    return meta, f, yes_min(0.92, 0.92, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
                            a['median_lead_min'] > 300 and b['median_lead_min'] > 300)


@idea(69)
def i69():
    meta = dict(idea='idea 53\'s gates (alternation + ws60r seam jump + quick return) on ws10r extrema found by E-seam '
                     '(known at a ws10r seam whose jump turns away from the extremum) instead of E1',
                lines=['ws10r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws10r: seams every 10 min); ' + SEAM_TXT +
                                                        ' (ws60r jump)',
                condition='a ws10r E-seam trough while the latest ws60r-to-oob is an under23 AND ws60r\'s latest seam jump '
                          '> 0 AND (known row - trough row) <= 60 min -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws10r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.93 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead > idea 53 (238 1min, 300 3min)')

    def f(d):
        ex = h6c.ext_seam(d, 'ws10r')
        return w60(d, ex, lambda e: g53(d, e)), w60(d, ex)
    return meta, f, yes_min(0.93, 0.93, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
                            a['median_lead_min'] > 238 and b['median_lead_min'] > 300)


@idea(70)
def i70():
    meta = dict(idea='idea 68\'s rule with the long window: each prediction lasts until the next ws60r-to-oob (S1), beside '
                     'idea 26 (alternation alone) and idea 50',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + h6c.ESEAM_TXT +
                                                                ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='idea 53\'s predictions together with idea 64\'s (once per row); ' + S1_TXT + '; base = every '
                          'ws10r E1 extremum and every ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.95 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead >= 390 on both')

    def f(d):
        a = h6.ext_close(d, 'ws10r'); b = h6c.ext_seam(d, 'ws30r')
        p = [(e['known'], e['side']) for e in a if g53(d, e)] + [(e['known'], e['side']) for e in b
                                                                  if g29(d, e) and deep_self(e)]
        return p, [(e['known'], e['side']) for e in a + b]
    return meta, f, yes_min(0.95, 0.95, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
                            a['median_lead_min'] >= 390 and b['median_lead_min'] >= 390)


def g62(d, e):
    return g29(d, e) and quick(d, e) and (jump60(d, e) or (
        last_deep(d, 'ws15r', e['known'], e['side']) and last_deep(d, 'ws30r', e['known'], e['side'])))


@idea(71)
def i71():
    meta = dict(idea='idea 62 (ws10r: alternation + quick return + (ws60r seam jump OR ws15r and ws30r both deep)) OR '
                     'idea 64 (ws30r E-seam extremum deep, alternation)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r); ' +
                h6c.ESEAM_TXT + ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='the predictions of idea 62 together with those of idea 64 (once per row); ' + W60_TXT +
                          '; base = every ws10r E1 extremum and every ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.93 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead >= 390 on both')

    def f(d):
        a = h6.ext_close(d, 'ws10r'); b = h6c.ext_seam(d, 'ws30r')
        return (w60(d, a, lambda e: g62(d, e)) + w60(d, b, lambda e: g29(d, e) and deep_self(e))), (w60(d, a) + w60(d, b))
    return meta, f, yes_min(0.93, 0.93, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
                            a['median_lead_min'] >= 390 and b['median_lead_min'] >= 390)


@idea(72)
def i72():
    meta = dict(idea='ws3r as a third predictor line: idea 68 OR ws3r E1 extrema with idea 53\'s gates (alternation + ws60r '
                     'seam jump + quick return)',
                lines=['ws3r', 'ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws3r and ws10r); ' +
                h6c.ESEAM_TXT + ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='the predictions of idea 68 together with ws3r E1 extrema kept by 53\'s gates (once per row); '
                          + W60_TXT + '; base = every ws3r E1, ws10r E1 and ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.92 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead > 390 on both (idea 68)')

    def f(d):
        a = h6.ext_close(d, 'ws10r'); b = h6c.ext_seam(d, 'ws30r'); c = h6.ext_close(d, 'ws3r')
        p = w60(d, a, lambda e: g53(d, e)) + w60(d, b, lambda e: g29(d, e) and deep_self(e)) + \
            w60(d, c, lambda e: g53(d, e))
        return p, (w60(d, a) + w60(d, b) + w60(d, c))
    return meta, f, yes_min(0.92, 0.92, lambda a, b: a['events_predicted'] >= 14 and b['events_predicted'] >= 14 and
                            a['median_lead_min'] > 390 and b['median_lead_min'] > 390)


@idea(73)
def i73():
    meta = dict(idea='control for the seam: idea 53 with the ws60r seam jump replaced by ws60r\'s change over the last 60 '
                     'min at any row (ws60r[T] - ws60r[T - 60 min]), not anchored to the hh:00 seam',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws60r[T] - ws60r[T - 60 min] > 0 '
                          'AND (known row - trough row) <= 60 min -> over77; peaks mirror (< 0) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= idea 53 (0.943 1min, 0.967 3min) AND events_predicted >= 14 on both '
                                 '(yes = the seam anchor is not needed for 53\'s result)')

    def k(d, e):
        T, s = e['known'], e['side']; L = 60 // d['step']
        return g29(d, e) and quick(d, e) and T >= L and (d['ws60r'][T] - d['ws60r'][T - L]) * s > 0
    return meta, on('ws10r', k), yes_min(0.9428, 0.9666, lambda a, b: a['events_predicted'] >= 14 and
                                         b['events_predicted'] >= 14)


@idea(74)
def i74():
    meta = dict(idea='control for E-seam: idea 63 with the ws30r extremum known at the first turn at ANY row (E-turn), not '
                     'only at a ws30r seam',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ETURN_TXT + ' (on ws30r)',
                condition='a ws30r E-turn trough while the latest ws60r-to-oob is an under23 -> over77; a ws30r E-turn peak '
                          'while the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws30r E-turn extremum, '
                          'same window',
                yes_if=STD_YES + '; AND precision >= idea 63 (0.872 1min, 0.850 3min) AND median lead >= 529 on both '
                                 '(yes = the seam anchor is not needed for 63\'s result)')

    def f(d):
        ex = h6c.ext_turn_any(d, 'ws30r')
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.8717, 0.85, lambda a, b: a['median_lead_min'] >= 529 and b['median_lead_min'] >= 529)


@idea(75)
def i75():
    meta = dict(idea='his literal phrase on the long-lead line: idea 63 with the ws30r extremum known by the post-jump '
                     'direction at its seam (E-seam-post, read 10 min after the seam) in place of the jump',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAMP_TXT + ' (on ws30r: seams hh:00 / hh:30, r10 at 9.92 '
                                                                         'min)',
                condition='a ws30r E-seam-post trough while the latest ws60r-to-oob is an under23 -> over77; a ws30r '
                          'E-seam-post peak while the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws30r '
                          'E-seam-post extremum, same window',
                yes_if=STD_YES + '; AND precision >= idea 63 (0.872 1min, 0.850 3min) AND median lead >= 500 on both')

    def f(d):
        ex = h6c.ext_seam_post(d, 'ws30r')
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.8717, 0.85, lambda a, b: a['median_lead_min'] >= 500 and b['median_lead_min'] >= 500)


if __name__ == '__main__':
    n = int(sys.argv[1])
    learned = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else ''
    meta, f, yes = I[n]()
    rec = h6b.run(n, meta, f, yes, dry='--dry' in sys.argv, learned=learned)
    if not ('--dry' in sys.argv):
        import json
        p = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/ledger.jsonl'
        L = [json.loads(l) for l in open(p)]
        for r in L:
            if r['n'] == n:
                r['script'] = 'agent06/ideas3.py (idea %d: python3 ideas3.py %d)' % (n, n)
        with open(p, 'w') as fh:
            for r in L:
                fh.write(json.dumps(r) + '\n')
