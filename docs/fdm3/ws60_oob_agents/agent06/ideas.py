"""agent06 ideas - one function per ledger entry. Each returns its text (idea, lines, extremum_rule, condition, yes_if)
and a function d -> (preds, base_preds). yes_if is written in code before the run (std_yes unless stated).

run:  python3 ideas.py N      (runs idea N on 1min and 3min, prints a summary, appends ledger entry N)
"""
import sys
import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import h6

STD_YES = ('yes if on BOTH tables: precision >= base precision + 0.10, predictions >= 20, and the idea holds '
           '(day precision > day base precision) on >= 5 of 7 days')


def std_yes(r1, r3):
    ok = True
    for r in (r1, r3):
        if r['predictions'] < 20 or r['precision'] is None or r['precision'] < r['base_precision'] + 0.10 \
                or r['days_held'] < 5:
            ok = False
    return ok


E1_TXT = ('E1: on a cross over 50 at row b the trough is the minimum of the line over the 2 hour lookback [b-2h, b]; '
          'on a cross under 50 the peak is the maximum over [b-2h, b]; known at row b; a new extremum only when it '
          'sits on a different row from the previous one of that kind')


def E2_TXT(delta):
    return ('E2(delta %s): after the line crosses under 50 the trough is the minimum over the 2 hour lookback inside '
            'that under-50 stretch; known at the first row the line is >= that minimum + %s; one trough per stretch. '
            'Peaks mirror it (after a cross over 50, known at <= maximum - %s)' % (delta, delta, delta))


def sides(ex):
    return [(e['known'], e['side']) for e in ex]


I = {}


def idea(n):
    def w(f):
        I[n] = f
        return f
    return w


@idea(1)
def i01():
    meta = dict(idea='a shallow ws30r extremum (trough >= 30, peak <= 70) predicts ws60r-to-oob', lines=['ws30r'],
                extremum_rule=E1_TXT, condition='trough value >= 30 -> over77; peak value <= 70 -> under23',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws30r')
        p = [(e['known'], e['side']) for e in ex if (e['side'] == 1 and e['val'] >= 30) or
             (e['side'] == -1 and e['val'] <= 70)]
        return p, sides(ex)
    return meta, f, std_yes


@idea(2)
def i02():
    meta = dict(idea='a ws30r extremum agrees with the side of 50 that ws60r last crossed to', lines=['ws30r', 'ws60r'],
                extremum_rule=E1_TXT,
                condition='a ws30r trough known while ws60r\'s latest 50-cross was over 50 -> over77; a ws30r peak '
                          'known while ws60r\'s latest 50-cross was under 50 -> under23 (ws60r read at the known row)',
                yes_if=STD_YES)

    def f(d):
        ex = h6.ext_close(d, 'ws30r')
        ph = h6.phase(d['ws60r'])
        p = [(e['known'], e['side']) for e in ex if ph[e['known']] == e['side']]
        return p, sides(ex)
    return meta, f, std_yes


def phase_agree(line, ctx, ext='E1', delta=None):
    def f(d):
        ex = h6.ext_close(d, line) if ext == 'E1' else h6.ext_turn(d, line, delta)
        ph = h6.phase(d[ctx])
        return [(e['known'], e['side']) for e in ex if ph[e['known']] == e['side']], sides(ex)
    return f


@idea(3)
def i03():
    meta = dict(idea='a ws15r extremum agrees with the side of 50 that ws30r last crossed to (no ws60r read)',
                lines=['ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws15r)',
                condition='a ws15r trough known while ws30r\'s latest 50-cross was over 50 -> over77; a ws15r peak '
                          'known while ws30r\'s latest 50-cross was under 50 -> under23',
                yes_if=STD_YES)
    return meta, phase_agree('ws15r', 'ws30r'), std_yes


@idea(4)
def i04():
    meta = dict(idea='a ws10r extremum agrees with the side of 50 that ws30r last crossed to',
                lines=['ws10r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough known while ws30r\'s latest 50-cross was over 50 -> over77; a ws10r peak '
                          'known while ws30r\'s latest 50-cross was under 50 -> under23',
                yes_if=STD_YES)
    return meta, phase_agree('ws10r', 'ws30r'), std_yes


@idea(5)
def i05():
    meta = dict(idea='a ws5r extremum agrees with the side of 50 that ws30r last crossed to',
                lines=['ws5r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws5r)',
                condition='a ws5r trough known while ws30r\'s latest 50-cross was over 50 -> over77; a ws5r peak '
                          'known while ws30r\'s latest 50-cross was under 50 -> under23',
                yes_if=STD_YES)
    return meta, phase_agree('ws5r', 'ws30r'), std_yes


def last_ext_before(ex, T, side):
    """the latest extremum of `side` in ex known at or before row T (ex is sorted by known)."""
    best = None
    for e in ex:
        if e['known'] > T:
            break
        if e['side'] == side:
            best = e
    return best


@idea(6)
def i06():
    meta = dict(idea='idea 4 plus the depth of ws30r\'s last trough / peak (deep ws30r extremum before its 50-cross)',
                lines=['ws10r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r and on ws30r)',
                condition='a ws10r trough known while ws30r\'s latest 50-cross was over 50 AND ws30r\'s latest trough '
                          '(E1) value <= 20 -> over77; a ws10r peak known while ws30r\'s latest 50-cross was under 50 '
                          'AND ws30r\'s latest peak (E1) value >= 80 -> under23',
                yes_if=STD_YES + '; AND precision >= idea 4 precision + 0.05 on both tables (0.723 1min, 0.679 3min)')

    def f(d):
        e10 = h6.ext_close(d, 'ws10r'); e30 = h6.ext_close(d, 'ws30r')
        ph = h6.phase(d['ws30r'])
        p = []
        for e in e10:
            if ph[e['known']] != e['side']:
                continue
            l = last_ext_before(e30, e['known'], e['side'])
            if l and ((e['side'] == 1 and l['val'] <= 20) or (e['side'] == -1 and l['val'] >= 80)):
                p.append((e['known'], e['side']))
        return p, sides(e10)

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.773 and r3['precision'] >= 0.729
    return meta, f, y


@idea(7)
def i07():
    meta = dict(idea='idea 4 with the ws10r extremum known earlier: E2 (a 10-point turn) instead of the 50 re-cross',
                lines=['ws10r', 'ws30r'], extremum_rule=E2_TXT(10) + ' (on ws10r)',
                condition='a ws10r trough (E2, delta 10) known while ws30r\'s latest 50-cross was over 50 -> over77; '
                          'a ws10r peak (E2) known while ws30r\'s latest 50-cross was under 50 -> under23',
                yes_if=STD_YES)
    return meta, phase_agree('ws10r', 'ws30r', 'E2', 10), std_yes


@idea(8)
def i08():
    meta = dict(idea='a ws10r extremum agrees with the side of 50 that ws60r last crossed to',
                lines=['ws10r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough known while ws60r\'s latest 50-cross was over 50 -> over77; a ws10r peak '
                          'known while ws60r\'s latest 50-cross was under 50 -> under23',
                yes_if=STD_YES)
    return meta, phase_agree('ws10r', 'ws60r'), std_yes


def multi_agree(line, ctxs, ext='E1', delta=None):
    def f(d):
        ex = h6.ext_close(d, line) if ext == 'E1' else h6.ext_turn(d, line, delta)
        phs = [h6.phase(d[c]) for c in ctxs]
        return [(e['known'], e['side']) for e in ex if all(ph[e['known']] == e['side'] for ph in phs)], sides(ex)
    return f


@idea(9)
def i09():
    meta = dict(idea='a ws10r extremum agrees with the 50-side of BOTH ws15r and ws30r',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough known while the latest 50-cross of ws15r AND of ws30r was over 50 -> over77; '
                          'a ws10r peak known while both latest 50-crosses were under 50 -> under23',
                yes_if=STD_YES)
    return meta, multi_agree('ws10r', ['ws15r', 'ws30r']), std_yes


@idea(10)
def i10():
    meta = dict(idea='a ws5r extremum agrees with the 50-side of ws10r, ws15r AND ws30r',
                lines=['ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws5r)',
                condition='a ws5r trough known while the latest 50-cross of ws10r, ws15r and ws30r was over 50 -> '
                          'over77; a ws5r peak known while all three latest 50-crosses were under 50 -> under23',
                yes_if=STD_YES)
    return meta, multi_agree('ws5r', ['ws10r', 'ws15r', 'ws30r']), std_yes


@idea(11)
def i11():
    meta = dict(idea='a ws10r extremum agrees with the side of 50 that ws15r last crossed to (ws15r alone as context)',
                lines=['ws10r', 'ws15r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough known while ws15r\'s latest 50-cross was over 50 -> over77; a ws10r peak '
                          'known while ws15r\'s latest 50-cross was under 50 -> under23',
                yes_if=STD_YES)
    return meta, phase_agree('ws10r', 'ws15r'), std_yes


@idea(12)
def i12():
    meta = dict(idea='idea 9 restricted to a shallow ws10r extremum (trough >= 25, peak <= 75)',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='idea 9 (ws10r trough while ws15r and ws30r latest 50-cross over 50 -> over77; mirror for '
                          'peaks) AND the ws10r trough value >= 25 / peak value <= 75',
                yes_if=STD_YES + '; AND precision >= idea 9 precision + 0.05 on both tables (0.861 1min, 0.791 3min)')

    def f(d):
        p, b = multi_agree('ws10r', ['ws15r', 'ws30r'])(d)
        ex = {e['known']: e for e in h6.ext_close(d, 'ws10r')}
        q = [(T, s) for T, s in p if (s == 1 and ex[T]['val'] >= 25) or (s == -1 and ex[T]['val'] <= 75)]
        return q, b

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.861 and r3['precision'] >= 0.791
    return meta, f, y


@idea(13)
def i13():
    meta = dict(idea='a ws10r extremum when the latest same-kind extremum of BOTH ws15r and ws30r was deep',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough known while the latest E1 trough of ws15r AND of ws30r (known at or before '
                          'that row) are both <= 20 -> over77; a ws10r peak while the latest E1 peaks of ws15r and '
                          'ws30r are both >= 80 -> under23 (no 50-side read)',
                yes_if=STD_YES)

    def f(d):
        e10 = h6.ext_close(d, 'ws10r'); o = [h6.ext_close(d, l) for l in ('ws15r', 'ws30r')]
        p = []
        for e in e10:
            ok = True
            for ex in o:
                l = last_ext_before(ex, e['known'], e['side'])
                if not l or not ((e['side'] == 1 and l['val'] <= 20) or (e['side'] == -1 and l['val'] >= 80)):
                    ok = False
            if ok:
                p.append((e['known'], e['side']))
        return p, sides(e10)
    return meta, f, std_yes


def depth_gate(pred_line, ctx_lines, lo, hi, ext='E1'):
    """predictor extremum on pred_line, kept when every ctx line's latest same-kind E1 extremum is deep
    (trough <= lo, peak >= hi)."""
    def f(d):
        ep = h6.ext_close(d, pred_line)
        o = [h6.ext_close(d, l) for l in ctx_lines]
        p = []
        for e in ep:
            ok = True
            for ex in o:
                l = last_ext_before(ex, e['known'], e['side'])
                if not l or not ((e['side'] == 1 and l['val'] <= lo) or (e['side'] == -1 and l['val'] >= hi)):
                    ok = False
            if ok:
                p.append((e['known'], e['side']))
        return p, sides(ep)
    return f


@idea(14)
def i14():
    meta = dict(idea='idea 13 with ws30r\'s depth only (ws15r\'s depth dropped)',
                lines=['ws10r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws30r)',
                condition='a ws10r trough known while ws30r\'s latest E1 trough is <= 20 -> over77; a ws10r peak while '
                          'ws30r\'s latest E1 peak is >= 80 -> under23',
                yes_if=STD_YES)
    return meta, depth_gate('ws10r', ['ws30r'], 20, 80), std_yes


@idea(15)
def i15():
    meta = dict(idea='idea 13 with a looser depth: ws15r and ws30r latest trough <= 30 / peak >= 70',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough known while the latest E1 trough of ws15r AND ws30r are both <= 30 -> over77; '
                          'a ws10r peak while their latest E1 peaks are both >= 70 -> under23',
                yes_if=STD_YES)
    return meta, depth_gate('ws10r', ['ws15r', 'ws30r'], 30, 70), std_yes


@idea(16)
def i16():
    meta = dict(idea='the union of idea 9 (ws15r and ws30r 50-side) and idea 13 (ws15r and ws30r deep last extremum)',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough known while EITHER (ws15r and ws30r latest 50-cross over 50) OR (ws15r and '
                          'ws30r latest E1 trough both <= 20) -> over77; peaks mirror (under 50 / peaks >= 80) -> under23',
                yes_if=STD_YES + '; AND events_predicted > idea 9 (16 1min, 13 3min) on both tables')

    def f(d):
        a, b = multi_agree('ws10r', ['ws15r', 'ws30r'])(d)
        c, _ = depth_gate('ws10r', ['ws15r', 'ws30r'], 20, 80)(d)
        return sorted(set(a) | set(c)), b

    def y(r1, r3):
        return std_yes(r1, r3) and r1['events_predicted'] > 16 and r3['events_predicted'] > 13
    return meta, f, y


@idea(17)
def i17():
    meta = dict(idea='x-axis positioning: a ws10r extremum whose row sits within the 2 hour lookback of the latest '
                     'same-kind extremum rows of ws15r and ws30r (the three extrema bunched on the x axis)',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough known at row T; the latest E1 troughs of ws15r and ws30r known at or before T '
                          'both SIT within 2 h (|row difference| <= 2 h) of the ws10r trough\'s row -> over77; peaks '
                          'mirror -> under23 (no depth, no 50-side read)',
                yes_if=STD_YES)

    def f(d):
        lb = d['lb']
        ep = h6.ext_close(d, 'ws10r'); o = [h6.ext_close(d, l) for l in ('ws15r', 'ws30r')]
        p = []
        for e in ep:
            ok = True
            for ex in o:
                l = last_ext_before(ex, e['known'], e['side'])
                if not l or abs(l['at'] - e['at']) > lb:
                    ok = False
            if ok:
                p.append((e['known'], e['side']))
        return p, sides(ep)
    return meta, f, std_yes


@idea(18)
def i18():
    meta = dict(idea='idea 13 split: only the part while ws30r has NOT yet crossed back through 50 (the early half)',
                lines=['ws10r', 'ws15r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='idea 13 (ws10r trough while ws15r and ws30r latest E1 troughs both <= 20 -> over77; peaks '
                          '>= 80 -> under23) AND ws30r\'s latest 50-cross is still on the extremum\'s side '
                          '(under 50 for a trough, over 50 for a peak)',
                yes_if=STD_YES + '; AND median lead >= idea 13 median lead (315.5 1min, 319.5 3min) on both tables')

    def f(d):
        p, b = depth_gate('ws10r', ['ws15r', 'ws30r'], 20, 80)(d)
        ph = h6.phase(d['ws30r'])
        return [(T, s) for T, s in p if ph[T] == -s], b

    def y(r1, r3):
        return (std_yes(r1, r3) and r1['median_lead_min'] >= 315.5 and r3['median_lead_min'] >= 319.5)
    return meta, f, y


def guard60(p, d):
    """keep a trough only when ws60r <= 77 at its known row, a peak only when ws60r >= 23 (ws60r has not yet passed
    the threshold it is predicted to cross)."""
    w = d['ws60r']
    return [(T, s) for T, s in p if (s == 1 and w[T] <= 77) or (s == -1 and w[T] >= 23)]


def u16(d):
    a, b = multi_agree('ws10r', ['ws15r', 'ws30r'])(d)
    c, _ = depth_gate('ws10r', ['ws15r', 'ws30r'], 20, 80)(d)
    return sorted(set(a) | set(c)), b


@idea(19)
def i19():
    meta = dict(idea='idea 16 with a ws60r level guard: no trough prediction while ws60r is already over 77, no peak '
                     'prediction while ws60r is already under 23',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='idea 16 AND (trough: ws60r <= 77 at the known row; peak: ws60r >= 23 at the known row)',
                yes_if=STD_YES + '; AND precision >= idea 16 precision + 0.05 on both tables (0.832 1min, 0.777 3min)')

    def f(d):
        p, b = u16(d)
        return guard60(p, d), b

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.832 and r3['precision'] >= 0.777
    return meta, f, y


@idea(20)
def i20():
    meta = dict(idea='x-axis order: a ws10r extremum that sits more than 2 h AFTER the latest same-kind extremum of '
                     'ws30r (ws30r made its extremum first; ws10r\'s is a later, separate one)',
                lines=['ws10r', 'ws30r'], extremum_rule=E1_TXT + ' (on ws10r, ws30r)',
                condition='a ws10r trough known at T whose row (at) is > 2 h after the row of ws30r\'s latest E1 trough '
                          'known at or before T -> over77; peaks mirror -> under23 (no depth, no 50-side read)',
                yes_if=STD_YES)

    def f(d):
        lb = d['lb']
        ep = h6.ext_close(d, 'ws10r'); e30 = h6.ext_close(d, 'ws30r')
        p = []
        for e in ep:
            l = last_ext_before(e30, e['known'], e['side'])
            if l and e['at'] - l['at'] > lb:
                p.append((e['known'], e['side']))
        return p, sides(ep)
    return meta, f, std_yes


def union_gate(pred, lo=20, hi=80):
    def f(d):
        a, b = multi_agree(pred, ['ws15r', 'ws30r'])(d)
        c, _ = depth_gate(pred, ['ws15r', 'ws30r'], lo, hi)(d)
        return sorted(set(a) | set(c)), b
    return f


@idea(21)
def i21():
    meta = dict(idea='idea 19\'s gates (ws15r+ws30r 50-side OR ws15r+ws30r deep last extremum, plus the ws60r level '
                     'guard) on ws5r extrema instead of ws10r',
                lines=['ws5r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws5r, ws15r, ws30r)',
                condition='a ws5r trough known while (ws15r and ws30r latest 50-cross over 50) OR (ws15r and ws30r '
                          'latest E1 trough both <= 20), AND ws60r <= 77 -> over77; peaks mirror (ws60r >= 23) -> under23',
                yes_if=STD_YES)

    def f(d):
        p, b = union_gate('ws5r')(d)
        return guard60(p, d), b
    return meta, f, std_yes


@idea(22)
def i22():
    meta = dict(idea='idea 13 (ws15r+ws30r deep last extremum) with the ws60r level guard',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough known while the latest E1 trough of ws15r AND ws30r are both <= 20 AND '
                          'ws60r <= 77 -> over77; a ws10r peak while their latest E1 peaks are both >= 80 AND '
                          'ws60r >= 23 -> under23',
                yes_if=STD_YES + '; AND precision >= 0.80 on both tables')

    def f(d):
        p, b = depth_gate('ws10r', ['ws15r', 'ws30r'], 20, 80)(d)
        return guard60(p, d), b

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.80 and r3['precision'] >= 0.80
    return meta, f, y


@idea(23)
def i23():
    meta = dict(idea='idea 9 (ws15r+ws30r 50-side) with the ws60r level guard',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r)',
                condition='a ws10r trough known while ws15r and ws30r latest 50-cross were over 50 AND ws60r <= 77 -> '
                          'over77; a ws10r peak while both were under 50 AND ws60r >= 23 -> under23',
                yes_if=STD_YES + '; AND precision >= 0.85 on 1min and >= 0.80 on 3min')

    def f(d):
        p, b = multi_agree('ws10r', ['ws15r', 'ws30r'])(d)
        return guard60(p, d), b

    def y(r1, r3):
        return std_yes(r1, r3) and r1['precision'] >= 0.85 and r3['precision'] >= 0.80
    return meta, f, y


@idea(24)
def i24():
    meta = dict(idea='a ws15r extremum with ws30r alone as both gates (50-side OR deep last extremum) and the ws60r '
                     'level guard',
                lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws15r, ws30r)',
                condition='a ws15r trough known while (ws30r latest 50-cross over 50) OR (ws30r latest E1 trough <= 20), '
                          'AND ws60r <= 77 -> over77; peaks mirror (under 50 / peak >= 80 / ws60r >= 23) -> under23',
                yes_if=STD_YES)

    def f(d):
        a, b = phase_agree('ws15r', 'ws30r')(d)
        c, _ = depth_gate('ws15r', ['ws30r'], 20, 80)(d)
        return guard60(sorted(set(a) | set(c)), d), b
    return meta, f, std_yes


@idea(25)
def i25():
    meta = dict(idea='idea 19 with the 50-side gate read on ws15r ALONE (the lead carrier from idea 11) instead of '
                     'ws15r AND ws30r',
                lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=E1_TXT + ' (on ws10r, ws15r, ws30r)',
                condition='a ws10r trough known while (ws15r latest 50-cross over 50) OR (ws15r and ws30r latest E1 '
                          'trough both <= 20), AND ws60r <= 77 -> over77; peaks mirror (under 50 / peaks >= 80 / '
                          'ws60r >= 23) -> under23',
                yes_if=STD_YES + '; AND median lead >= idea 19 median lead (270 1min, 309 3min) on both tables')

    def f(d):
        a, b = phase_agree('ws10r', 'ws15r')(d)
        c, _ = depth_gate('ws10r', ['ws15r', 'ws30r'], 20, 80)(d)
        return guard60(sorted(set(a) | set(c)), d), b

    def y(r1, r3):
        return std_yes(r1, r3) and r1['median_lead_min'] >= 270 and r3['median_lead_min'] >= 309
    return meta, f, y


def run(n):
    meta, f, yes = I[n]()
    out = {}
    for k in ('1min', '3min'):
        d = h6.load(k)
        p, b = f(d)
        out[k] = (d, h6.score(d, p), h6.score(d, b))
        print(h6.line_s(k, out[k][1], out[k][2]))
    e = h6.entry(out['1min'][0], out['3min'][0], out['1min'][1], out['1min'][2], out['3min'][1], out['3min'][2])
    res = 'yes' if yes(e['1min'], e['3min']) else 'no'
    rec = {'n': n}
    rec.update(meta)
    rec['base'] = e['base']
    rec['1min'] = e['1min']
    rec['3min'] = e['3min']
    rec['result'] = res
    rec['script'] = 'agent06/ideas.py (idea %d: python3 ideas.py %d)' % (n, n)
    print('RESULT', res)
    return rec


if __name__ == '__main__':
    import json
    n = int(sys.argv[1])
    learned = sys.argv[2] if len(sys.argv) > 2 else ''
    rec = run(n)
    if '--dry' not in sys.argv:
        rec['learned'] = learned
        # an entry n replaces nothing: refuse if n is already in the ledger
        try:
            have = [json.loads(l)['n'] for l in open(h6.AG + '/agent06/ledger.jsonl')]
        except FileNotFoundError:
            have = []
        assert n not in have, 'idea %d already in the ledger' % n
        h6.append(rec)
