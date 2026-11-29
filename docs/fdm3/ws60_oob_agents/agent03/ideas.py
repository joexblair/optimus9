"""agent03 ideas. python3 ideas.py N [--write]  -> runs idea N on the 1-minute and 3-minute tables; --write appends
its ledger entry. Every idea's yes_if is written here before its run (the yes function is that text in code)."""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import numpy as np
import h3 as H

IDEAS = {}


def idea(n, **meta):
    def reg(fn):
        IDEAS[n] = (meta, fn)
        return fn
    return reg


def yes_gen(prec=None, lift=None, held=None, evp=None, lead=None, prec_by=None, turn_lead_by=None, lead_by=None):
    """yes on BOTH tables: precision >= prec, precision - base >= lift, days held >= held,
    events_predicted / events >= evp, median_lead_min >= lead."""
    def f(out):
        for k in ('1min', '3min'):
            r, b = out[k]
            if not r['predictions']:
                return False
            p = r['correct'] / r['predictions']
            bp = b['correct'] / b['predictions'] if b['predictions'] else 0
            if prec is not None and p < prec: return False
            if prec_by is not None and p < prec_by[k]: return False
            if turn_lead_by is not None and (r['turn_median_lead_min'] is None or r['turn_median_lead_min'] <= turn_lead_by[k]): return False
            if lead_by is not None and (r['median_lead_min'] is None or r['median_lead_min'] <= lead_by[k]): return False
            if lift is not None and p - bp < lift: return False
            if held is not None and r['days_held'] < held: return False
            if evp is not None and r['events_predicted'] / r['events'] < evp: return False
            if lead is not None and (r['median_lead_min'] is None or r['median_lead_min'] < lead): return False
        return True
    return f


R1_TEXT = ('R1: trough = the lowest value of the line over its below-50 stretch (from its cross under 50 to its cross '
           'back over 50); peak = the highest value over its above-50 stretch. Known at the row of the cross that '
           'ends the stretch (the stretch is then closed, so the extremum is final). One extremum per stretch.')


# ------------------------------------------------------------------------------------------------ 1
@idea(1, idea='R1 extremums of ws30r with no condition: every ws30r trough predicts over77, every peak predicts under23',
      lines=['ws30r'], extremum_rule=R1_TEXT, condition='none (every R1 extremum of ws30r)',
      yes_if='on both tables: precision >= 0.60 and held (day precision > 0.5) on >= 5 of 7 days',
      base_text='itself (no condition); day held vs 0.5')
def i1(d):
    p = H.ext_preds(H.ext_stretch(d, 'ws30r'))
    return p, p


# ------------------------------------------------------------------------------------------------ 2
@idea(2, idea='depth: a ws30r R1 trough at or under 10 predicts over77, a ws30r R1 peak at or over 90 predicts under23',
      lines=['ws30r'], extremum_rule=R1_TEXT, condition='trough value <= 10 (peak value >= 90)',
      yes_if='on both tables: precision >= 0.60, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws30r R1 extremum (idea 1)')
def i2(d):
    E = H.ext_stretch(d, 'ws30r')
    return H.ext_preds(E, lambda e: (e['val'] <= 10) if e['kind'] == 'trough' else (e['val'] >= 90)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 3
@idea(3, idea='positioning of ws60r: a ws30r R1 trough predicts over77 only when ws60r is above 50 at the known row; '
              'a ws30r R1 peak predicts under23 only when ws60r is below 50 at the known row',
      lines=['ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='ws60r at the known row > 50 for a trough, < 50 for a peak (uses ws60r own level as the condition)',
      yes_if='on both tables: precision >= 0.70, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws30r R1 extremum (idea 1)')
def i3(d):
    E = H.ext_stretch(d, 'ws30r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 4
@idea(4, idea='idea 3 on ws15r: a ws15r R1 trough predicts over77 when ws60r > 50 at the known row; a ws15r R1 peak '
              'predicts under23 when ws60r < 50',
      lines=['ws15r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='ws60r at the known row > 50 for a trough, < 50 for a peak',
      yes_if='on both tables: precision >= 0.70, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws15r R1 extremum')
def i4(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 5
@idea(5, idea='idea 4 on ws10r: a ws10r R1 trough predicts over77 when ws60r > 50 at the known row; a ws10r R1 peak '
              'predicts under23 when ws60r < 50',
      lines=['ws10r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='ws60r at the known row > 50 for a trough, < 50 for a peak',
      yes_if='on both tables: precision >= 0.75, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws10r R1 extremum')
def i5(d):
    E = H.ext_stretch(d, 'ws10r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 6
@idea(6, idea='positioning against ws30r instead of ws60r: a ws15r R1 trough predicts over77 when ws30r > 50 at the known '
              'row; a ws15r R1 peak predicts under23 when ws30r < 50',
      lines=['ws15r', 'ws30r'], extremum_rule=R1_TEXT,
      condition='ws30r at the known row > 50 for a trough, < 50 for a peak (ws60r not read)',
      yes_if='on both tables: precision >= 0.65, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws15r R1 extremum')
def i6(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws30r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 7
@idea(7, idea='both sides: a ws15r R1 trough predicts over77 when ws30r > 50 AND ws60r > 50 at the known row; a ws15r '
              'R1 peak predicts under23 when ws30r < 50 AND ws60r < 50',
      lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: ws30r and ws60r both > 50 for a trough, both < 50 for a peak',
      yes_if='on both tables: precision >= 0.80, precision - base >= 0.20, held on >= 5 of 7 days',
      base_text='every ws15r R1 extremum')
def i7(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']; v = d['ws30r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50 and v[e['known']] > 50) if e['kind'] == 'trough'
                       else (w[e['known']] < 50 and v[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 8
@idea(8, idea='depth on idea 4: a ws15r R1 trough at or under 15 predicts over77 when ws60r > 50 at the known row; a '
              'ws15r R1 peak at or over 85 predicts under23 when ws60r < 50',
      lines=['ws15r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='trough value <= 15 (peak >= 85) AND ws60r at the known row > 50 (trough) / < 50 (peak)',
      yes_if='precision >= 0.86 on 1min and >= 0.80 on 3min (idea 4 + 0.05), held on >= 5 of 7 days on both',
      base_text='every ws15r R1 extremum')
def i8(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50 and e['val'] <= 15) if e['kind'] == 'trough'
                       else (w[e['known']] < 50 and e['val'] >= 85)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 9
@idea(9, idea='higher trough: a ws15r R1 trough that is higher than the previous ws15r R1 trough predicts over77; a ws15r '
              'R1 peak lower than the previous ws15r R1 peak predicts under23 (ws60r not read)',
      lines=['ws15r'], extremum_rule=R1_TEXT,
      condition='trough value > previous R1 trough value of the same line (peak value < previous R1 peak value)',
      yes_if='on both tables: precision >= 0.60, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws15r R1 extremum')
def i9(d):
    E = H.ext_stretch(d, 'ws15r'); last = {}
    keep = []
    for e in E:
        p = last.get(e['kind'])
        if p is not None and ((e['val'] > p) if e['kind'] == 'trough' else (e['val'] < p)):
            keep.append(e)
        last[e['kind']] = e['val']
    return H.ext_preds(keep), H.ext_preds(E)


R2N_TEXT = ('R2-new: at the cross back over 50 that ends a below-50 stretch (row b), the trough = the lowest value of the '
            'line over the 2 hour lookback [b-2h, b); known at b; kept only when that trough row is new (not the same '
            'row as the previous R2 trough), so a brief dip under 50 whose 2h low is the old trough makes no new trough. '
            'Peak mirror (highest value over 2h at the cross back under 50).')


# ------------------------------------------------------------------------------------------------ 10
@idea(10, idea='R2-new extremums of ws15r with the ws60r side: a new 2h trough of ws15r predicts over77 when ws60r > 50 at '
               'the known row; a new 2h peak predicts under23 when ws60r < 50',
      lines=['ws15r', 'ws60r'], extremum_rule=R2N_TEXT,
      condition='ws60r at the known row > 50 for a trough, < 50 for a peak',
      yes_if='precision >= 0.86 on 1min and >= 0.80 on 3min (idea 4 + 0.05), held on >= 5 of 7 days on both',
      base_text='every ws15r R2-new extremum')
def i10(d):
    E = H.ext_2h_new(d, 'ws15r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 11
@idea(11, idea='known earlier: ws15r trough known at the first rise of 15 points from its lowest value since the cross '
               'under 50 (or at the cross back over 50 if that comes first); predicts over77 when ws60r > 50 at that '
               'known row; peak mirror predicts under23 when ws60r < 50',
      lines=['ws15r', 'ws60r'],
      extremum_rule='R1-early D=15: same below-50 / above-50 stretches as R1, one extremum per stretch; trough known at the '
                    'first row of the stretch where the line is >= 15 points above its lowest value since the cross '
                    'under 50, else at the cross back over 50. Peak mirror.',
      condition='ws60r at the known row > 50 for a trough, < 50 for a peak',
      yes_if='on both tables: precision >= 0.75, held >= 5 of 7, and median lead >= idea 4 lead + 10 min (>= 92 on 1min, '
             '>= 91 on 3min -> use >= 92 on both)',
      base_text='every ws15r R1-early D=15 extremum')
def i11(d):
    E = H.ext_early(d, 'ws15r', 15); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 12
@idea(12, idea='ws60r direction since the trough: a ws15r R1 trough predicts over77 when ws60r at the known row is higher '
               'than ws60r at the trough row; a ws15r R1 peak predicts under23 when ws60r at the known row is lower than '
               'at the peak row (no ws60r level)',
      lines=['ws15r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='ws60r[known row] > ws60r[trough row] (peak: <)',
      yes_if='on both tables: precision >= 0.70, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws15r R1 extremum')
def i12(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (w[e['known']] > w[e['at']]) if e['kind'] == 'trough'
                       else (w[e['known']] < w[e['at']])), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 13
@idea(13, idea='far side: a ws15r R1 trough predicts over77 when ws30r > 50 while ws60r is still < 50 at the known row; a '
               'ws15r R1 peak predicts under23 when ws30r < 50 while ws60r is still > 50',
      lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws30r > 50 and ws60r < 50; peak -> ws30r < 50 and ws60r > 50',
      yes_if='on both tables: precision >= 0.60, held on >= 5 of 7 days, median lead >= 120 min',
      base_text='every ws15r R1 extremum')
def i13(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']; v = d['ws30r']
    return H.ext_preds(E, lambda e: (v[e['known']] > 50 and w[e['known']] < 50) if e['kind'] == 'trough'
                       else (v[e['known']] < 50 and w[e['known']] > 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 14
@idea(14, idea='ws60r between 50 and the oob line: a ws15r R1 trough predicts over77 when 50 < ws60r <= 77 at the known '
               'row; a ws15r R1 peak predicts under23 when 23 <= ws60r < 50',
      lines=['ws15r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> 50 < ws60r <= 77; peak -> 23 <= ws60r < 50 (ws60r not yet out of 23/77)',
      yes_if='precision >= 0.86 on 1min and >= 0.80 on 3min (idea 4 + 0.05), held on >= 5 of 7 days on both',
      base_text='every ws15r R1 extremum')
def i14(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']
    return H.ext_preds(E, lambda e: (50 < w[e['known']] <= 77) if e['kind'] == 'trough'
                       else (23 <= w[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 15
@idea(15, idea='x-axis length of the stretch: idea 4 (ws15r R1 trough + ws60r > 50) kept only when the ws15r below-50 '
               'stretch is shorter (in rows) than the above-50 stretch before it; peak mirror',
      lines=['ws15r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='ws60r at the known row > 50 (trough) / < 50 (peak) AND (known row - stretch start) < length of the '
                'previous opposite stretch of ws15r',
      yes_if='precision >= 0.86 on 1min and >= 0.80 on 3min (idea 4 + 0.05), held on >= 5 of 7 days on both',
      base_text='every ws15r R1 extremum')
def i15(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']
    prevlen = {}
    for i, e in enumerate(E):
        prevlen[i] = (E[i - 1]['known'] - E[i - 1]['start']) if i > 0 else None
    keep = []
    for i, e in enumerate(E):
        pl = prevlen[i]
        if pl is None or not (e['known'] - e['start'] < pl):
            continue
        if (w[e['known']] > 50) if e['kind'] == 'trough' else (w[e['known']] < 50):
            keep.append(e)
    return H.ext_preds(keep), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 16
@idea(16, idea='depth of the last peak: a ws15r R1 trough predicts over77 when the ws15r R1 peak just before it was >= 90; '
               'a ws15r R1 peak predicts under23 when the ws15r R1 trough just before it was <= 10 (ws60r not read)',
      lines=['ws15r'], extremum_rule=R1_TEXT,
      condition='previous opposite R1 extremum of ws15r: peak >= 90 before a trough; trough <= 10 before a peak',
      yes_if='on both tables: precision >= 0.65, precision - base >= 0.10, held on >= 5 of 7 days',
      base_text='every ws15r R1 extremum')
def i16(d):
    E = H.ext_stretch(d, 'ws15r'); keep = []
    for i in range(1, len(E)):
        e, p = E[i], E[i - 1]
        if (e['kind'] == 'trough' and p['val'] >= 90) or (e['kind'] == 'peak' and p['val'] <= 10):
            keep.append(e)
    return H.ext_preds(keep), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 17
@idea(17, idea='idea 14 + ws30r side: a ws15r R1 trough predicts over77 when 50 < ws60r <= 77 and ws30r > 50 at the known '
               'row; a ws15r R1 peak predicts under23 when 23 <= ws60r < 50 and ws30r < 50',
      lines=['ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> 50 < ws60r <= 77 and ws30r > 50; peak -> 23 <= ws60r < 50 and ws30r < 50',
      yes_if='on both tables: precision >= 0.85, held on >= 6 of 7 days',
      base_text='every ws15r R1 extremum')
def i17(d):
    E = H.ext_stretch(d, 'ws15r'); w = d['ws60r']; v = d['ws30r']
    return H.ext_preds(E, lambda e: (50 < w[e['known']] <= 77 and v[e['known']] > 50) if e['kind'] == 'trough'
                       else (23 <= w[e['known']] < 50 and v[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 18
@idea(18, idea='idea 17 on the ws10r anchor: a ws10r R1 trough predicts over77 when 50 < ws60r <= 77 and ws30r > 50 at the '
               'known row; a ws10r R1 peak predicts under23 when 23 <= ws60r < 50 and ws30r < 50',
      lines=['ws10r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> 50 < ws60r <= 77 and ws30r > 50; peak -> 23 <= ws60r < 50 and ws30r < 50',
      yes_if='on both tables: precision >= 0.85, held on >= 6 of 7 days',
      base_text='every ws10r R1 extremum')
def i18(d):
    E = H.ext_stretch(d, 'ws10r'); w = d['ws60r']; v = d['ws30r']
    return H.ext_preds(E, lambda e: (50 < w[e['known']] <= 77 and v[e['known']] > 50) if e['kind'] == 'trough'
                       else (23 <= w[e['known']] < 50 and v[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 19
@idea(19, idea='control: the idea 17 condition with NO extremum: every row where ws30r > 50 and 50 < ws60r <= 77 predicts '
               'over77; every row where ws30r < 50 and 23 <= ws60r < 50 predicts under23',
      lines=['ws30r', 'ws60r'], extremum_rule='none (every row; tests whether the trough / peak adds to the condition)',
      condition='trough side: ws30r > 50 and 50 < ws60r <= 77; peak side: ws30r < 50 and 23 <= ws60r < 50',
      yes_if='on both tables: precision >= 0.95 (if yes, the extremum adds no reliability to idea 17, only timing)',
      base_text='every row: over77 when ws60r > 50, under23 when ws60r < 50 (rows are not a sample size; events are)')
def i19(d):
    w = d['ws60r']; v = d['ws30r']; P = []; B = []
    for t in range(1, d['n']):
        if 50 < w[t] <= 77 and v[t] > 50: P.append((t, 'over77'))
        elif 23 <= w[t] < 50 and v[t] < 50: P.append((t, 'under23'))
        if w[t] > 50: B.append((t, 'over77'))
        elif w[t] < 50: B.append((t, 'under23'))
    return P, B


COND17 = ('at the known row: trough -> ws30r > 50 and 50 < ws60r <= 77; peak -> ws30r < 50 and 23 <= ws60r < 50')


def cond17(d):
    w = d['ws60r']; v = d['ws30r']
    return lambda e: ((50 < w[e['known']] <= 77 and v[e['known']] > 50) if e['kind'] == 'trough'
                      else (23 <= w[e['known']] < 50 and v[e['known']] < 50))


# ------------------------------------------------------------------------------------------------ 20
@idea(20, idea='idea 17 condition on the ws5r anchor: a ws5r R1 trough predicts over77 under the idea 17 trough condition; '
               'a ws5r R1 peak predicts under23 under the peak condition',
      lines=['ws5r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT, condition=COND17,
      yes_if='on both tables: precision >= 0.90, held on >= 6 of 7 days, median turn lead > idea 18 turn lead (68 / 48 min)',
      base_text='every ws5r R1 extremum')
def i20(d):
    E = H.ext_stretch(d, 'ws5r')
    return H.ext_preds(E, cond17(d)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 21
@idea(21, idea='idea 17 condition on the ws3r anchor: a ws3r R1 trough predicts over77 under the idea 17 trough condition; '
               'a ws3r R1 peak predicts under23 under the peak condition',
      lines=['ws3r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT, condition=COND17,
      yes_if='on both tables: precision >= 0.90, held on >= 6 of 7 days, median event lead > idea 20 (102 / 120 min)',
      base_text='every ws3r R1 extremum')
def i21(d):
    E = H.ext_stretch(d, 'ws3r')
    return H.ext_preds(E, cond17(d)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 22
@idea(22, idea='earlier ws60r gate at the 33/67 fence: a ws5r R1 trough predicts over77 when ws30r > 50 and 33 < ws60r <= 77 '
               'at the known row; a ws5r R1 peak predicts under23 when ws30r < 50 and 23 <= ws60r < 67',
      lines=['ws5r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws30r > 50 and 33 < ws60r <= 77; peak -> ws30r < 50 and 23 <= ws60r < 67',
      yes_if='on both tables: precision >= 0.90, held on >= 6 of 7 days, median turn lead > idea 20 (122 / 126 min)',
      base_text='every ws5r R1 extremum')
def i22(d):
    E = H.ext_stretch(d, 'ws5r'); w = d['ws60r']; v = d['ws30r']
    return H.ext_preds(E, lambda e: (33 < w[e['known']] <= 77 and v[e['known']] > 50) if e['kind'] == 'trough'
                       else (23 <= w[e['known']] < 67 and v[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 23
@idea(23, idea='idea 22 + ws15r side: a ws5r R1 trough predicts over77 when ws15r > 50, ws30r > 50 and 33 < ws60r <= 77 at '
               'the known row; a ws5r R1 peak predicts under23 when ws15r < 50, ws30r < 50 and 23 <= ws60r < 67',
      lines=['ws5r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws15r > 50, ws30r > 50, 33 < ws60r <= 77; peak -> ws15r < 50, ws30r < 50, '
                '23 <= ws60r < 67',
      yes_if='on both tables: precision >= 0.90, held on >= 6 of 7 days, median turn lead > idea 20 (122 / 126 min)',
      base_text='every ws5r R1 extremum')
def i23(d):
    E = H.ext_stretch(d, 'ws5r'); w = d['ws60r']; v = d['ws30r']; u = d['ws15r']
    return H.ext_preds(E, lambda e: (33 < w[e['known']] <= 77 and v[e['known']] > 50 and u[e['known']] > 50)
                       if e['kind'] == 'trough' else
                       (23 <= w[e['known']] < 67 and v[e['known']] < 50 and u[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 24
@idea(24, idea='idea 23 on the ws3r anchor: a ws3r R1 trough predicts over77 when ws15r > 50, ws30r > 50 and 33 < ws60r <= 77 '
               'at the known row; a ws3r R1 peak predicts under23 when ws15r < 50, ws30r < 50 and 23 <= ws60r < 67',
      lines=['ws3r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws15r > 50, ws30r > 50, 33 < ws60r <= 77; peak -> ws15r < 50, ws30r < 50, '
                '23 <= ws60r < 67',
      yes_if='on both tables: precision >= 0.90, held on >= 6 of 7 days, events_predicted > idea 23 (18 / 18) and median '
             'turn lead >= idea 23 (163 / 159 min)',
      base_text='every ws3r R1 extremum')
def i24(d):
    E = H.ext_stretch(d, 'ws3r'); w = d['ws60r']; v = d['ws30r']; u = d['ws15r']
    return H.ext_preds(E, lambda e: (33 < w[e['known']] <= 77 and v[e['known']] > 50 and u[e['known']] > 50)
                       if e['kind'] == 'trough' else
                       (23 <= w[e['known']] < 67 and v[e['known']] < 50 and u[e['known']] < 50)), H.ext_preds(E)


# ------------------------------------------------------------------------------------------------ 25
@idea(25, idea='no ws60r side: a ws3r R1 trough predicts over77 when ws15r > 50 and ws30r > 50 and ws60r is inside 23..77 '
               '(23 < ws60r <= 77) at the known row; a ws3r R1 peak predicts under23 when ws15r < 50, ws30r < 50 and '
               '23 <= ws60r < 77',
      lines=['ws3r', 'ws15r', 'ws30r', 'ws60r'], extremum_rule=R1_TEXT,
      condition='at the known row: trough -> ws15r > 50, ws30r > 50, 23 < ws60r <= 77; peak -> ws15r < 50, ws30r < 50, '
                '23 <= ws60r < 77',
      yes_if='on both tables: precision >= 0.85, held on >= 6 of 7 days, median turn lead > idea 24 (175.5 / 175.5 min)',
      base_text='every ws3r R1 extremum')
def i25(d):
    E = H.ext_stretch(d, 'ws3r'); w = d['ws60r']; v = d['ws30r']; u = d['ws15r']
    return H.ext_preds(E, lambda e: (23 < w[e['known']] <= 77 and v[e['known']] > 50 and u[e['known']] > 50)
                       if e['kind'] == 'trough' else
                       (23 <= w[e['known']] < 77 and v[e['known']] < 50 and u[e['known']] < 50)), H.ext_preds(E)


def finish(n, out, write, learned='', rule='50-crossed'):
    meta, _ = IDEAS[n]
    yes = meta['yes_fn'](out) if 'yes_fn' in meta else None
    print('RESULT', 'yes' if yes else 'no')
    if write:
        e = {k: meta[k] for k in ('idea', 'lines', 'extremum_rule', 'condition', 'yes_if')}
        if rule == '50-crossed':
            e['events_rule'] = '50-crossed'
        e['base'] = {}
        for k in out:
            b = out[k][1]
            e['base'][k] = dict(H.slim(b), days_held=b['days_held'], rule=meta.get('base_text', ''))
            for f in ('base_at_level', 'base_at_level_per_day', 'at_level', 'at_level_by_kind',
                      'D_base_at_level_mixed_kinds'):
                if f in b:
                    e['base'][k][f] = b[f]
        for k in out:
            e[k] = dict(H.slim(out[k][0]), days_held=out[k][0]['days_held'])
        e['result'] = 'yes' if yes else 'no'
        e['script'] = 'agent03/ideas.py %d' % n
        e['learned'] = learned
        print('ledger n', H.append(e))


YES = {1: yes_gen(prec=0.60, held=5),
       2: yes_gen(prec=0.60, lift=0.10, held=5),
       3: yes_gen(prec=0.70, lift=0.10, held=5),
       4: yes_gen(prec=0.70, lift=0.10, held=5),
       5: yes_gen(prec=0.75, lift=0.10, held=5),
       6: yes_gen(prec=0.65, lift=0.10, held=5),
       7: yes_gen(prec=0.80, lift=0.20, held=5),
       8: yes_gen(prec_by={'1min': 0.86, '3min': 0.80}, held=5),
       9: yes_gen(prec=0.60, lift=0.10, held=5),
       10: yes_gen(prec_by={'1min': 0.86, '3min': 0.80}, held=5),
       11: yes_gen(prec=0.75, held=5, lead=92),
       12: yes_gen(prec=0.70, lift=0.10, held=5),
       13: yes_gen(prec=0.60, held=5, lead=120),
       14: yes_gen(prec_by={'1min': 0.86, '3min': 0.80}, held=5),
       15: yes_gen(prec_by={'1min': 0.86, '3min': 0.80}, held=5),
       16: yes_gen(prec=0.65, lift=0.10, held=5),
       17: yes_gen(prec=0.85, held=6),
       18: yes_gen(prec=0.85, held=6),
       19: yes_gen(prec=0.95),
       20: yes_gen(prec=0.90, held=6, turn_lead_by={'1min': 68, '3min': 48}),
       21: yes_gen(prec=0.90, held=6, lead_by={'1min': 102, '3min': 120}),
       22: yes_gen(prec=0.90, held=6, turn_lead_by={'1min': 122, '3min': 126}),
       23: yes_gen(prec=0.90, held=6, turn_lead_by={'1min': 122, '3min': 126}),
       24: (lambda out: yes_gen(prec=0.90, held=6, turn_lead_by={'1min': 162.9, '3min': 158.9})(out)
                         and out['1min'][0]['events_predicted'] > 18 and out['3min'][0]['events_predicted'] > 18),
       25: yes_gen(prec=0.85, held=6, turn_lead_by={'1min': 175.5, '3min': 175.5}),
       }
for _n, _f in YES.items():
    IDEAS[_n][0]['yes_fn'] = _f

if __name__ == '__main__':
    # entries 1-25 were run on every cross (python3 ideas.py N --every-cross reproduces them).
    # From sitting 2 on, the default is the HIS 1129 rules (50-crossed events, base at ws60r's own level).
    n = int(sys.argv[1])
    meta, build = IDEAS[n]
    if 'yes_fn' not in meta:
        raise SystemExit('no yes_if fn')
    rule = 'every-cross' if '--every-cross' in sys.argv else '50-crossed'
    out = H.run(build) if rule == 'every-cross' else H.run2(build)
    learned = ''
    if '--learned' in sys.argv:
        learned = sys.argv[sys.argv.index('--learned') + 1]
    finish(n, out, '--write' in sys.argv, learned, rule)
