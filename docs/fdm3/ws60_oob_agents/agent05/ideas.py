"""agent05 ideas. `python3 ideas.py N` runs idea N on both tables and writes pending_N.json;
`python3 ideas.py N --learned "..."` appends that pending entry to ledger.jsonl.
Every idea's yes_if text and its yes() check are written here BEFORE the idea is run."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5  # noqa: E402

SCRIPT = 'agent05/ideas.py'
IDEAS = {}
_EX = {}


def ex(d, line, rule='close50', D=None, m=None):
    key = (d['which'], line, rule, D, m)
    if key not in _EX:
        _EX[key] = h5.extrema(d, line, rule, D=D, m=m)
    return _EX[key]


def yes_std(out, dprec=0.10, min_days=5, min_ev=10):
    ok = True
    for w in ('1min', '3min'):
        r, b = out[w]['res'], out[w]['base']
        if r['precision'] is None or b['precision'] is None:
            return False
        ok &= r['precision'] >= b['precision'] + dprec
        ok &= r['days_held'] >= min_days
        ok &= r['events_predicted'] >= min_ev
    return bool(ok)


STD_YES = ('on BOTH tables: precision >= base precision + 0.10, AND days_held >= 5 of 7 (a day holds when it has '
           'predictions and its precision beats the base precision), AND events_predicted >= 10')


def idea(n, **kw):
    def deco(fn):
        kw['preds'] = fn
        IDEAS[n] = kw
        return fn
    return deco


# ---------------------------------------------------------------------------------------------------------------- 1
@idea(1, idea='a deep ws30r extremum (trough <= 20 / peak >= 80) predicts the ws60r-to-oob better than every ws30r '
              'extremum', lines=['ws30r'],
      extremum_rule='close50: trough = min of ws30r over the 2 h lookback ending at the row where ws30r crosses back '
                    'over 50 after a cross under 50; known at that cross-over row (peak mirrored: max over 2 h, known '
                    'at the cross back under 50); one per stretch, deduped by row',
      condition='trough value <= 20 -> over77; peak value >= 80 -> under23; the prediction lasts until the next '
                'ws60r-to-oob; correct when that next event is the named kind',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws30r')))
def i1(d):
    return h5.to_preds([r for r in ex(d, 'ws30r') if (r['kind'] == 'trough' and r['val'] <= 20) or
                        (r['kind'] == 'peak' and r['val'] >= 80)])

# ---------------------------------------------------------------------------------------------------------------- 2
@idea(2, idea='a ws10r extremum predicts when ws30r already sits on the far side of 50 (trough with ws30r >= 50, '
              'peak with ws30r <= 50) at the extremum\'s known row', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at row k and ws30r[k] >= 50 -> over77; ws10r peak and ws30r[k] <= 50 -> under23; '
                'lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i2(d):
    x = d['ws30r']
    return h5.to_preds([r for r in ex(d, 'ws10r') if (r['kind'] == 'trough' and x[r['k']] >= 50) or
                        (r['kind'] == 'peak' and x[r['k']] <= 50)])

def far_side(d, trig, filt, thr=50.0, rule='close50', D=None, m=None):
    """extrema of `trig` kept when every line in `filt` sits on the far side of thr at the known row:
    trough kept when filt[k] >= thr, peak kept when filt[k] <= 100 - thr"""
    out = []
    for r in ex(d, trig, rule, D, m):
        k = r['k']
        if r['kind'] == 'trough' and all(d[f][k] >= thr for f in filt):
            out.append(r)
        elif r['kind'] == 'peak' and all(d[f][k] <= 100 - thr for f in filt):
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 3
@idea(3, idea='the idea 2 filter moved up one line: a ws15r extremum with ws30r on the far side of 50', lines=['ws15r', 'ws30r'],
      extremum_rule='close50 on ws15r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws15r trough known at k and ws30r[k] >= 50 -> over77; ws15r peak and ws30r[k] <= 50 -> under23; '
                'lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws15r')))
def i3(d):
    return h5.to_preds(far_side(d, 'ws15r', ['ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 4
@idea(4, idea='idea 2 with an earlier known row: the ws10r trough is known once ws10r is 10 points off its 2 h min '
              '(peak: 10 under its 2 h max), with ws30r on the far side of 50 at that row', lines=['ws10r', 'ws30r'],
      extremum_rule='rise D=10: inside a below-50 stretch of ws10r (from its cross under 50), the trough is known at the '
                    'first row where ws10r - min(ws10r over the 2 h lookback) >= 10, else at the cross back over 50; '
                    'value = that 2 h min; peak mirrored; one per stretch',
      condition='trough known at k and ws30r[k] >= 50 -> over77; peak and ws30r[k] <= 50 -> under23; lasts until the '
                'next ws60r-to-oob',
      yes_if=STD_YES + '; and median_lead_min > idea 2 (124 on 1min, 105 on 3min) on both tables', 
      yes=lambda o: yes_std(o) and o['1min']['res']['median_lead_min'] > 124 and o['3min']['res']['median_lead_min'] > 105,
      base=lambda d: h5.to_preds(ex(d, 'ws10r', 'rise', D=10)))
def i4(d):
    return h5.to_preds(far_side(d, 'ws10r', ['ws30r'], rule='rise', D=10))

# ---------------------------------------------------------------------------------------------------------------- 5
@idea(5, idea='the idea 2 filter on a lower trigger: a ws5r extremum with ws30r on the far side of 50', lines=['ws5r', 'ws30r'],
      extremum_rule='close50 on ws5r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws5r trough known at k and ws30r[k] >= 50 -> over77; ws5r peak and ws30r[k] <= 50 -> under23; '
                'lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws5r')))
def i5(d):
    return h5.to_preds(far_side(d, 'ws5r', ['ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 6
@idea(6, idea='idea 2 with two filter lines: a ws10r extremum with BOTH ws15r and ws30r on the far side of 50', 
      lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and ws15r[k] >= 50 and ws30r[k] >= 50 -> over77; peak with both <= 50 -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 2 (0.723 / 0.685) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.723 and o['3min']['res']['precision'] > 0.685,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i6(d):
    return h5.to_preds(far_side(d, 'ws10r', ['ws15r', 'ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 7
@idea(7, idea='the stack of idea 6 one line lower: a ws5r extremum with ws10r, ws15r and ws30r all on the far side of 50',
      lines=['ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws5r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws5r trough known at k and ws10r, ws15r, ws30r all >= 50 at k -> over77; peak with all three <= 50 -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws5r')))
def i7(d):
    return h5.to_preds(far_side(d, 'ws5r', ['ws10r', 'ws15r', 'ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 8
@idea(8, idea='idea 6 plus the depth of the ws10r extremum itself: trough <= 20 / peak >= 80',
      lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough value <= 20 known at k, ws15r[k] >= 50 and ws30r[k] >= 50 -> over77; peak value >= 80 with '
                'both <= 50 -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 6 (0.811 / 0.741) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.811 and o['3min']['res']['precision'] > 0.741,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i8(d):
    return h5.to_preds([r for r in far_side(d, 'ws10r', ['ws15r', 'ws30r'])
                        if (r['kind'] == 'trough' and r['val'] <= 20) or (r['kind'] == 'peak' and r['val'] >= 80)])

# ---------------------------------------------------------------------------------------------------------------- 9
@idea(9, idea='the stack read from the top line: a ws30r extremum with ws10r and ws15r on the far side of 50 at its known row',
      lines=['ws30r', 'ws10r', 'ws15r'],
      extremum_rule='close50 on ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws30r trough known at k and ws10r[k] >= 50 and ws15r[k] >= 50 -> over77; peak with both <= 50 -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws30r')))
def i9(d):
    return h5.to_preds(far_side(d, 'ws30r', ['ws10r', 'ws15r']))

def last_ext(d, line, rule='close50', D=None, m=None):
    """per row: the latest extremum of `line` known at or before that row (dict or None)"""
    exs = ex(d, line, rule, D, m)
    st = h5.state(d, exs)
    return exs, st


# ---------------------------------------------------------------------------------------------------------------- 10
@idea(10, idea='a ws10r extremum predicts when the last known ws30r extremum is the same kind and deep (trough <= 25 / '
               'peak >= 75): the depth of the higher line\'s last extremum', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and on ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and the latest ws30r extremum known at or before k is a trough with value <= 25 '
                '-> over77; ws10r peak and the latest ws30r extremum is a peak >= 75 -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i10(d):
    e30, st = last_ext(d, 'ws30r')
    out = []
    for r in ex(d, 'ws10r'):
        j = st[r['k']]
        if j < 0:
            continue
        q = e30[j]
        if r['kind'] == 'trough' and q['kind'] == 'trough' and q['val'] <= 25:
            out.append(r)
        elif r['kind'] == 'peak' and q['kind'] == 'peak' and q['val'] >= 75:
            out.append(r)
    return h5.to_preds(out)

def last_deep(d, trig_exs, lines, thr=25.0):
    """keep trigger extrema whose every `lines` latest known extremum is the same kind and deep: trough <= thr, peak >= 100-thr"""
    st = {ln: last_ext(d, ln) for ln in lines}
    out = []
    for r in trig_exs:
        ok = True
        for ln in lines:
            exs, s_ = st[ln]
            j = s_[r['k']]
            if j < 0:
                ok = False; break
            q = exs[j]
            if q['kind'] != r['kind']:
                ok = False; break
            if r['kind'] == 'trough' and q['val'] > thr:
                ok = False; break
            if r['kind'] == 'peak' and q['val'] < 100 - thr:
                ok = False; break
        if ok:
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 11
@idea(11, idea='the depth of two higher lines\' last extremum: a ws10r extremum when the latest ws15r AND ws30r extrema are '
               'both the same kind and deep (trough <= 25 / peak >= 75)', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k, latest ws15r and ws30r extrema known at or before k both troughs <= 25 -> '
                'over77; peaks >= 75 mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 10 (0.743 / 0.815) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.743 and o['3min']['res']['precision'] > 0.815,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i11(d):
    return h5.to_preds(last_deep(d, ex(d, 'ws10r'), ['ws15r', 'ws30r']))

def union(d, lines, rule='close50', D=None, m=None):
    out = []
    for ln in lines:
        out += ex(d, ln, rule, D, m)
    out.sort(key=lambda r: r['k'])
    return out


# ---------------------------------------------------------------------------------------------------------------- 12
@idea(12, idea='idea 10 with any lower line as the trigger: a ws5r, ws10r or ws15r extremum when the last known ws30r '
               'extremum is the same kind and deep (trough <= 25 / peak >= 75)', lines=['ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on each line (2 h lookback min/max, known at the cross back over/under 50)',
      condition='any ws5r/ws10r/ws15r trough known at k with the latest ws30r extremum known at or before k a trough <= 25 '
                '-> over77; peaks >= 75 mirrored -> under23; each trigger is its own prediction; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted > idea 10 (12 / 12) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['events_predicted'] > 12 and o['3min']['res']['events_predicted'] > 12,
      base=lambda d: h5.to_preds(union(d, ['ws5r', 'ws10r', 'ws15r'])))
def i12(d):
    return h5.to_preds(last_deep(d, union(d, ['ws5r', 'ws10r', 'ws15r']), ['ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 13
@idea(13, idea='idea 10 without the depth: a ws10r extremum when the last known ws30r extremum is simply the same kind '
               '(any depth) - does the depth of ws30r\'s last extremum matter', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and the latest ws30r extremum known at or before k is a trough -> over77; peak '
                'mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i13(d):
    return h5.to_preds(last_deep(d, ex(d, 'ws10r'), ['ws30r'], thr=100.0))

# ---------------------------------------------------------------------------------------------------------------- 14
@idea(14, idea='idea 10 with ws15r as the deep higher line: a ws10r extremum when the last known ws15r extremum is the '
               'same kind and deep (trough <= 25 / peak >= 75)', lines=['ws10r', 'ws15r'],
      extremum_rule='close50 on ws10r and ws15r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and the latest ws15r extremum known at or before k is a trough <= 25 -> over77; '
                'peak >= 75 mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i14(d):
    return h5.to_preds(last_deep(d, ex(d, 'ws10r'), ['ws15r']))

# ---------------------------------------------------------------------------------------------------------------- 15
@idea(15, idea='idea 6 OR idea 10: a ws10r extremum when ws15r and ws30r sit on the far side of 50, or when the last '
               'ws30r extremum is the same kind and deep', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and (ws15r[k] >= 50 and ws30r[k] >= 50, or the latest ws30r extremum is a trough '
                '<= 25) -> over77; mirrored for peaks (<= 50 / peak >= 75) -> under23; one prediction per ws10r extremum; '
                'lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted >= 20 on 1min and >= 18 on 3min',
      yes=lambda o: yes_std(o) and o['1min']['res']['events_predicted'] >= 20 and o['3min']['res']['events_predicted'] >= 18,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i15(d):
    a = {r['k']: r for r in far_side(d, 'ws10r', ['ws15r', 'ws30r'])}
    for r in last_deep(d, ex(d, 'ws10r'), ['ws30r']):
        a[r['k']] = r
    return h5.to_preds(sorted(a.values(), key=lambda r: r['k']))

def gap_cond(d, trig_exs, line, min_gap_min):
    """keep trigger extrema whose `line` latest extremum (known <= k) is the same kind and sits at least min_gap_min
    minutes before the trigger extremum's own row on the x axis (pos - pos)"""
    exs, st = last_ext(d, line)
    out = []
    for r in trig_exs:
        j = st[r['k']]
        if j < 0:
            continue
        q = exs[j]
        if q['kind'] == r['kind'] and (r['pos'] - q['pos']) * d['step'] >= min_gap_min:
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 16
@idea(16, idea='x-axis positioning: a ws10r extremum when the last known ws30r extremum is the same kind and its row sits '
               '>= 60 min before the ws10r extremum\'s row (ws30r turned first, well ahead)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50); the '
                    'extremum row = the row of that min/max',
      condition='ws10r trough known at k, latest ws30r extremum known at or before k is a trough and ws10r_trough_row - '
                'ws30r_trough_row >= 60 min -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i16(d):
    return h5.to_preds(gap_cond(d, ex(d, 'ws10r'), 'ws30r', 60))

def rel_depth(d, trig_exs, line, margin):
    """keep trigger extrema whose `line` latest extremum is the same kind and deeper than the trigger's by >= margin:
    trough: trig_val - line_val >= margin; peak: line_val - trig_val >= margin"""
    exs, st = last_ext(d, line)
    out = []
    for r in trig_exs:
        j = st[r['k']]
        if j < 0:
            continue
        q = exs[j]
        if q['kind'] != r['kind']:
            continue
        dv = (r['val'] - q['val']) if r['kind'] == 'trough' else (q['val'] - r['val'])
        if dv >= margin:
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 17
@idea(17, idea='relative depth: a ws10r extremum when the last known ws30r extremum is the same kind and at least 10 points '
               'deeper than the ws10r one (ws10r trough >= ws30r trough + 10; ws10r peak <= ws30r peak - 10)',
      lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k, latest ws30r extremum known at or before k a trough with ws10r_val - ws30r_val '
                '>= 10 -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i17(d):
    return h5.to_preds(rel_depth(d, ex(d, 'ws10r'), 'ws30r', 10))

# ---------------------------------------------------------------------------------------------------------------- 18
@idea(18, idea='idea 10 with ws15r as the trigger: a ws15r extremum when the last known ws30r extremum is the same kind '
               'and deep (trough <= 25 / peak >= 75)', lines=['ws15r', 'ws30r'],
      extremum_rule='close50 on ws15r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws15r trough known at k and the latest ws30r extremum known at or before k a trough <= 25 -> over77; '
                'peak >= 75 mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws15r')))
def i18(d):
    return h5.to_preds(last_deep(d, ex(d, 'ws15r'), ['ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 19
@idea(19, idea='idea 10 with a looser depth on the last ws30r extremum: trough <= 35 / peak >= 65 (idea 10 used 25 / 75, '
               'idea 13 any depth)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and the latest ws30r extremum known at or before k a trough <= 35 -> over77; '
                'peak >= 65 mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted > idea 10 (12 / 12) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['events_predicted'] > 12 and o['3min']['res']['events_predicted'] > 12,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i19(d):
    return h5.to_preds(last_deep(d, ex(d, 'ws10r'), ['ws30r'], thr=35.0))

# ---------------------------------------------------------------------------------------------------------------- 20
@idea(20, idea='idea 2 plus the direction of ws30r: a ws10r extremum with ws30r on the far side of 50 AND still moving '
               'away from 50 over the last 30 min (trough: ws30r[k] > ws30r[k-30 min]; peak: ws30r[k] < ws30r[k-30 min])',
      lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k, ws30r[k] >= 50 and ws30r[k] > ws30r[k - 30 min] -> over77; peak mirrored (<= 50, '
                'falling) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 2 (0.723 / 0.685) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.723 and o['3min']['res']['precision'] > 0.685,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i20(d):
    x = d['ws30r']; b = 30 // d['step']
    return h5.to_preds([r for r in far_side(d, 'ws10r', ['ws30r']) if r['k'] >= b and
                        ((r['kind'] == 'trough' and x[r['k']] > x[r['k'] - b]) or
                         (r['kind'] == 'peak' and x[r['k']] < x[r['k'] - b]))])

def last_deep_rule(d, trig_exs, line, thr, rule, D=None, m=None):
    """last_deep with the higher line's extremum found by its own known-rule"""
    exs, st = last_ext(d, line, rule, D, m)
    out = []
    for r in trig_exs:
        j = st[r['k']]
        if j < 0:
            continue
        q = exs[j]
        if q['kind'] != r['kind']:
            continue
        if (r['kind'] == 'trough' and q['val'] <= thr) or (r['kind'] == 'peak' and q['val'] >= 100 - thr):
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 21
@idea(21, idea='idea 10 with the ws30r extremum known earlier: ws30r\'s trough is known once ws30r is 15 points off its 2 h '
               'min (rise D=15) instead of at its cross back over 50', lines=['ws10r', 'ws30r'],
      extremum_rule='ws10r: close50 (2 h lookback min, known at the cross back over 50). ws30r: rise D=15 inside its '
                    'below-50 stretch (known at the first row with ws30r - 2 h min >= 15, else at the cross back over 50); '
                    'peaks mirrored',
      condition='ws10r trough known at k and the latest ws30r extremum known at or before k a trough <= 25 -> over77; '
                'peak >= 75 mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted > idea 10 (12 / 12) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['events_predicted'] > 12 and o['3min']['res']['events_predicted'] > 12,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i21(d):
    return h5.to_preds(last_deep_rule(d, ex(d, 'ws10r'), 'ws30r', 25.0, 'rise', D=15))

# ---------------------------------------------------------------------------------------------------------------- 22
@idea(22, idea='idea 2 AND idea 10: a ws10r extremum with ws30r on the far side of 50 at the known row AND the last ws30r '
               'extremum the same kind and deep (trough <= 25 / peak >= 75)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k, ws30r[k] >= 50 and the latest ws30r extremum a trough <= 25 -> over77; peak '
                'mirrored (<= 50, peak >= 75) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 10 (0.743 / 0.815) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.743 and o['3min']['res']['precision'] > 0.815,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i22(d):
    return h5.to_preds(last_deep(d, far_side(d, 'ws10r', ['ws30r']), ['ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 23
@idea(23, idea='ws3r as the trigger under the stack: a ws3r extremum with ws10r, ws15r and ws30r all on the far side of 50',
      lines=['ws3r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws3r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws3r trough known at k and ws10r, ws15r, ws30r all >= 50 at k -> over77; peak with all three <= 50 -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws3r')))
def i23(d):
    return h5.to_preds(far_side(d, 'ws3r', ['ws10r', 'ws15r', 'ws30r']))

# ---------------------------------------------------------------------------------------------------------------- 24
@idea(24, idea='idea 10 on ws3r: a ws3r extremum when the last known ws30r extremum is the same kind and deep '
               '(trough <= 25 / peak >= 75)', lines=['ws3r', 'ws30r'],
      extremum_rule='close50 on ws3r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws3r trough known at k and the latest ws30r extremum known at or before k a trough <= 25 -> over77; '
                'peak >= 75 mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws3r')))
def i24(d):
    return h5.to_preds(last_deep(d, ex(d, 'ws3r'), ['ws30r']))

def combo25(d):
    a = {}
    for r in far_side(d, 'ws10r', ['ws15r', 'ws30r']) + last_deep(d, ex(d, 'ws10r'), ['ws30r']):
        a[('ws10r', r['k'])] = r
    for r in far_side(d, 'ws3r', ['ws10r', 'ws15r', 'ws30r']) + last_deep(d, ex(d, 'ws3r'), ['ws30r']):
        a[('ws3r', r['k'])] = r
    return sorted(a.values(), key=lambda r: r['k'])


# ---------------------------------------------------------------------------------------------------------------- 25
@idea(25, idea='the yes ideas pooled: a ws10r or ws3r extremum when the lines above it sit on the far side of 50 (ws10r: '
               'ws15r+ws30r; ws3r: ws10r+ws15r+ws30r) OR the last ws30r extremum is the same kind and deep (<= 25 / >= 75)',
      lines=['ws3r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max, known at the cross back over/under 50)',
      condition='each qualifying ws10r or ws3r extremum is its own prediction (trough -> over77, peak -> under23); lasts '
                'until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.70 and events_predicted >= 22 on both tables',
      yes=lambda o: yes_std(o) and all(o[w]['res']['precision'] >= 0.70 and o[w]['res']['events_predicted'] >= 22
                                       for w in ('1min', '3min')),
      base=lambda d: h5.to_preds(union(d, ['ws3r', 'ws10r'])))
def i25(d):
    return h5.to_preds(combo25(d))


def main():
    n = int(sys.argv[1])
    pend = os.path.join(h5.HERE, 'pending_%d.json' % n)
    if '--learned' in sys.argv:
        e = json.load(open(pend))
        e['learned'] = sys.argv[sys.argv.index('--learned') + 1]
        with open(os.path.join(h5.HERE, 'ledger.jsonl'), 'a') as f:
            f.write(json.dumps(e) + '\n')
        os.remove(pend)
        print('appended n=%d result=%s ledger lines=%d' % (n, e['result'], h5.ledger_n()))
        return
    I = IDEAS[n]
    out = h5.run('#%d' % n, I['preds'], I['base'])
    res = 'yes' if I['yes'](out) else 'no'
    e = {'n': n, 'idea': I['idea'], 'lines': I['lines'], 'extremum_rule': I['extremum_rule'],
         'condition': I['condition'], 'yes_if': I['yes_if'],
         'base': {w: h5.slim(out[w]['base']) for w in out}}
    for w in out:
        e[w] = h5.slim(out[w]['res'])
    e['result'] = res
    e['script'] = SCRIPT
    json.dump(e, open(pend, 'w'))
    print('#%d result=%s' % (n, res))


if __name__ == '__main__':
    main()
