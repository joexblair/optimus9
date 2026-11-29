"""agent03 ideas, sitting 4 (ledger entries 76+), HIS 1129 rules: events '50-crossed' (17 per table), base at ws60r's
own level per kind (h3.base_at_level_kind), the event-order control (idea 26's rule) at the idea's own rows.
python3 ideas4.py N [--write] [--learned "..."] [--events]  -> runs idea N on the 1-minute and 3-minute tables; --write
appends its ledger entry. Every idea's yes_if is written here BEFORE its run; the yes function is that text in code.
Scoring per idea: 'next' = the standard rule (correct when the next ws60r-to-oob is the predicted kind); 'leg' = h3.leg_ok
(also needs ws60r not to cross 50 the other way before that event), stated in the idea when used."""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import numpy as np
import h3 as H
import ideas3 as I3
from ideas2 import R1_TEXT, at, multi, cond35, oob_side, cross_rows, first_oob_since_50, oob_episode_since, \
    w_not_oob_since_50, first_oob_since_50_same, union
from ideas3 import yes3, short3, side_in, LEG_TEXT, c59, c63, seam_held, line_seam_held, SEAMHELD

IDEAS = {}
L5 = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r']
TF = {'ws3r': 3, 'ws5r': 5, 'ws10r': 10, 'ws15r': 15, 'ws30r': 30, 'ws60r': 60}
C68 = ('idea 59 condition (50 < ws60r <= 77 for a trough / 23 <= ws60r < 50 for a peak; no ws60r > 77 / < 23 since its '
       'last cross over / under 50; the row at least 10 min after the first 60-min seam row at or after that cross) OR '
       'idea 63 condition (23 <= ws60r < 50 for a trough / 50 < ws60r <= 77 for a peak; ws30r > 77 / < 23 in its first '
       'over-77 / under-23 stretch since ws60r last crossed under / over 50)')


def idea(n, yes, ok='next', **meta):
    def reg(fn):
        meta['yes_fn'] = yes; meta['ok'] = ok
        IDEAS[n] = (meta, fn)
        return fn
    return reg


def finish(n, out, write, learned=''):
    meta, _ = IDEAS[n]
    yes = meta['yes_fn'](out)
    print('RESULT', 'yes' if yes else 'no')
    if write:
        e = {k: meta[k] for k in ('idea', 'lines', 'extremum_rule', 'condition', 'yes_if')}
        e['events_rule'] = '50-crossed'
        e['scoring'] = meta['ok']
        e['base'] = {}
        for k in out:
            b = out[k][1]
            e['base'][k] = dict(H.slim(b), rule=meta.get('base_text', ''))
            for f in ('base_at_level', 'base_at_level_per_day', 'at_level', 'at_level_by_kind',
                      'D_base_at_level_mixed_kinds'):
                if f in b:
                    e['base'][k][f] = b[f]
        for k in out:
            r = out[k][0]
            e[k] = dict(H.slim(r), days_held=r['days_held'], order_control=r['order_control'],
                        per_event=[[a[0], a[1], None if a[2] is None else round(a[2], 1), a[3], a[4]]
                                   for a in H.per_event(out, k)])
        e['result'] = 'yes' if yes else 'no'
        e['script'] = 'agent03/ideas4.py %d' % n
        e['learned'] = learned
        print('ledger n', H.append(e))


BASE5 = 'every R1 extremum of the 5 lines (same row and kind once), leg reading, at ws60r level per kind'


def c68(d):
    a, b = c59(d), c63(d)
    return lambda e: a(e) or b(e)


# ================================================================================================ ideas 76+
# ------------------------------------------------------------------------------------------------ 76
@idea(76, yes3(prec=0.95, lift=0.30, olift=0.05, evp=16, lead=120), ok='leg',
      idea='idea 68 on the ws5r anchor alone: a ws5r R1 trough / peak predicts under the idea 68 condition',
      lines=['ws5r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws5r R1 extremum: ' + C68 + '.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 16 of 17, median lead >= 120 min',
      base_text='every ws5r R1 extremum, leg reading, at ws60r level per kind')
def i76(d):
    return multi(d, c68(d), lines=('ws5r',))


def yes_lead(base_fn, lead1, lead3):
    """base_fn(out) AND median lead >= lead1 on the 1min table AND >= lead3 on the 3min table."""
    def f(out):
        if not base_fn(out):
            return False
        return all(out[k][0]['median_lead_min'] is not None and out[k][0]['median_lead_min'] >= L
                   for k, L in (('1min', lead1), ('3min', lead3)))
    return f


def c54(d):
    w = d['ws60r']; v = d['ws30r']; g = w_not_oob_since_50(d)
    return lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and \
        ((v[at(e)] > 77) if e['kind'] == 'trough' else (v[at(e)] < 23))


# ------------------------------------------------------------------------------------------------ 77
@idea(77, yes_lead(yes3(prec=0.95, lift=0.30, olift=0.05, evp=17), 165, 175), ok='leg',
      idea='idea 68 OR idea 54: adds the target-side rows where ws30r is already out of the fence on the target side '
           'before the ws60r 50 cross has held through a 60-min seam (to lengthen the target-side lead)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + C68 + ' OR idea 54 condition (50 < ws60r <= 77 and ws30r > 77 for a trough / '
                '23 <= ws60r < 50 and ws30r < 23 for a peak; no ws60r > 77 / < 23 since its last cross over / under 50).'
                + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted 17 of 17, median lead >= 165 min (1min) and >= 175 min '
             '(3min), i.e. longer than idea 68 (161 / 171)',
      base_text=BASE5)
def i77(d):
    a, b = c68(d), c54(d)
    return multi(d, lambda e: a(e) or b(e))


def last_ext_vals(d, kind, lines=L5):
    """per line: (known rows, values) of its R1 extremums of `kind` ('trough' / 'peak'), in known-row order."""
    out = {}
    for ln in lines:
        E = [e for e in H.ext_stretch(d, ln) if e['kind'] == kind]
        out[ln] = (np.array([e['known'] for e in E]), np.array([e['val'] for e in E]))
    return out


def depth_count(d):
    """n(t, kind): how many of the 5 lines have their most recent R1 extremum of that kind, known at or before row t,
    out of the fence (trough < 23, peak > 77)."""
    T, P = last_ext_vals(d, 'trough'), last_ext_vals(d, 'peak')
    def n(t, kind):
        S = T if kind == 'trough' else P; c = 0
        for ln, (kr, vv) in S.items():
            j = np.searchsorted(kr, t, side='right') - 1
            if j >= 0 and ((vv[j] < 23) if kind == 'trough' else (vv[j] > 77)):
                c += 1
        return c
    return n


# ------------------------------------------------------------------------------------------------ 78
@idea(78, yes3(prec=0.97, lift=0.30, olift=0.07, evp=17, lead=150), ok='leg',
      idea='depth of multiple lines\' last trough / peak (his point 2): idea 68 + at least 3 of the 5 lines have their '
           'most recent R1 trough (for a trough) / peak (for a peak), known at or before the row, out of the fence',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + C68 + ' AND the count of lines among ws3r ws5r ws10r ws15r ws30r whose most recent '
                'R1 trough known at or before the row is < 23 (peak: most recent R1 peak > 77) is >= 3.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.97, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.07, events predicted 17 of 17, median lead >= 150 min',
      base_text=BASE5)
def i78(d):
    a = c68(d); n = depth_count(d)
    return multi(d, lambda e: a(e) and n(at(e), e['kind']) >= 3)


# ------------------------------------------------------------------------------------------------ 79
@idea(79, yes3(prec=0.99, lift=0.30, olift=0.10, evp=16, lead=150), ok='leg',
      idea='the mirror of idea 78: idea 68 + at most 2 of the 5 lines have their most recent R1 trough (for a trough) / '
           'peak (for a peak), known at or before the row, out of the fence (the wrongs of idea 68 all had 3 or more)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + C68 + ' AND the count of lines among ws3r ws5r ws10r ws15r ws30r whose most recent '
                'R1 trough known at or before the row is < 23 (peak: most recent R1 peak > 77) is <= 2.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.99, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.10, events predicted >= 16 of 17, median lead >= 150 min',
      base_text=BASE5)
def i79(d):
    a = c68(d); n = depth_count(d)
    return multi(d, lambda e: a(e) and n(at(e), e['kind']) <= 2)


def line_not_deep(d, line):
    """nd(t, kind): `line`'s most recent R1 extremum of that kind known at or before t is inside the fence (trough >= 23,
    peak <= 77), or the line has none yet."""
    S = {'trough': last_ext_vals(d, 'trough', (line,))[line], 'peak': last_ext_vals(d, 'peak', (line,))[line]}
    def nd(t, kind):
        kr, vv = S[kind]; j = np.searchsorted(kr, t, side='right') - 1
        return j < 0 or ((vv[j] >= 23) if kind == 'trough' else (vv[j] <= 77))
    return nd


# ------------------------------------------------------------------------------------------------ 80
@idea(80, yes3(prec=0.99, lift=0.30, olift=0.05, evp=16, lead=150), ok='leg',
      idea='depth of one line\'s last extremum: idea 68 + ws10r\'s most recent R1 trough (for a trough) / peak (for a '
           'peak), known at or before the row, is inside the fence (trough >= 23 / peak <= 77)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines; ws10r\'s own R1 extremums are also '
                                                    'read for the depth gate.',
      condition='at the known row: ' + C68 + ' AND ws10r\'s most recent R1 trough known at or before the row is >= 23 '
                '(peak: its most recent R1 peak <= 77).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.99, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 16 of 17, median lead >= 150 min',
      base_text=BASE5)
def i80(d):
    a = c68(d); nd = line_not_deep(d, 'ws10r')
    return multi(d, lambda e: a(e) and nd(at(e), e['kind']))


def seam_step(d, line='ws60r', tf_min=60):
    """per row t: the step of `line` at the latest seam row s <= t of its TF (line[s] - line[s-1]; the seam row is the
    first row read after the seam, so the jump is in it), and the table's median |step| over all those seam rows.
    nan before the first seam row."""
    x = d[line]; sr = np.where(H.D.seam_in_row(d, tf_min))[0]; sr = sr[sr >= 1]
    st = x[sr] - x[sr - 1]; out = np.full(d['n'], np.nan)
    for i, s in enumerate(sr):
        out[s:(sr[i + 1] if i + 1 < len(sr) else d['n'])] = st[i]
    return out, float(np.median(np.abs(st)))


SEAMSTEP = ('the ws60r step at the latest 60-min seam row at or before the known row (ws60r at the seam row minus ws60r at '
            'the row before; HIS 1129 the seam jump) is towards the target (> 0 for a trough, < 0 for a peak) and its size '
            'is >= the table\'s median |ws60r step| over all 60-min seam rows (measured: 6.82 on 1min, 6.71 on 3min; the '
            'brief\'s 5 s figure is 6.32)')


# ------------------------------------------------------------------------------------------------ 81
@idea(81, yes3(prec=0.95, lift=0.30, olift=0.05, evp=15, lead=110), ok='leg',
      idea='the seam jump read as the size of the ws60r step at the 60-min seam: idea 57 + the latest 60-min seam step of '
           'ws60r is towards the target and at least the median seam step',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition (50 < ws60r <= 77 / 23 <= ws60r < 50, no ws60r > 77 / < 23 since its '
                'last cross over / under 50) AND ' + SEAMSTEP + '.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17, median lead >= 110 min',
      base_text=BASE5)
def i81(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); st, med = seam_step(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and
                 ((st[at(e)] >= med) if e['kind'] == 'trough' else (st[at(e)] <= -med)))


def first_oob_since_back_in(d, line='ws30r', hi=77, lo=23):
    """f(t, kind): `line` is out of the fence on the target side at row t (> hi for a trough, < lo for a peak) AND its
    current out-of-fence stretch is the FIRST one that began after ws60r last came back into the fence from the other
    side (a trough: ws60r's last cross over 23 from below; a peak: ws60r's last cross under 77 from above)."""
    x = d[line]; w = d['ws60r']
    xu, xd = cross_rows(x, hi, True), cross_rows(x, lo, False)
    r_up23, r_dn77 = cross_rows(w, 23, True), cross_rows(w, 77, False)
    def f(t, kind):
        if kind == 'trough':
            if not x[t] > hi: return False
            xc, rc = xu, r_up23
        else:
            if not x[t] < lo: return False
            xc, rc = xd, r_dn77
        j = np.searchsorted(rc, t, side='right') - 1
        c = rc[j] if j >= 0 else -1
        return np.searchsorted(xc, t, side='right') - np.searchsorted(xc, c, side='right') == 1
    return f


def c82(d, line='ws30r', hi=77, lo=23):
    w = d['ws60r']; f = first_oob_since_back_in(d, line, hi, lo)
    return lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77)) and f(at(e), e['kind'])


C82 = ('far side of 50 inside the fence (trough: 23 <= ws60r < 50; peak: 50 < ws60r <= 77) and ws30r > 77 (trough) / < 23 '
       '(peak) in its first over-77 / under-23 stretch since ws60r last came back into the fence from the other side '
       '(trough: ws60r\'s last cross over 23; peak: ws60r\'s last cross under 77)')


# ------------------------------------------------------------------------------------------------ 82
@idea(82, yes3(prec=0.95, lift=0.30, evp=8, lead=180), ok='leg',
      idea='idea 63 with the ws30r first-stretch counted from ws60r\'s last return into the fence from the other side '
           '(cross over 23 for a trough, under 77 for a peak) instead of from ws60r\'s last cross of 50 the other way',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + C82 + '.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, events predicted >= 8 '
             'of 17 (idea 63: 6 / 8), median lead >= 180 min',
      base_text=BASE5)
def i82(d):
    return multi(d, c82(d))


def c48(d):
    c35 = cond35(d); w = d['ws60r']; a15 = oob_episode_since(d, 'ws15r', 77, 23, True); g = w_not_oob_since_50(d)
    def c(e):
        if c35(e): return True
        t = at(e); v = w[t]
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and a15(t, e['kind']) and g(t, e['kind'])
    return c


C48 = ('idea 48 condition: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws30r > 77 / < 23 in its '
       'first stretch since ws60r last crossed under / over 50) OR (50 < ws60r <= 77 / 23 <= ws60r < 50, ws15r > 77 / < 23 '
       'in its first out-of-fence episode since ws60r last crossed over / under 50 (episode = first cross out of 23/77 '
       'until ws15r crosses back under / over 50), and ws60r not > 77 / < 23 since that ws60r 50 cross)')


# ------------------------------------------------------------------------------------------------ 83
@idea(83, yes3(prec=0.99, lift=0.30, olift=0.01, held=7, evp=16, lead=480), ok='next',
      idea='idea 48 on the ws5r anchor alone: a ws5r R1 trough / peak predicts under the idea 48 condition (standard '
           'reading)',
      lines=['ws5r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws5r R1 extremum: ' + C48 + ' (standard reading: the prediction lasts until the '
                'next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.99, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.01, held on 7 of 7 days, events predicted >= 16 of 17, median '
             'lead >= 480 min',
      base_text='every ws5r R1 extremum, at ws60r level per kind')
def i83(d):
    return multi(d, c48(d), lines=('ws5r',))


# ------------------------------------------------------------------------------------------------ 84
@idea(84, yes3(prec=0.99, lift=0.30, olift=0.01, held=7, evp=16, lead=480), ok='next',
      idea='idea 48 on the ws10r anchor alone: a ws10r R1 trough / peak predicts under the idea 48 condition (standard '
           'reading)',
      lines=['ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws10r R1 extremum: ' + C48 + ' (standard reading: the prediction lasts until the '
                'next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.99, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.01, held on 7 of 7 days, events predicted >= 16 of 17, median '
             'lead >= 480 min',
      base_text='every ws10r R1 extremum, at ws60r level per kind')
def i84(d):
    return multi(d, c48(d), lines=('ws10r',))


def first_oob_since_50_seamheld(d, line='ws30r', hi=67, lo=33, kmin=10):
    """f(t, kind): first_oob_since_50 (the line beyond hi / lo on the target side, in its first such stretch since ws60r
    last crossed 50 the other way) AND t >= (the first seam row of the line's own TF at or after the row where that
    stretch began) + kmin minutes (the stretch has held through its own seam; HIS 1129 the seam jump)."""
    f0 = first_oob_since_50(d, line, hi, lo); x = d[line]
    xu, xd = cross_rows(x, hi, True), cross_rows(x, lo, False)
    sr = np.where(H.D.seam_in_row(d, TF[line]))[0]; k = int(kmin // d['step'])
    def f(t, kind):
        if not f0(t, kind):
            return False
        xc = xu if kind == 'trough' else xd
        c = xc[np.searchsorted(xc, t, side='right') - 1]
        i = np.searchsorted(sr, c, side='left')
        return i < len(sr) and t >= sr[i] + k
    return f


# ------------------------------------------------------------------------------------------------ 85
@idea(85, yes3(prec=0.95, lift=0.30, evp=8, lead=180), ok='leg',
      idea='idea 64 (far side, ws30r at the 33/67 fence) with the seam hold on ws30r: the ws30r cross over 67 (under 33) '
           'that began its first such stretch since ws60r last crossed 50 the other way has held through the first 30-min '
           'seam row at or after it plus 10 min',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 23 <= ws60r < 50 and ws30r > 67 in its first over-67 stretch since ws60r last '
                'crossed under 50, and the row is at least 10 min after the first 30-min seam row (hh:00 / hh:30) at or '
                'after the ws30r cross over 67 that began the stretch; peak mirror (50 < ws60r <= 77, ws30r < 33).'
                + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, events predicted >= 8 '
             'of 17, median lead >= 180 min',
      base_text=BASE5)
def i85(d):
    w = d['ws60r']; f = first_oob_since_50_seamheld(d, 'ws30r', 67, 33)
    return multi(d, lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77))
                 and f(at(e), e['kind']))


def first_oob_since_ref_ev(d, line='ws30r', hi=77, lo=23):
    """f(t, kind): `line` beyond hi / lo on the target side at row t, in its FIRST such stretch that began after the
    reference row = the later of (ws60r's last cross of 50 the other way, the row of the last ws60r-to-oob at or before t).
    The last ws60r-to-oob is known at its own row (D.events, 50-crossed)."""
    x = d[line]; w = d['ws60r']; er = d['ev_row']
    xu, xd = cross_rows(x, hi, True), cross_rows(x, lo, False)
    wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    def f(t, kind):
        if kind == 'trough':
            if not x[t] > hi: return False
            xc, wc = xu, wd
        else:
            if not x[t] < lo: return False
            xc, wc = xd, wu
        j = np.searchsorted(wc, t, side='right') - 1
        c = wc[j] if j >= 0 else -1
        q = np.searchsorted(er, t, side='right') - 1
        if q >= 0:
            c = max(c, er[q])
        return np.searchsorted(xc, t, side='right') - np.searchsorted(xc, c, side='right') == 1
    return f


# ------------------------------------------------------------------------------------------------ 86
@idea(86, yes3(prec=0.95, lift=0.30, evp=8, lead=200), ok='leg',
      idea='idea 63 with the reference row moved to the later of ws60r\'s last cross of 50 the other way and the last '
           'ws60r-to-oob: ws30r\'s first out-of-fence stretch on the target side must begin after both',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> 23 <= ws60r < 50 and ws30r > 77 in its first over-77 stretch that began after '
                'the later of (ws60r\'s last cross under 50, the last ws60r-to-oob row); peak mirror (50 < ws60r <= 77, '
                'ws30r < 23, ws60r\'s last cross over 50).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.95, precision - base at level >= 0.30, events predicted >= 8 '
             'of 17, median lead >= 200 min',
      base_text=BASE5)
def i86(d):
    w = d['ws60r']; f = first_oob_since_ref_ev(d)
    return multi(d, lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77))
                 and f(at(e), e['kind']))


def after_w50(d):
    """a(e): the extremum's own row (e['at']) is after ws60r's last cross of 50 towards the target at or before the known
    row (trough: ws60r's last cross over 50; peak: its last cross under 50)."""
    w = d['ws60r']; wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    def a(e):
        wc = wu if e['kind'] == 'trough' else wd
        j = np.searchsorted(wc, at(e), side='right') - 1
        return j >= 0 and e['at'] > wc[j]
    return a


# ------------------------------------------------------------------------------------------------ 87
@idea(87, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='positioning on the x axis (his note): idea 57 + the extremum itself sits AFTER ws60r\'s last cross of 50 '
           'towards the target (a trough made while ws60r is already over 50; a peak made while ws60r is already under 50)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition (50 < ws60r <= 77 / 23 <= ws60r < 50, no ws60r > 77 / < 23 since its '
                'last cross over / under 50) AND the row of the trough (peak) itself is later than the row of ws60r\'s last '
                'cross over (under) 50.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text=BASE5)
def i87(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); a = after_w50(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and a(e))


# ------------------------------------------------------------------------------------------------ 88
@idea(88, yes3(prec=0.98, lift=0.30, olift=0.10, evp=16, lead=100), ok='leg',
      idea='idea 59 (the ws60r 50 cross held through a 60-min seam) + idea 87 (the extremum itself sits after ws60r\'s last '
           '50 cross towards the target)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 59 condition AND the row of the trough (peak) itself is later than the row of '
                'ws60r\'s last cross over (under) 50.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.98, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.10, events predicted >= 16 of 17, median lead >= 100 min',
      base_text=BASE5)
def i88(d):
    a, b = c59(d), after_w50(d)
    return multi(d, lambda e: a(e) and b(e))


# ------------------------------------------------------------------------------------------------ 89
@idea(89, yes3(prec=0.97, lift=0.30, olift=0.01, held=7, evp=16, lead=480), ok='next',
      idea='ws3r and ws60r only, standard reading: a ws3r R1 trough / peak predicts when ws60r is out of the fence (idea 27) '
           'OR the idea 59 condition holds (ws60r on the target side inside the fence, not out of it since its 50 cross, '
           'the 50 cross held through a 60-min seam + 10 min)',
      lines=['ws3r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws3r R1 extremum: (trough -> ws60r < 23; peak -> ws60r > 77) OR idea 59 '
                'condition (standard reading: the prediction lasts until the next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.97, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.01, held on 7 of 7 days, events predicted >= 16 of 17, median '
             'lead >= 480 min',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i89(d):
    o, a = oob_side(d), c59(d)
    return multi(d, lambda e: o(e) or a(e), lines=('ws3r',))


# ------------------------------------------------------------------------------------------------ 90
@idea(90, yes3(prec=0.97, lift=0.30, olift=0.01, held=7, evp=17, lead=480), ok='next',
      idea='idea 89 + the idea 63 far-side ws30r arm, on the ws3r anchor, standard reading',
      lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws3r R1 extremum: (trough -> ws60r < 23; peak -> ws60r > 77) OR idea 59 '
                'condition OR idea 63 condition (standard reading: the prediction lasts until the next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.97, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.01, held on 7 of 7 days, events predicted 17 of 17, median lead '
             '>= 480 min',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i90(d):
    o, a, b = oob_side(d), c59(d), c63(d)
    return multi(d, lambda e: o(e) or a(e) or b(e), lines=('ws3r',))


# ------------------------------------------------------------------------------------------------ 91
@idea(91, yes3(prec=0.99, lift=0.30, olift=0.03, held=7, evp=17, lead=487), ok='next',
      idea='idea 48 OR idea 59 on the 5 lines, standard reading: adds the seam-hold target-side arm to the three idea 48 '
           'arms',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + C48 + ' OR idea 59 condition (standard reading: the prediction lasts until the next '
                'ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.99, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.03, held on 7 of 7 days, events predicted 17 of 17, median lead '
             '>= 487 min (longer than idea 48: 486 / 486)',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i91(d):
    a, b = c48(d), c59(d)
    return multi(d, lambda e: a(e) or b(e))


def rising_bar(d, line, minutes=None):
    """r(t, kind): `line` has moved towards the target over one bar of its own TF (trough: line[t] > line[t - TF];
    peak: line[t] < line[t - TF]), TF = the line's own minutes."""
    x = d[line]; k = int((minutes or TF[line]) // d['step'])
    def r(t, kind):
        if t - k < 0:
            return False
        return (x[t] > x[t - k]) if kind == 'trough' else (x[t] < x[t - k])
    return r


# ------------------------------------------------------------------------------------------------ 92
@idea(92, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='direction of ws30r over one ws30r bar: idea 57 + ws30r has moved towards the target over the last 30 min '
           '(trough: ws30r now > ws30r 30 min earlier; peak: lower)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row t: idea 57 condition AND ws30r[t] > ws30r[t - 30 min] (trough) / ws30r[t] < ws30r[t - 30 '
                'min] (peak).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text=BASE5)
def i92(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); r = rising_bar(d, 'ws30r')
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and r(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 93
@idea(93, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='the mirror of idea 92: idea 57 + ws30r has moved AWAY from the target over the last 30 min (trough: ws30r now '
           '<= ws30r 30 min earlier; peak: >=)',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row t: idea 57 condition AND ws30r[t] <= ws30r[t - 30 min] (trough) / ws30r[t] >= ws30r[t - '
                '30 min] (peak).' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text=BASE5)
def i93(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); r = rising_bar(d, 'ws30r')
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and at(e) >= int(30 // d['step'])
                 and not r(at(e), e['kind']))


def after_line50(d, line):
    """a(e): `line` is on the target side of 50 at the known row (> 50 trough, < 50 peak) and the extremum's own row is
    after `line`'s last cross of 50 towards the target at or before the known row."""
    x = d[line]; xd, xu = cross_rows(x, 50, False), cross_rows(x, 50, True)
    def a(e):
        t = at(e)
        if not ((x[t] > 50) if e['kind'] == 'trough' else (x[t] < 50)):
            return False
        xc = xu if e['kind'] == 'trough' else xd
        j = np.searchsorted(xc, t, side='right') - 1
        return j >= 0 and e['at'] > xc[j]
    return a


# ------------------------------------------------------------------------------------------------ 94
@idea(94, yes3(prec=0.90, lift=0.30, olift=0.05, evp=8, lead=150), ok='leg',
      idea='idea 87 moved to the far side, with ws30r in place of ws60r: ws60r on the far side of 50 inside the fence, ws30r '
           'on the target side of 50, and the extremum itself sits after ws30r\'s last cross of 50 towards the target',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines (ws30r\'s own extremums are included).',
      condition='at the known row: trough -> 23 <= ws60r < 50, ws30r > 50, and the trough\'s own row is later than ws30r\'s '
                'last cross over 50; peak mirror (50 < ws60r <= 77, ws30r < 50, after ws30r\'s last cross under 50).'
                + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 8 of 17, median lead >= 150 min',
      base_text=BASE5)
def i94(d):
    w = d['ws60r']; a = after_line50(d, 'ws30r')
    return multi(d, lambda e: ((23 <= w[at(e)] < 50) if e['kind'] == 'trough' else (50 < w[at(e)] <= 77)) and a(e))


# ------------------------------------------------------------------------------------------------ 95
@idea(95, yes3(prec=0.90, lift=0.30, olift=0.05, evp=15), ok='leg',
      idea='the idea 79 depth gate without the seam hold: idea 57 + at most 2 of the 5 lines have their most recent R1 '
           'trough (peak), known at or before the row, out of the fence. Tests whether the multi-line depth read holds '
           'beyond the idea 68 rows',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 57 condition AND the count of lines among ws3r ws5r ws10r ws15r ws30r whose most '
                'recent R1 trough known at or before the row is < 23 (peak: most recent R1 peak > 77) is <= 2.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 15 of 17',
      base_text=BASE5)
def i95(d):
    w = d['ws60r']; g = w_not_oob_since_50(d); n = depth_count(d)
    return multi(d, lambda e: side_in(w, at(e), e['kind']) and g(at(e), e['kind']) and n(at(e), e['kind']) <= 2)


# ------------------------------------------------------------------------------------------------ 96
@idea(96, yes3(prec=0.90, lift=0.30, olift=0.05, evp=10), ok='leg',
      idea='arm 3 of idea 48 (the ws15r episode on the target side) on the leg reading: idea 57 + ws15r out of the fence on '
           'the target side in its first episode since ws60r last crossed 50 towards the target',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: ' + I3.ARM3 + '.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.90, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.05, events predicted >= 10 of 17',
      base_text=BASE5)
def i96(d):
    return I3.i51(d)


# ------------------------------------------------------------------------------------------------ 97
@idea(97, yes3(prec=0.965, lift=0.30, olift=0.08, evp=17, lead=150), ok='leg',
      idea='idea 68 with idea 88 as its target-side arm: (idea 59 condition AND the extremum sits after ws60r\'s last 50 '
           'cross towards the target) OR idea 63 condition',
      lines=L5 + ['ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (idea 59 condition AND the row of the trough (peak) itself is later than the row of '
                'ws60r\'s last cross over (under) 50) OR idea 63 condition.' + LEG_TEXT,
      yes_if='on both tables (leg reading): precision >= 0.965, precision - base at level >= 0.30, precision - event-order '
             'control at the same rows >= 0.08, events predicted 17 of 17, median lead >= 150 min',
      base_text=BASE5)
def i97(d):
    a, b, c = c59(d), after_w50(d), c63(d)
    return multi(d, lambda e: (a(e) and b(e)) or c(e))


# ------------------------------------------------------------------------------------------------ 98
@idea(98, yes3(prec=0.97, lift=0.30, olift=0.01, held=7, evp=16, lead=480), ok='next',
      idea='idea 89 on the ws5r anchor: ws5r and ws60r only, standard reading: a ws5r R1 trough / peak predicts when ws60r '
           'is out of the fence OR the idea 59 condition holds',
      lines=['ws5r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws5r R1 extremum: (trough -> ws60r < 23; peak -> ws60r > 77) OR idea 59 '
                'condition (standard reading: the prediction lasts until the next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.97, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.01, held on 7 of 7 days, events predicted >= 16 of 17, median '
             'lead >= 480 min',
      base_text='every ws5r R1 extremum, at ws60r level per kind')
def i98(d):
    o, a = oob_side(d), c59(d)
    return multi(d, lambda e: o(e) or a(e), lines=('ws5r',))


# ------------------------------------------------------------------------------------------------ 99
@idea(99, yes3(prec=0.99, lift=0.30, olift=0.02, held=7, evp=17, lead=480), ok='next',
      idea='idea 50 (idea 48 on the ws3r anchor) OR idea 59, standard reading: adds the seam-hold target-side arm to the '
           'ws3r anchor of idea 50',
      lines=['ws3r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row of each ws3r R1 extremum: ' + C48 + ' OR idea 59 condition (standard reading: the '
                'prediction lasts until the next ws60r-to-oob)',
      yes_if='on both tables (standard reading): precision >= 0.99, precision - base at level >= 0.30, precision - '
             'event-order control at the same rows >= 0.02, held on 7 of 7 days, events predicted 17 of 17, median lead '
             '>= 480 min',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i99(d):
    a, b = c48(d), c59(d)
    return multi(d, lambda e: a(e) or b(e), lines=('ws3r',))


# ------------------------------------------------------------------------------------------------ 100
@idea(100, yes3(prec=0.94, evp=17), ok='leg',
      idea='control: the idea 68 condition by itself at EVERY row (no extremum). The idea holds (yes) when it is as '
           'reliable as at the idea 68 extremum rows (within 0.02: >= 0.94) and reaches 17 of 17, i.e. the extremums of the '
           '5 lines set the timing only',
      lines=['ws30r', 'ws60r'], extremum_rule='none: every row in the window is a prediction row',
      condition='at every row t: the idea 59 trough side or idea 63 trough side holds -> over77; the idea 59 peak side or '
                'idea 63 peak side holds -> under23; rows where both kinds hold are left out. Rows are not a sample size.'
                + LEG_TEXT,
      yes_if='on both tables (leg reading): precision over rows >= 0.94 and events predicted 17 of 17',
      base_text='every row: over77 where ws60r > 50, under23 where ws60r < 50, leg reading, at ws60r level per kind')
def i100(d):
    a, b = c59(d), c63(d); P = []
    for t in range(1, d['n']):
        et = {'known': t, 'kind': 'trough', 'at': t}; ep = {'known': t, 'kind': 'peak', 'at': t}
        kt, kp = (a(et) or b(et)), (a(ep) or b(ep))
        if kt and not kp:
            P.append((t, 'over77'))
        elif kp and not kt:
            P.append((t, 'under23'))
    from ideas2 import base_rows_level
    return P, base_rows_level(d)


def run(n):
    meta, build = IDEAS[n]
    out = H.run3(build, ok=meta['ok'])
    short3(out, n)
    if '--events' in sys.argv:
        for k in ('1min', '3min'):
            print(k, ' '.join('%s%s:%s(%d/%d)' % (a[0][5:16], a[1][:2], None if a[2] is None else int(a[2]), a[3], a[4])
                              for a in H.per_event(out, k)))
    return out


if __name__ == '__main__':
    n = int(sys.argv[1])
    out = run(n)
    learned = sys.argv[sys.argv.index('--learned') + 1] if '--learned' in sys.argv else ''
    finish(n, out, '--write' in sys.argv, learned)
