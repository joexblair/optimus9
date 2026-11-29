"""agent06 ideas, sitting 4 (ledger 76-100) - HIS 1129 rules (D.events 50-crossed, base at ws60r's own level, h6b),
seam reads (h6c), new readers (h6d). One function per entry: returns meta, f(d) -> (preds, base_preds), yes(r1, r3).

run:  python3 ideas4.py N   (writes the ledger entry; learned is set after with setlearned.py)
      python3 ideas4.py N --show   (per-event view, nothing written)
"""
import sys
import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import h6, h6b, h6c, h6d, ideas as I1, ideas2 as I2, ideas3 as I3  # noqa: E402

STD_YES = h6b.STD_YES
std_yes = h6b.std_yes
E1_TXT = I1.E1_TXT
W60_TXT = I2.W60_TXT
S1_TXT = I2.S1_TXT
SEAM_TXT = I3.SEAM_TXT
w60, quick, lastev_opp, last_deep, phases, exs = I2.w60, I2.quick, I2.lastev_opp, I2.last_deep, I2.phases, I2.exs
g29, g53, deep_self, jump60, yes_min = I3.g29, I3.g53, I3.deep_self, I3.jump60, I3.yes_min
I = {}


def idea(n):
    def w(f):
        I[n] = f
        return f
    return w


def ex30(d):
    return h6c.ext_seam(d, 'ws30r')


def p68(d):
    """idea 68's predictions and base (W60)."""
    a = h6.ext_close(d, 'ws10r'); b = ex30(d)
    return (w60(d, a, lambda e: g53(d, e)) + w60(d, b, lambda e: g29(d, e) and deep_self(e))), (w60(d, a) + w60(d, b))


@idea(76)
def i76():
    meta = dict(idea='idea 63 (ws30r E-seam extremum, alternation, W60) kept only when the extremum is known <= 60 min '
                     'after the row it sits on (the quick return of idea 39, read on the E-seam extremum)',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r: seams at hh:00 / hh:30)',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) '
                          '<= 60 min -> over77; peaks mirror -> under23; ' + W60_TXT + '; base = every ws30r E-seam '
                          'extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both')

    def f(d):
        ex = ex30(d)
        return w60(d, ex, lambda e: g29(d, e) and quick(d, e)), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450)


ESEAM15_TXT = ('E-seam read on the 15-min grid: the E-seam rule (h6c) with the seams of the ws15 grid (hh:00, hh:15, hh:30, '
               'hh:45) in place of the line\'s own 30-min seams: after ws30r crosses under 50, at each 15-min seam row '
               'whose ws30r step x[t] - x[t-1] > 0, the trough is the min of ws30r over the 2 h lookback inside that '
               'stretch, known at t when the min sits before t and on a different row from the stretch\'s previous trough; '
               'peaks mirror (step < 0). His words "for any line and any seam" read literally')


@idea(77)
def i77():
    meta = dict(idea='ws30r extremum known at any 15-min seam (his "any seam") instead of only its own 30-min seams, '
                     'alternation, W60',
                lines=['ws30r', 'ws60r'], extremum_rule=ESEAM15_TXT,
                condition='a ws30r 15-grid E-seam trough while the latest ws60r-to-oob is an under23 -> over77; a peak '
                          'while the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws30r 15-grid E-seam '
                          'extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.872 / 0.850 (idea 63) on 1min / 3min AND median lead >= 529 on '
                                 'both AND events_predicted >= 10 on both')

    def f(d):
        ex = h6d.ext_seam_tf(d, 'ws30r', 15)
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.872, 0.850, lambda a, b: a['median_lead_min'] >= 529 and b['median_lead_min'] >= 529 and
                            a['events_predicted'] >= 10 and b['events_predicted'] >= 10)


ESEAM2_TXT = ('E-seam x2: the E-seam rule on ws30r\'s own 30-min seams, but the extremum is known only at a seam whose jump '
              'AND the previous own-seam jump inside the same 50-side stretch both point away from it (two consecutive '
              'jumps > 0 after a cross under 50 -> trough = min over the 2 h lookback inside the stretch, known at the '
              'second seam row; peaks mirror with two jumps < 0); a new extremum only on a new row')


@idea(78)
def i78():
    meta = dict(idea='ws30r extremum known only after two consecutive own-seam jumps away from it (instead of one), '
                     'alternation, W60',
                lines=['ws30r', 'ws60r'], extremum_rule=ESEAM2_TXT,
                condition='a ws30r E-seam x2 trough while the latest ws60r-to-oob is an under23 -> over77; a peak while '
                          'the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws30r E-seam x2 extremum, same '
                          'window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both AND '
                                 'events_predicted >= 9 on both')

    def f(d):
        ex = h6d.ext_seam_tf(d, 'ws30r', 30, need=2)
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450 and
                            a['events_predicted'] >= 9 and b['events_predicted'] >= 9)


@idea(79)
def i79():
    meta = dict(idea='the seam jump on the predictor line itself: idea 29 (ws10r E1, alternation, W60) kept only when '
                     'ws10r\'s own latest seam jump (its 10-min seam) at the known row points the predicted way',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (on ws10r, 10-min seams)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws10r\'s latest own seam jump '
                          '(known at or before T) > 0 -> over77; peaks mirror (jump < 0) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.909 / 0.868 (idea 52, the ws60r jump) on 1min / 3min AND '
                                 'events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and h6c.seam_agree(d, 'ws10r', e['known'], e['side'], what='jump')
    return meta, I3.on('ws10r', k), yes_min(0.909, 0.868, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


def prev_same(d, line, e):
    """the line's latest E1 extremum of e's kind known at or before e's known row (it sits in an earlier 50-side
    stretch: the current stretch's E1 extremum is known only at the stretch's 50 re-cross)."""
    return I1.last_ext_before(exs(d)[line], e['known'], e['side'])


def beyond_prev(d, line, e):
    p = prev_same(d, line, e)
    return bool(p) and ((e['val'] < p['val']) if e['side'] == 1 else (e['val'] > p['val']))


@idea(80)
def i80():
    meta = dict(idea='depth against the line\'s own previous extremum: idea 63 (ws30r E-seam, alternation, W60) kept only '
                     'when the E-seam trough is lower than ws30r\'s previous trough (a peak higher than its previous peak)',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r); previous = ws30r\'s latest E1 '
                                                       'extremum of the same kind known at or before T (' + E1_TXT + ')',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 AND trough value < the '
                          'previous ws30r trough\'s value -> over77; a peak while the latest is an over77 AND peak value > '
                          'the previous peak\'s value -> under23; ' + W60_TXT + '; base = every ws30r E-seam extremum, '
                          'same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both AND '
                                 'events_predicted >= 8 on both')

    def f(d):
        ex = ex30(d)
        return w60(d, ex, lambda e: g29(d, e) and beyond_prev(d, 'ws30r', e)), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450 and
                            a['events_predicted'] >= 8 and b['events_predicted'] >= 8)


@idea(81)
def i81():
    meta = dict(idea='his note on positioning, read on the 0-100 axis between two lines: idea 29 (ws10r E1, alternation, '
                     'W60) kept only when at the known row ws30r sits on the predicted side of ws60r (trough: ws30r > '
                     'ws60r; peak: ws30r < ws60r)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r[T] > ws60r[T] -> over77; '
                          'a ws10r peak while the latest is an over77 AND ws30r[T] < ws60r[T] -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min AND '
                                 'events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and (d['ws30r'][e['known']] - d['ws60r'][e['known']]) * e['side'] > 0
    return meta, I3.on('ws10r', k), yes_min(0.829, 0.817, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


@idea(82)
def i82():
    meta = dict(idea='the complement of idea 81 (steered by it): idea 29 kept only when at the known row ws30r still sits '
                     'on the far side of ws60r (trough: ws30r <= ws60r; peak: ws30r >= ws60r). Its precision is implied by '
                     '29 minus 81 (18/20, 16/18) before the run; the yes_if tests what is not implied: events and lead',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws30r[T] <= ws60r[T] -> over77; '
                          'a ws10r peak while the latest is an over77 AND ws30r[T] >= ws60r[T] -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.88 on both tables AND events_predicted >= 12 on both AND median '
                                 'lead >= 300 on both')
    k = lambda d, e: g29(d, e) and (d['ws30r'][e['known']] - d['ws60r'][e['known']]) * e['side'] <= 0
    return meta, I3.on('ws10r', k), yes_min(0.88, 0.88, lambda a, b: a['events_predicted'] >= 12 and
                                            b['events_predicted'] >= 12 and a['median_lead_min'] >= 300 and
                                            b['median_lead_min'] >= 300)


def lag30(d, e):
    return (d['ws30r'][e['known']] - d['ws60r'][e['known']]) * e['side'] <= 0


@idea(83)
def i83():
    meta = dict(idea='idea 53\'s gate with the positioning of idea 82 as a second branch: idea 29 + quick return + '
                     '(ws60r latest seam jump agrees OR ws30r still on the far side of ws60r)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND (ws60r\'s latest seam jump > 0 OR ws30r[T] <= ws60r[T]) -> over77; peaks mirror (jump '
                          '< 0 OR ws30r[T] >= ws60r[T]) -> under23; ' + W60_TXT + '; base = every ws10r E1 extremum, '
                          'same window',
                yes_if=STD_YES + '; AND precision >= 0.93 on both tables AND events_predicted >= 15 on both AND median '
                                 'lead > 300 on both')
    k = lambda d, e: g29(d, e) and quick(d, e) and (jump60(d, e) or lag30(d, e))
    return meta, I3.on('ws10r', k), yes_min(0.93, 0.93, lambda a, b: a['events_predicted'] >= 15 and
                                            b['events_predicted'] >= 15 and a['median_lead_min'] > 300 and
                                            b['median_lead_min'] > 300)


def g83(d, e):
    return g29(d, e) and quick(d, e) and (jump60(d, e) or lag30(d, e))


@idea(84)
def i84():
    meta = dict(idea='idea 68 with idea 83\'s ws10r gate: (ws10r E1 + alternation + quick return + (ws60r seam jump agrees '
                     'OR ws30r on the far side of ws60r)) OR idea 64 (ws30r E-seam extremum deep, alternation)',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + h6c.ESEAM_TXT +
                                                                ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='the predictions of idea 83 together with those of idea 64 (a row predicted by both counts '
                          'once); ' + W60_TXT + '; base = every ws10r E1 extremum and every ws30r E-seam extremum, same '
                          'window',
                yes_if=STD_YES + '; AND precision >= 0.94 on both tables AND events_predicted >= 15 on both AND median '
                                 'lead >= 390 on both')

    def f(d):
        a = h6.ext_close(d, 'ws10r'); b = ex30(d)
        return (w60(d, a, lambda e: g83(d, e)) + w60(d, b, lambda e: g29(d, e) and deep_self(e))), (w60(d, a) + w60(d, b))
    return meta, f, yes_min(0.94, 0.94, lambda a, b: a['events_predicted'] >= 15 and b['events_predicted'] >= 15 and
                            a['median_lead_min'] >= 390 and b['median_lead_min'] >= 390)


@idea(85)
def i85():
    meta = dict(idea='idea 83\'s gate (alternation + quick return + (ws60r seam jump agrees OR ws30r on the far side of '
                     'ws60r)) on ws15r E1 extrema instead of ws10r',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws15r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='a ws15r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND (ws60r\'s latest seam jump > 0 OR ws30r[T] <= ws60r[T]) -> over77; peaks mirror -> '
                          'under23; ' + W60_TXT + '; base = every ws15r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND events_predicted >= 13 on both AND median '
                                 'lead >= 300 on both')
    k = lambda d, e: g29(d, e) and quick(d, e) and (jump60(d, e) or lag30(d, e))
    return meta, I3.on('ws15r', k), yes_min(0.90, 0.90, lambda a, b: a['events_predicted'] >= 13 and
                                            b['events_predicted'] >= 13 and a['median_lead_min'] >= 300 and
                                            b['median_lead_min'] >= 300)


def mean_depth(d, T, s, lines=('ws10r', 'ws15r', 'ws30r')):
    v = []
    for l in lines:
        x = I1.last_ext_before(exs(d)[l], T, s)
        if not x:
            return None
        v.append(x['val'])
    return float(np.mean(v))


@idea(86)
def i86():
    meta = dict(idea='depth of multiple lines\' last extremum, read as their mean: idea 29 kept only when the mean of the '
                     'latest same-kind E1 extremum of ws10r, ws15r and ws30r is deep (troughs mean <= 20 / peaks mean >= '
                     '80, the per-line 20/80 of ideas 31 / 34)',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND mean(latest E1 trough of ws10r, '
                          'ws15r, ws30r known at or before T) <= 20 -> over77; peaks mirror (mean >= 80) -> under23; ' +
                          W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND events_predicted >= 10 on both AND median '
                                 'lead >= 345 on both')

    def k(d, e):
        m = mean_depth(d, e['known'], e['side'])
        return g29(d, e) and m is not None and (m <= 20 if e['side'] == 1 else m >= 80)
    return meta, I3.on('ws10r', k), yes_min(0.90, 0.90, lambda a, b: a['events_predicted'] >= 10 and
                                            b['events_predicted'] >= 10 and a['median_lead_min'] >= 345 and
                                            b['median_lead_min'] >= 345)


def w60_ext_row(d, T, s):
    """row of ws60r's own minimum (s=+1) / maximum (s=-1) over the 2 hour lookback [T-2h, T]."""
    lo = max(0, T - d['lb']); seg = d['ws60r'][lo:T + 1]
    return lo + int(np.argmin(seg) if s == 1 else np.argmax(seg))


@idea(87)
def i87():
    meta = dict(idea='his note on positioning, read on the x axis between two lines: idea 29 kept only when ws60r\'s own '
                     '2 h extremum of the same kind sits at or before the ws10r extremum\'s row (ws60r turned first, or '
                     'on the same row)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r\'s own extremum = its min (for a '
                                                                 'trough) / max (for a peak) over the 2 h lookback [T-2h, '
                                                                 'T], known at T',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND the row of ws60r\'s 2 h min <= '
                          'the ws10r trough\'s row -> over77; peaks mirror (ws60r\'s 2 h max) -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min AND '
                                 'events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and w60_ext_row(d, e['known'], e['side']) <= e['at']
    return meta, I3.on('ws10r', k), yes_min(0.829, 0.817, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


def turned60(d, e):
    return w60_ext_row(d, e['known'], e['side']) <= e['at']


@idea(88)
def i88():
    meta = dict(idea='two ws60r turn reads together: idea 87 (ws60r\'s 2 h extremum at or before the ws10r extremum\'s row) '
                     'AND idea 52 (ws60r\'s latest seam jump points the predicted way)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r 2 h extremum as idea 87; ' + SEAM_TXT +
                                                         ' (ws60r jump)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND the row of ws60r\'s 2 h min <= '
                          'the trough\'s row AND ws60r\'s latest seam jump > 0 -> over77; peaks mirror -> under23; ' +
                          W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.93 on both tables AND events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and turned60(d, e) and jump60(d, e)
    return meta, I3.on('ws10r', k), yes_min(0.93, 0.93, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


@idea(89)
def i89():
    meta = dict(idea='idea 53 with the x-axis order in place of the seam jump: idea 29 + quick return + ws60r\'s 2 h '
                     'extremum at or before the ws10r extremum\'s row',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r 2 h extremum as idea 87',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND (known row - trough row) <= 60 '
                          'min AND the row of ws60r\'s 2 h min <= the trough\'s row -> over77; peaks mirror -> under23; ' +
                          W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND events_predicted >= 14 on both AND median '
                                 'lead >= 300 on both')
    k = lambda d, e: g29(d, e) and quick(d, e) and turned60(d, e)
    return meta, I3.on('ws10r', k), yes_min(0.90, 0.90, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14 and a['median_lead_min'] >= 300 and
                                            b['median_lead_min'] >= 300)


@idea(90)
def i90():
    meta = dict(idea='the x-axis order on the long-lead line: idea 63 (ws30r E-seam extremum, alternation, W60) kept only '
                     'when ws60r\'s own 2 h extremum of the same kind sits at or before the ws30r extremum\'s row',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r); ws60r 2 h extremum as idea 87',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 AND the row of ws60r\'s 2 h '
                          'min (over [T-2h, T]) <= the trough\'s row -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both AND '
                                 'events_predicted >= 9 on both')

    def f(d):
        ex = ex30(d)
        return w60(d, ex, lambda e: g29(d, e) and turned60(d, e)), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450 and
                            a['events_predicted'] >= 9 and b['events_predicted'] >= 9)


def line_ext_row(d, line, T, s):
    """row of the line's own minimum (s=+1) / maximum (s=-1) over the 2 hour lookback [T-2h, T]."""
    lo = max(0, T - d['lb']); seg = d[line][lo:T + 1]
    return lo + int(np.argmin(seg) if s == 1 else np.argmax(seg))


def turned(d, line, e):
    return line_ext_row(d, line, e['known'], e['side']) <= e['at']


@idea(91)
def i91():
    meta = dict(idea='the x-axis order with the other slow line: idea 29 kept only when ws30r\'s own 2 h extremum of the '
                     'same kind sits at or before the ws10r extremum\'s row (ws30r turned first) - idea 87 with ws30r in '
                     'place of ws60r',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws30r\'s own extremum = its min '
                                                                        '(trough) / max (peak) over the 2 h lookback '
                                                                        '[T-2h, T], known at T',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND the row of ws30r\'s 2 h min <= '
                          'the trough\'s row -> over77; peaks mirror -> under23; ' + W60_TXT + '; base = every ws10r E1 '
                          'extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min AND '
                                 'events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and turned(d, 'ws30r', e)
    return meta, I3.on('ws10r', k), yes_min(0.829, 0.817, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


@idea(92)
def i92():
    meta = dict(idea='ws60r\'s turn reads without the alternation gate: a ws10r E1 extremum with quick return, ws60r\'s 2 h '
                     'extremum at or before its row (87) and ws60r\'s latest seam jump agreeing (52) - no read of the '
                     'latest ws60r-to-oob, so the 09-29 O->O pair and the first event are reachable',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r 2 h extremum as idea 87; ' + SEAM_TXT +
                                                         ' (ws60r jump)',
                condition='a ws10r trough with (known row - trough row) <= 60 min AND the row of ws60r\'s 2 h min <= the '
                          'trough\'s row AND ws60r\'s latest seam jump > 0 -> over77; peaks mirror -> under23; ' + W60_TXT +
                          '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.85 on both tables AND events_predicted >= 15 on both')
    k = lambda d, e: quick(d, e) and turned60(d, e) and jump60(d, e)
    return meta, I3.on('ws10r', k), yes_min(0.85, 0.85, lambda a, b: a['events_predicted'] >= 15 and
                                            b['events_predicted'] >= 15)


@idea(93)
def i93():
    meta = dict(idea='both of his seam reads on the long-lead line: ws30r extremum known at r10 of an own seam whose jump '
                     'AND post-jump direction both point away from it (E-seam-both), alternation, W60',
                lines=['ws30r', 'ws60r'], extremum_rule=h6d.ESEAMB_TXT + ' (on ws30r: seams at hh:00 / hh:30; r10 = the '
                                                                       'row read 9.92 min after the seam)',
                condition='a ws30r E-seam-both trough while the latest ws60r-to-oob is an under23 -> over77; a peak while '
                          'the latest is an over77 -> under23; ' + W60_TXT + '; base = every ws30r E-seam-both extremum, '
                          'same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both AND '
                                 'events_predicted >= 10 on both')

    def f(d):
        ex = h6d.ext_seam_both(d, 'ws30r')
        return w60(d, ex, lambda e: g29(d, e)), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450 and
                            a['events_predicted'] >= 10 and b['events_predicted'] >= 10)


def w60_ext_val(d, T, s):
    lo = max(0, T - d['lb']); seg = d['ws60r'][lo:T + 1]
    return float(seg.min() if s == 1 else seg.max())


@idea(94)
def i94():
    meta = dict(idea='depth read against the slow line instead of a fixed level: idea 29 kept only when the ws10r '
                     'extremum went beyond ws60r\'s own 2 h extremum (trough value < ws60r\'s 2 h min; peak value > '
                     'ws60r\'s 2 h max)',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r\'s 2 h min / max over [T-2h, T], '
                                                                 'known at T',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND trough value < min(ws60r over '
                          '[T-2h, T]) -> over77; peaks mirror (peak value > max(ws60r over [T-2h, T])) -> under23; ' +
                          W60_TXT + '; base = every ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.829 / 0.817 (idea 29 + 0.05) on 1min / 3min AND '
                                 'events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and (e['val'] < w60_ext_val(d, e['known'], 1) if e['side'] == 1 else
                                    e['val'] > w60_ext_val(d, e['known'], -1))
    return meta, I3.on('ws10r', k), yes_min(0.829, 0.817, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


@idea(95)
def i95():
    meta = dict(idea='ws3r (his "add ws3r") as the predictor line under idea 88\'s gates: a ws3r E1 extremum with '
                     'alternation, ws60r\'s 2 h extremum at or before its row, and ws60r\'s latest seam jump agreeing',
                lines=['ws3r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws3r); ws60r 2 h extremum as idea 87; ' + SEAM_TXT +
                                                        ' (ws60r jump)',
                condition='a ws3r trough while the latest ws60r-to-oob is an under23 AND the row of ws60r\'s 2 h min <= '
                          'the trough\'s row AND ws60r\'s latest seam jump > 0 -> over77; peaks mirror -> under23; ' +
                          W60_TXT + '; base = every ws3r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and turned60(d, e) and jump60(d, e)
    return meta, I3.on('ws3r', k), yes_min(0.90, 0.90, lambda a, b: a['events_predicted'] >= 14 and
                                           b['events_predicted'] >= 14)


def jump_at(d, line, T):
    _, _, lj, _ = h6c.seams(d, line)
    return lj[T]


@idea(96)
def i96():
    meta = dict(idea='the size of the seam jump that makes the ws30r extremum known: idea 63 kept only when that ws30r '
                     'jump is >= its own median seam step in the window (|jump| median over the 336 in-window ws30r seams: '
                     '6.25 on the 1-minute table, 6.32 on the 3-minute table)',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r: seams at hh:00 / hh:30)',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 AND the ws30r jump at its '
                          'known row >= the table\'s median |ws30r seam jump| -> over77; peaks mirror (jump <= -median) '
                          '-> under23; ' + W60_TXT + '; base = every ws30r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both AND '
                                 'events_predicted >= 9 on both')
    med = {'1min': 6.25, '3min': 6.32}

    def f(d):
        ex = ex30(d); m = med[d['k']]
        return w60(d, ex, lambda e: g29(d, e) and jump_at(d, 'ws30r', e['known']) * e['side'] >= m), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450 and
                            a['events_predicted'] >= 9 and b['events_predicted'] >= 9)


def big30(d, e):
    m = {'1min': 6.25, '3min': 6.32}[d['k']]
    return jump_at(d, 'ws30r', e['known']) * e['side'] >= m


@idea(97)
def i97():
    meta = dict(idea='the ws30r branch alone with two ways in: idea 63 kept when the ws30r E-seam extremum is deep (64: '
                     'trough <= 20 / peak >= 80) OR its seam jump is >= the median (96)',
                lines=['ws30r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws30r: seams at hh:00 / hh:30)',
                condition='a ws30r E-seam trough while the latest ws60r-to-oob is an under23 AND (trough <= 20 OR the '
                          'ws30r jump at its known row >= the table\'s median |ws30r seam jump|, 6.25 / 6.32) -> over77; '
                          'peaks mirror (>= 80 OR jump <= -median) -> under23; ' + W60_TXT + '; base = every ws30r E-seam '
                          'extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND median lead >= 450 on both AND '
                                 'events_predicted >= 10 on both')

    def f(d):
        ex = ex30(d)
        return w60(d, ex, lambda e: g29(d, e) and (deep_self(e) or big30(d, e))), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['median_lead_min'] >= 450 and b['median_lead_min'] >= 450 and
                            a['events_predicted'] >= 10 and b['events_predicted'] >= 10)


def first_per_gap(d, preds):
    """keep only the earliest in-window prediction after each ws60r-to-oob (one per gap between events; the gap is
    known causally: it starts at the latest event row at or before T)."""
    out, seen = [], set()
    for p in sorted(preds, key=lambda q: q[0]):
        T = p[0]
        if not d['in_window'][T]:
            continue
        g = int(d['nxt'][T])
        if g in seen:
            continue
        seen.add(g); out.append(p)
    return out


@idea(98)
def i98():
    meta = dict(idea='the earliest signal per gap: idea 84\'s predictions cut to the FIRST one after each ws60r-to-oob '
                     '(one per gap), so each prediction is one episode and the lead is that first signal\'s lead',
                lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ' + h6c.ESEAM_TXT +
                                                                ' (on ws30r); ' + SEAM_TXT + ' (ws60r jump)',
                condition='idea 84\'s rule; of its predictions only the earliest known row after the latest ws60r-to-oob '
                          'is kept (the gap is the stretch from the latest event at or before T to the next one); ' +
                          W60_TXT + '; base = every ws10r E1 extremum and every ws30r E-seam extremum, same window, also '
                                    'cut to the first per gap',
                yes_if='yes if on BOTH tables: correct >= 13 of the first-per-gap predictions AND median lead >= 390 '
                       '(the predictions count is <= 16 gaps, so STD\'s >= 20 cannot apply; held >= 5 of 7 days still '
                       'applies)')

    def f(d):
        p, b = I[84]()[1](d)
        return first_per_gap(d, p), first_per_gap(d, b)

    def y(r1, r3):
        return all(r['correct'] >= 13 and r['median_lead_min'] is not None and r['median_lead_min'] >= 390 and
                   r['days_held'] >= 5 for r in (r1, r3))
    return meta, f, y


@idea(99)
def i99():
    meta = dict(idea='does idea 96 carry to another line: ws15r E-seam extremum (known at its own 15-min seam) kept only '
                     'when that ws15r jump is >= ws15r\'s own median seam step in the window (|jump| median over the 672 '
                     'in-window ws15r seams: 6.85 on the 1-minute table, 7.07 on the 3-minute table), alternation, W60',
                lines=['ws15r', 'ws60r'], extremum_rule=h6c.ESEAM_TXT + ' (on ws15r: seams every 15 min from midnight)',
                condition='a ws15r E-seam trough while the latest ws60r-to-oob is an under23 AND the ws15r jump at its '
                          'known row >= the table\'s median |ws15r seam jump| -> over77; peaks mirror (jump <= -median) '
                          '-> under23; ' + W60_TXT + '; base = every ws15r E-seam extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.90 on both tables AND events_predicted >= 8 on both')
    med = {'1min': 6.85, '3min': 7.07}

    def f(d):
        ex = h6c.ext_seam(d, 'ws15r'); m = med[d['k']]
        return w60(d, ex, lambda e: g29(d, e) and jump_at(d, 'ws15r', e['known']) * e['side'] >= m), w60(d, ex)
    return meta, f, yes_min(0.90, 0.90, lambda a, b: a['events_predicted'] >= 8 and b['events_predicted'] >= 8)


@idea(100)
def i100():
    meta = dict(idea='his "any seam" on ws60r: idea 52 with ws60r\'s step at the latest 30-min seam (hh:00 OR hh:30) in '
                     'place of its latest own hh:00 seam jump - the ws60r mirror of idea 77\'s ws30r-on-15-min test',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r); ws60r step = ws60r[r0] - ws60r[r0-1] at the '
                                                                 'latest seam r0 <= T of the 30-min grid (hh:00, hh:30)',
                condition='a ws10r trough while the latest ws60r-to-oob is an under23 AND ws60r\'s step at the latest '
                          '30-min seam > 0 -> over77; peaks mirror (step < 0) -> under23; ' + W60_TXT + '; base = every '
                          'ws10r E1 extremum, same window',
                yes_if=STD_YES + '; AND precision >= 0.909 / 0.868 (idea 52, own hh:00 seam) on 1min / 3min AND '
                                 'events_predicted >= 14 on both')
    k = lambda d, e: g29(d, e) and h6d.grid_step(d, 'ws60r', 30)[e['known']] * e['side'] > 0
    return meta, I3.on('ws10r', k), yes_min(0.909, 0.868, lambda a, b: a['events_predicted'] >= 14 and
                                            b['events_predicted'] >= 14)


if __name__ == '__main__':
    n = int(sys.argv[1])
    meta, f, yes = I[n]()
    if '--show' in sys.argv:
        for k in ('1min', '3min'):
            d = h6b.load(k); p, b = f(d)
            r, bb = h6b.score(d, p, b)
            print(h6b.line_s(k, r, bb))
            h6d.show(d, p, k)
        sys.exit()
    rec = h6b.run(n, meta, f, yes, dry=False, learned='')
    import json
    p = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/ledger.jsonl'
    L = [json.loads(l) for l in open(p)]
    for r in L:
        if r['n'] == n:
            r['script'] = 'agent06/ideas4.py (idea %d: python3 ideas4.py %d)' % (n, n)
    with open(p, 'w') as fh:
        for r in L:
            fh.write(json.dumps(r) + '\n')
    for k in ('1min', '3min'):
        d = h6b.load(k); pr, _ = f(d)
        h6d.show(d, pr, k)
