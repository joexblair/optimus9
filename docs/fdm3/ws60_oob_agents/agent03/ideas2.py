"""agent03 ideas, sitting 2 (ledger entries 26+), HIS 1129 rules: events '50-crossed' (17 per table), base at ws60r's
own level per kind (h3.base_at_level_kind).
python3 ideas2.py N [--write] [--learned "..."]  -> runs idea N on the 1-minute and 3-minute tables; --write appends its
ledger entry. Every idea's yes_if is written here BEFORE its run; the yes function is that text in code."""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import numpy as np
import h3 as H

IDEAS = {}


def idea(n, yes, **meta):
    def reg(fn):
        meta['yes_fn'] = yes
        IDEAS[n] = (meta, fn)
        return fn
    return reg


R1_TEXT = ('R1: trough = the lowest value of the line over its below-50 stretch (from its cross under 50 to its cross '
           'back over 50); peak = the highest value over its above-50 stretch. Known at the row of the cross that '
           'ends the stretch (the stretch is then closed, so the extremum is final). One extremum per stretch.')


def every_row(d, fn):
    """fn(t) -> 'over77' / 'under23' / None, for every row t >= 1."""
    P = []
    for t in range(1, d['n']):
        k = fn(t)
        if k:
            P.append((t, k))
    return P


def base_rows_level(d):
    w = d['ws60r']
    return every_row(d, lambda t: 'over77' if w[t] > 50 else ('under23' if w[t] < 50 else None))


def at(e):
    return e['known']


def finish(n, out, write, learned=''):
    meta, _ = IDEAS[n]
    yes = meta['yes_fn'](out)
    print('RESULT', 'yes' if yes else 'no')
    if write:
        e = {k: meta[k] for k in ('idea', 'lines', 'extremum_rule', 'condition', 'yes_if')}
        e['events_rule'] = '50-crossed'
        e['base'] = {}
        for k in out:
            b = out[k][1]
            e['base'][k] = dict(H.slim(b), rule=meta.get('base_text', ''))
            for f in ('base_at_level', 'base_at_level_per_day', 'at_level', 'at_level_by_kind',
                      'D_base_at_level_mixed_kinds'):
                if f in b:
                    e['base'][k][f] = b[f]
        for k in out:
            e[k] = dict(H.slim(out[k][0]), days_held=out[k][0]['days_held'])
        e['result'] = 'yes' if yes else 'no'
        e['script'] = 'agent03/ideas2.py %d' % n
        e['learned'] = learned
        print('ledger n', H.append(e))


# ================================================================================================ ideas 26+
# ------------------------------------------------------------------------------------------------ 26
@idea(26, H.yes2(prec=0.90, evp=15),
      idea='control, no extremum: on every row, predict the kind opposite to the last ws60r-to-oob (last was under23 -> '
           'over77, last was over77 -> under23). Tests how much of the score the event order alone gives.',
      lines=['ws60r'], extremum_rule='none (every row in the window after the first ws60r-to-oob)',
      condition='the kind of the last ws60r-to-oob at or before the row (known at its own row)',
      yes_if='on both tables: row precision >= 0.90 and events predicted >= 15 of 17 (rows are not a sample size; '
             'events are)',
      base_text='every row: over77 when ws60r > 50, under23 when ws60r < 50')
def i26(d):
    L = H.last_ev_kind(d)
    P = every_row(d, lambda t: None if L[t] is None else ('over77' if L[t] == 'under23' else 'under23'))
    return P, base_rows_level(d)


# ------------------------------------------------------------------------------------------------ 27
@idea(27, H.yes2(prec=0.90, lift=0.30, held=6, evp=12, lead=400),
      idea='ws60r out of the fence: a ws3r R1 trough known while ws60r < 23 predicts over77; a ws3r R1 peak known while '
           'ws60r > 77 predicts under23',
      lines=['ws3r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws60r < 23; peak -> ws60r > 77',
      yes_if='on both tables: precision >= 0.90, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 12 of 17, median lead >= 400 min',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i27(d):
    E = H.ext_stretch(d, 'ws3r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[at(e)] < 23) if e['kind'] == 'trough' else (w[at(e)] > 77)), H.ext_preds(E)


def union(*lists):
    return sorted(set(x for L in lists for x in L))


def oob_side(d):
    w = d['ws60r']
    return lambda e: (w[at(e)] < 23) if e['kind'] == 'trough' else (w[at(e)] > 77)


# ------------------------------------------------------------------------------------------------ 28
@idea(28, H.yes2(prec=0.95, evp=15, lead=500),
      idea='idea 27 on all five lines: any R1 extremum of ws3r, ws5r, ws10r, ws15r or ws30r known while ws60r is out of '
           'the fence (trough while ws60r < 23 -> over77, peak while ws60r > 77 -> under23); same row and kind counted once',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> ws60r < 23; peak -> ws60r > 77',
      yes_if='on both tables: precision >= 0.95, events predicted >= 15 of 17, median lead >= 500 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i28(d):
    P, B = [], []
    for ln in H.LINES5:
        E = H.ext_stretch(d, ln)
        P.append(H.ext_preds(E, oob_side(d))); B.append(H.ext_preds(E))
    return union(*P), union(*B)


# ------------------------------------------------------------------------------------------------ 29
@idea(29, H.yes2(prec=0.80, lift=0.15, held=6, evp=12),
      idea='no ws60r: idea 27 with ws30r as the fence line: a ws3r R1 trough known while ws30r < 23 predicts over77; a '
           'ws3r R1 peak known while ws30r > 77 predicts under23',
      lines=['ws3r', 'ws30r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws30r < 23; peak -> ws30r > 77 (ws60r not read)',
      yes_if='on both tables: precision >= 0.80, precision - base at level >= 0.15, held on >= 6 of 7 days, events '
             'predicted >= 12 of 17',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i29(d):
    E = H.ext_stretch(d, 'ws3r'); v = d['ws30r']
    return H.ext_preds(E, lambda e: (v[at(e)] < 23) if e['kind'] == 'trough' else (v[at(e)] > 77)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 30
@idea(30, H.yes2(prec=0.80, lift=0.20, held=6, evp=12),
      idea='no ws60r, ws30r out of the fence on the same side as the target: a ws3r R1 trough known while ws30r > 77 '
           'predicts over77; a ws3r R1 peak known while ws30r < 23 predicts under23',
      lines=['ws3r', 'ws30r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws30r > 77; peak -> ws30r < 23 (ws60r not read)',
      yes_if='on both tables: precision >= 0.80, precision - base at level >= 0.20, held on >= 6 of 7 days, events '
             'predicted >= 12 of 17',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i30(d):
    E = H.ext_stretch(d, 'ws3r'); v = d['ws30r']
    return H.ext_preds(E, lambda e: (v[at(e)] > 77) if e['kind'] == 'trough' else (v[at(e)] < 23)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 31
@idea(31, H.yes2(prec=0.85, lift=0.30, held=6, evp=12),
      idea='idea 30 + ws60r inside the fence: a ws3r R1 trough known while ws30r > 77 and 23 <= ws60r <= 77 predicts '
           'over77; a ws3r R1 peak known while ws30r < 23 and 23 <= ws60r <= 77 predicts under23',
      lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws30r > 77 and 23 <= ws60r <= 77; peak -> ws30r < 23 and 23 <= ws60r <= 77',
      yes_if='on both tables: precision >= 0.85, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 12 of 17',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i31(d):
    E = H.ext_stretch(d, 'ws3r'); v = d['ws30r']; w = d['ws60r']
    return H.ext_preds(E, lambda e: 23 <= w[at(e)] <= 77 and ((v[at(e)] > 77) if e['kind'] == 'trough'
                                                             else (v[at(e)] < 23))), H.ext_preds(E)


def cond31(d, hi=77, lo=23):
    v = d['ws30r']; w = d['ws60r']
    return lambda e: 23 <= w[at(e)] <= 77 and ((v[at(e)] > hi) if e['kind'] == 'trough' else (v[at(e)] < lo))


def multi(d, cond, lines=H.LINES5, ext=None):
    ext = ext or H.ext_stretch
    P, B = [], []
    for ln in lines:
        E = ext(d, ln)
        P.append(H.ext_preds(E, cond)); B.append(H.ext_preds(E))
    return union(*P), union(*B)


# ------------------------------------------------------------------------------------------------ 32
@idea(32, H.yes2(prec=0.90, lift=0.30, held=6, evp=14),
      idea='idea 31 on all five lines: any R1 extremum of ws3r, ws5r, ws10r, ws15r or ws30r known while ws30r is out of '
           'the fence on the target side and 23 <= ws60r <= 77; same row and kind counted once',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> ws30r > 77 and 23 <= ws60r <= 77; peak -> ws30r < 23 and 23 <= ws60r <= 77',
      yes_if='on both tables: precision >= 0.90, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 14 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i32(d):
    return multi(d, cond31(d))


# ------------------------------------------------------------------------------------------------ 33
@idea(33, H.yes2(prec=0.95, lift=0.30, held=6, evp=13),
      idea='idea 32 + ws60r on the target side of 50: any R1 extremum of the 5 lines; a trough known while ws30r > 77 and '
           '50 < ws60r <= 77 predicts over77; a peak known while ws30r < 23 and 23 <= ws60r < 50 predicts under23',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> ws30r > 77 and 50 < ws60r <= 77; peak -> ws30r < 23 and 23 <= ws60r < 50',
      yes_if='on both tables: precision >= 0.95, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 13 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i33(d):
    v = d['ws30r']; w = d['ws60r']
    return multi(d, lambda e: (v[at(e)] > 77 and 50 < w[at(e)] <= 77) if e['kind'] == 'trough'
                 else (v[at(e)] < 23 and 23 <= w[at(e)] < 50))


def cross_rows(x, lvl, up):
    """rows i where x crosses over lvl (x[i-1] <= lvl < x[i]) if up, under (x[i-1] >= lvl > x[i]) otherwise."""
    if up:
        return np.where((x[:-1] <= lvl) & (x[1:] > lvl))[0] + 1
    return np.where((x[:-1] >= lvl) & (x[1:] < lvl))[0] + 1


def first_oob_since_50(d, line='ws30r', hi=77, lo=23):
    """f(t, kind): True when `line` is out of the fence on the target side at row t (> hi for a trough, < lo for a peak)
    AND its current out-of-fence stretch is the FIRST one that began after ws60r's last cross of 50 the other way
    (a trough: after ws60r's last cross under 50; a peak: after ws60r's last cross over 50)."""
    x = d[line]; w = d['ws60r']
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
        k = np.searchsorted(xc, t, side='right')      # ws30r crosses at or before t
        m = np.searchsorted(xc, c, side='right')      # crosses at or before c
        return k - m == 1                             # exactly one cross since c, and it began the current stretch
    return f


# ------------------------------------------------------------------------------------------------ 34
@idea(34, H.yes2(prec=0.97, lift=0.30, held=6, evp=14),
      idea='idea 32, only the first ws30r out-of-fence stretch since ws60r crossed 50: any R1 extremum of the 5 lines; a '
           'trough known while ws30r > 77 and 23 <= ws60r <= 77 predicts over77 when that ws30r over-77 stretch is the first '
           'one since ws60r last crossed under 50; a peak mirror (ws30r < 23, first since ws60r last crossed over 50)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: idea 32 condition AND ws30r has crossed over 77 (under 23) exactly once since ws60r '
                'last crossed under 50 (over 50), and it is still over 77 (under 23)',
      yes_if='on both tables: precision >= 0.97, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 14 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i34(d):
    w = d['ws60r']; f = first_oob_since_50(d)
    return multi(d, lambda e: 23 <= w[at(e)] <= 77 and f(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 35
@idea(35, H.yes2(prec=0.98, lift=0.30, held=7, evp=16, lead=500),
      idea='combo of idea 28 and idea 34: any R1 extremum of the 5 lines predicts when EITHER ws60r is out of the fence '
           '(trough while ws60r < 23, peak while ws60r > 77) OR the idea 34 condition holds (ws30r in its first '
           'out-of-fence stretch on the target side since ws60r crossed 50 the other way, ws60r inside 23..77)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws30r over 77 / '
                'under 23 in its first stretch since ws60r last crossed under / over 50)',
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted >= 16 of 17, median lead >= 500 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i35(d):
    w = d['ws60r']; f = first_oob_since_50(d); o = oob_side(d)
    return multi(d, lambda e: o(e) or (23 <= w[at(e)] <= 77 and f(at(e), e['kind'])))


def cond35(d, line='ws30r', hi=77, lo=23):
    w = d['ws60r']; f = first_oob_since_50(d, line, hi, lo); o = oob_side(d)
    return lambda e: o(e) or (23 <= w[at(e)] <= 77 and f(at(e), e['kind']))


COND35 = ('at the known row: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws30r over 77 / '
          'under 23 in its first stretch since ws60r last crossed under / over 50)')


# ------------------------------------------------------------------------------------------------ 36
@idea(36, H.yes2(prec=0.98, lift=0.30, held=7, evp=15, lead=450),
      idea='idea 35 on the ws3r anchor alone: a ws3r R1 trough / peak predicts under the idea 35 condition',
      lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT, condition=COND35,
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted >= 15 of 17, median lead >= 450 min',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i36(d):
    return multi(d, cond35(d), lines=('ws3r',))


# ------------------------------------------------------------------------------------------------ 37
@idea(37, H.yes2(prec=0.98, lift=0.30, held=6, evp=14, lead=400),
      idea='idea 35 on the ws30r anchor alone: a ws30r R1 trough / peak predicts under the idea 35 condition',
      lines=['ws30r', 'ws60r'], extremum_rule=R1_TEXT, condition=COND35,
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 14 of 17, median lead >= 400 min',
      base_text='every ws30r R1 extremum, at ws60r level per kind')
def i37(d):
    return multi(d, cond35(d), lines=('ws30r',))


# ------------------------------------------------------------------------------------------------ 38
@idea(38, H.yes2(prec=0.98, lift=0.30, held=7, evp=17, lead=450),
      idea='idea 35 with ws15r as the fence line in the second arm: any R1 extremum of the 5 lines predicts when ws60r is '
           'out of the fence, OR when 23 <= ws60r <= 77 and ws15r is in its first out-of-fence stretch on the target side '
           'since ws60r last crossed 50 the other way',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws15r over 77 / '
                'under 23 in its first stretch since ws60r last crossed under / over 50)',
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted 17 of 17, median lead >= 450 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i38(d):
    return multi(d, cond35(d, 'ws15r'))


R2_TEXT = ('R2-new (the 2 hour lookback): at the cross that ends a below-50 stretch (row b), trough = the lowest value of '
           'the line over [b - 2h, b); known at b. Kept only when that trough row differs from the previous R2 trough row '
           '(a new extremum for each trough). Peak mirror at the cross that ends an above-50 stretch.')


# ------------------------------------------------------------------------------------------------ 39
@idea(39, H.yes2(prec=0.98, lift=0.30, held=7, evp=16, lead=480),
      idea='idea 35 with the 2 hour lookback extremum (R2-new) in place of R1, on all 5 lines',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R2_TEXT + ' Applied to each of the 5 lines.',
      condition=COND35,
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted >= 16 of 17, median lead >= 480 min',
      base_text='every R2-new extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i39(d):
    return multi(d, cond35(d), ext=H.ext_2h_new)


# ------------------------------------------------------------------------------------------------ 40
@idea(40, H.yes2(prec=0.95, lift=0.30, held=6, evp=13, lead=195),
      idea='idea 34 at the 33/67 fence on ws30r: any R1 extremum of the 5 lines; a trough known while ws30r > 67 and '
           '23 <= ws60r <= 77 predicts over77 when that ws30r over-67 stretch is the first since ws60r last crossed under '
           '50; a peak mirror (ws30r < 33, first since ws60r last crossed over 50)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: 23 <= ws60r <= 77 AND ws30r over 67 (under 33) in its first stretch since ws60r last '
                'crossed under 50 (over 50)',
      yes_if='on both tables: precision >= 0.95, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 13 of 17 (idea 34: 10 / 12), median lead >= 195 min (idea 34)',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i40(d):
    w = d['ws60r']; f = first_oob_since_50(d, 'ws30r', 67, 33)
    return multi(d, lambda e: 23 <= w[at(e)] <= 77 and f(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 41
@idea(41, H.yes2(prec=0.95, lift=0.30, held=6, evp=15, lead=235.5),
      idea='idea 40 at the 50 line on ws30r: any R1 extremum of the 5 lines; a trough known while ws30r > 50 and '
           '23 <= ws60r <= 77 predicts over77 when that ws30r above-50 stretch is the first since ws60r last crossed under '
           '50; a peak mirror (ws30r < 50, first below-50 stretch since ws60r last crossed over 50)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: 23 <= ws60r <= 77 AND ws30r above 50 (below 50) in its first stretch since ws60r last '
                'crossed under 50 (over 50)',
      yes_if='on both tables: precision >= 0.95, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 15 of 17, median lead > 235.5 min (idea 40)',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i41(d):
    w = d['ws60r']; f = first_oob_since_50(d, 'ws30r', 50, 50)
    return multi(d, lambda e: 23 <= w[at(e)] <= 77 and f(at(e), e['kind']))


COND42 = ('at the known row: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws30r over 67 / '
          'under 33 in its first stretch since ws60r last crossed under / over 50)')


# ------------------------------------------------------------------------------------------------ 42
@idea(42, H.yes2(prec=0.98, lift=0.30, held=7, evp=16, lead=500),
      idea='combo of idea 28 and idea 40: any R1 extremum of the 5 lines predicts when ws60r is out of the fence, OR when '
           'the idea 40 condition holds (ws30r in its first over-67 / under-33 stretch since ws60r crossed 50 the other '
           'way, ws60r inside 23..77)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition=COND42,
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted >= 16 of 17, median lead >= 500 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i42(d):
    return multi(d, cond35(d, 'ws30r', 67, 33))


def first_oob_since_own(d, line='ws30r', hi=67, lo=33):
    """f(t, kind): `line` is out of the fence on the target side at row t and its current out-of-fence stretch is the
    first one since `line` was last out of the fence on the OTHER side (trough: first over-hi stretch since the line was
    last under lo; peak mirror). ws60r not read."""
    x = d[line]
    xu, xd = cross_rows(x, hi, True), cross_rows(x, lo, False)
    def f(t, kind):
        if kind == 'trough':
            if not x[t] > hi: return False
            xc, oc = xu, xd
        else:
            if not x[t] < lo: return False
            xc, oc = xd, xu
        j = np.searchsorted(oc, t, side='right') - 1
        c = oc[j] if j >= 0 else -1
        return np.searchsorted(xc, t, side='right') - np.searchsorted(xc, c, side='right') == 1
    return f


# ------------------------------------------------------------------------------------------------ 43
@idea(43, H.yes2(prec=0.85, lift=0.25, held=6, evp=12),
      idea='no ws60r: any R1 extremum of the 5 lines; a trough known while ws30r is over 67 in its first over-67 stretch '
           'since ws30r was last under 33 predicts over77; a peak known while ws30r is under 33 in its first under-33 '
           'stretch since ws30r was last over 67 predicts under23',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: trough -> ws30r > 67, first over-67 stretch since ws30r last crossed under 33; peak '
                'mirror. ws60r not read',
      yes_if='on both tables: precision >= 0.85, precision - base at level >= 0.25, held on >= 6 of 7 days, events '
             'predicted >= 12 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i43(d):
    f = first_oob_since_own(d)
    return multi(d, lambda e: f(at(e), e['kind']))


# ------------------------------------------------------------------------------------------------ 44
@idea(44, H.yes2(prec=0.95, lift=0.30, held=6, evp=15),
      idea='idea 43 + ws60r inside the fence: any R1 extremum of the 5 lines; a trough known while 23 <= ws60r <= 77 and '
           'ws30r is over 67 in its first over-67 stretch since ws30r was last under 33 predicts over77; peak mirror',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: 23 <= ws60r <= 77 AND (trough -> ws30r > 67, first over-67 stretch since ws30r last '
                'crossed under 33; peak mirror)',
      yes_if='on both tables: precision >= 0.95, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 15 of 17',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i44(d):
    f = first_oob_since_own(d); w = d['ws60r']
    return multi(d, lambda e: 23 <= w[at(e)] <= 77 and f(at(e), e['kind']))


def first_oob_since_50_same(d, line='ws15r', hi=77, lo=23):
    """f(t, kind): `line` out of the fence on the target side at row t, in its FIRST such stretch since ws60r last
    crossed 50 TOWARDS the target (trough: since ws60r last crossed over 50; peak: since ws60r last crossed under 50)."""
    x = d[line]; w = d['ws60r']
    xu, xd = cross_rows(x, hi, True), cross_rows(x, lo, False)
    wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    def f(t, kind):
        if kind == 'trough':
            if not x[t] > hi: return False
            xc, wc = xu, wu
        else:
            if not x[t] < lo: return False
            xc, wc = xd, wd
        j = np.searchsorted(wc, t, side='right') - 1
        c = wc[j] if j >= 0 else -1
        return np.searchsorted(xc, t, side='right') - np.searchsorted(xc, c, side='right') == 1
    return f


# ------------------------------------------------------------------------------------------------ 45
@idea(45, H.yes2(prec=0.98, lift=0.30, held=7, evp=17, lead=500),
      idea='idea 35 + a third arm for ws60r on the target side of 50: any R1 extremum of the 5 lines also predicts when '
           'ws60r is on the target side of 50 inside the fence (peak: 23 <= ws60r < 50; trough: 50 < ws60r <= 77) and '
           'ws15r is in its first under-23 (over-77) stretch since ws60r last crossed under (over) 50',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition=COND35 + ' OR (peak -> 23 <= ws60r < 50 and ws15r under 23 in its first stretch since ws60r last crossed '
                'under 50; trough mirror)',
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted 17 of 17, median lead >= 500 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i45(d):
    c35 = cond35(d); g = first_oob_since_50_same(d); w = d['ws60r']
    def c(e):
        if c35(e): return True
        v = w[at(e)]
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and g(at(e), e['kind'])
    return multi(d, c)


def oob_episode_since(d, line, hi, lo, towards):
    """f(t, kind): `line` is out of the fence on the target side at row t (> hi for a trough, < lo for a peak) AND,
    since ws60r last crossed 50 (towards=False: the other way, as idea 35; towards=True: towards the target, as idea 45),
    the line's FIRST cross out of the fence on the target side came at or before t with no cross of the line back over
    (under) 50 after it. Repeat crosses inside one out-of-fence episode count as one (the HIS 1129 50-crossed reading,
    applied to the line)."""
    x = d[line]; w = d['ws60r']
    xu, xd = cross_rows(x, hi, True), cross_rows(x, lo, False)
    x50u, x50d = cross_rows(x, 50, True), cross_rows(x, 50, False)
    wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    def f(t, kind):
        if kind == 'trough':
            if not x[t] > hi: return False
            xc, back, wc = xu, x50d, (wu if towards else wd)
        else:
            if not x[t] < lo: return False
            xc, back, wc = xd, x50u, (wd if towards else wu)
        j = np.searchsorted(wc, t, side='right') - 1
        c = wc[j] if j >= 0 else -1
        m = np.searchsorted(xc, c, side='right')
        if m >= len(xc) or xc[m] > t:
            return False
        f0 = xc[m]
        return not ((back > f0) & (back <= t)).any()
    return f


# ------------------------------------------------------------------------------------------------ 46
@idea(46, H.yes2(prec=0.98, lift=0.30, held=7, evp=17, lead=500),
      idea='idea 45 with the out-of-fence episode read the HIS 1129 way: in both line arms (ws30r, ws15r) the first cross '
           'out of the fence since ws60r crossed 50 opens an episode that lasts until the line crosses back over / under 50; '
           'repeat crosses inside it count as one',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws30r out of the '
                'fence on the target side in its first episode since ws60r last crossed 50 the other way) OR (ws60r on the '
                'target side of 50 inside the fence and ws15r out of the fence on the target side in its first episode since '
                'ws60r last crossed 50 towards the target). Episode = from the first cross out of 23/77 until the line '
                'crosses back over / under 50',
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted 17 of 17, median lead >= 500 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i46(d):
    o = oob_side(d); w = d['ws60r']
    a30 = oob_episode_since(d, 'ws30r', 77, 23, False); a15 = oob_episode_since(d, 'ws15r', 77, 23, True)
    def c(e):
        t = at(e); v = w[t]
        if o(e): return True
        if 23 <= v <= 77 and a30(t, e['kind']): return True
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and a15(t, e['kind'])
    return multi(d, c)


# ------------------------------------------------------------------------------------------------ 47
@idea(47, H.yes2(prec=0.98, lift=0.30, held=7, evp=17, lead=480),
      idea='idea 46 with the episode reading in the ws15r arm only: the ws30r arm keeps the first-stretch rule of idea 35, '
           'the ws15r arm counts its first out-of-fence cross since ws60r crossed 50 towards the target as one episode '
           'until ws15r crosses back over / under 50',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (trough -> ws60r < 23; peak -> ws60r > 77) OR (23 <= ws60r <= 77 and ws30r out of the '
                'fence on the target side in its first stretch since ws60r last crossed 50 the other way) OR (ws60r on the '
                'target side of 50 inside the fence and ws15r out of the fence on the target side in its first episode since '
                'ws60r last crossed 50 towards the target; episode = first cross out of 23/77 until ws15r crosses back '
                'over / under 50)',
      yes_if='on both tables: precision >= 0.98, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted 17 of 17, median lead >= 480 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i47(d):
    c35 = cond35(d); w = d['ws60r']; a15 = oob_episode_since(d, 'ws15r', 77, 23, True)
    def c(e):
        if c35(e): return True
        v = w[at(e)]
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and a15(at(e), e['kind'])
    return multi(d, c)


def w_not_oob_since_50(d):
    """g(t, kind): ws60r has not been out of the fence on the target side (under 23 for a peak, over 77 for a trough)
    at any row since ws60r last crossed 50 towards the target (under 50 for a peak, over 50 for a trough)."""
    w = d['ws60r']; wd, wu = cross_rows(w, 50, False), cross_rows(w, 50, True)
    def g(t, kind):
        wc = wu if kind == 'trough' else wd
        j = np.searchsorted(wc, t, side='right') - 1
        c = wc[j] if j >= 0 else 0
        seg = w[c:t + 1]
        return not ((seg > 77).any() if kind == 'trough' else (seg < 23).any())
    return g


# ------------------------------------------------------------------------------------------------ 48
@idea(48, H.yes2(prec=0.99, lift=0.30, held=7, evp=17, lead=480),
      idea='idea 47 + in the ws15r arm, ws60r has not been out of the fence on the target side since it last crossed 50 '
           'towards the target',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='idea 47 condition, with the ws15r arm also needing: no row since ws60r last crossed under 50 (peak) / over '
                '50 (trough) has ws60r < 23 (peak) / > 77 (trough)',
      yes_if='on both tables: precision >= 0.99, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted 17 of 17, median lead >= 480 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i48(d):
    c35 = cond35(d); w = d['ws60r']; a15 = oob_episode_since(d, 'ws15r', 77, 23, True); g = w_not_oob_since_50(d)
    def c(e):
        if c35(e): return True
        t = at(e); v = w[t]
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and a15(t, e['kind']) and g(t, e['kind'])
    return multi(d, c)


# ------------------------------------------------------------------------------------------------ 49
@idea(49, H.yes2(prec=0.97, lift=0.30, held=6, evp=15, lead=240),
      idea='idea 48 without the ws60r out-of-fence arm: only the ws30r arm (idea 34) and the ws15r arm of idea 48; tests '
           'how far the line arms reach on their own',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT + ' Applied to each of the 5 lines.',
      condition='at the known row: (23 <= ws60r <= 77 and ws30r out of the fence on the target side in its first stretch '
                'since ws60r last crossed 50 the other way) OR (ws60r on the target side of 50 inside the fence, ws15r out '
                'of the fence on the target side in its first episode since ws60r last crossed 50 towards the target, and '
                'ws60r not out of the fence on the target side since that cross)',
      yes_if='on both tables: precision >= 0.97, precision - base at level >= 0.30, held on >= 6 of 7 days, events '
             'predicted >= 15 of 17, median lead >= 240 min',
      base_text='every R1 extremum of the 5 lines (same row and kind once), at ws60r level per kind')
def i49(d):
    w = d['ws60r']; f30 = first_oob_since_50(d); a15 = oob_episode_since(d, 'ws15r', 77, 23, True)
    g = w_not_oob_since_50(d)
    def c(e):
        t = at(e); v = w[t]
        if 23 <= v <= 77 and f30(t, e['kind']): return True
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and a15(t, e['kind']) and g(t, e['kind'])
    return multi(d, c)


# ------------------------------------------------------------------------------------------------ 50
@idea(50, H.yes2(prec=0.99, lift=0.30, held=7, evp=16, lead=480),
      idea='idea 48 on the ws3r anchor alone: a ws3r R1 trough / peak predicts under the idea 48 condition (ws60r out-of-'
           'fence arm, ws30r first-stretch arm, ws15r episode arm)',
      lines=['ws3r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='idea 48 condition, read at the known row of each ws3r R1 extremum',
      yes_if='on both tables: precision >= 0.99, precision - base at level >= 0.30, held on 7 of 7 days, events '
             'predicted >= 16 of 17, median lead >= 480 min',
      base_text='every ws3r R1 extremum, at ws60r level per kind')
def i50(d):
    c35 = cond35(d); w = d['ws60r']; a15 = oob_episode_since(d, 'ws15r', 77, 23, True); g = w_not_oob_since_50(d)
    def c(e):
        if c35(e): return True
        t = at(e); v = w[t]
        side = (50 < v <= 77) if e['kind'] == 'trough' else (23 <= v < 50)
        return side and a15(t, e['kind']) and g(t, e['kind'])
    return multi(d, c, lines=('ws3r',))


def run(n):
    meta, build = IDEAS[n]
    out = H.run2(build, quiet=True)
    H.short(out)
    return out


if __name__ == '__main__':
    n = int(sys.argv[1])
    out = run(n)
    learned = sys.argv[sys.argv.index('--learned') + 1] if '--learned' in sys.argv else ''
    finish(n, out, '--write' in sys.argv, learned)
