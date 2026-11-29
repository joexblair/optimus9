"""agent05 ideas, sitting 2 (ledger entries 26-50). Same scoring as ideas.py (see h5.py docstring).
`python3 ideas2.py N` runs idea N on both tables and writes pending_N.json;
`python3 ideas2.py N --learned "..."` appends that pending entry to ledger.jsonl.
Every idea's yes_if text and its yes() check are written here BEFORE the idea is run."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5  # noqa: E402
import ideas as I0  # noqa: E402

SCRIPT = 'agent05/ideas2.py'
idea = I0.idea
IDEAS = I0.IDEAS
ex, far_side, last_ext, last_deep, union = I0.ex, I0.far_side, I0.last_ext, I0.last_deep, I0.union
yes_std, STD_YES = I0.yes_std, I0.STD_YES


def same(r, q):
    return q is not None and q['kind'] == r['kind']


def deep(q, thr):
    """trough <= thr, peak >= 100 - thr"""
    return (q['kind'] == 'trough' and q['val'] <= thr) or (q['kind'] == 'peak' and q['val'] >= 100 - thr)


def latest(d, line, k, rule='close50', D=None, m=None):
    exs, st = last_ext(d, line, rule, D, m)
    j = st[k]
    return (exs[j], j) if j >= 0 else (None, -1)


def far(d, line, k, kind, thr=50.0):
    return d[line][k] >= thr if kind == 'trough' else d[line][k] <= 100 - thr


def P(rs):
    return h5.to_preds(sorted(rs, key=lambda r: r['k']))


def base_of(*lines):
    return lambda d: h5.to_preds(union(d, list(lines)))


def ref(n):
    """the ledger entry n (to compare against)"""
    for l in open(os.path.join(h5.HERE, 'ledger.jsonl')):
        e = json.loads(l)
        if e['n'] == n:
            return e
    return None


def i10_list(d):
    return last_deep(d, ex(d, 'ws10r'), ['ws30r'])


def i6_list(d):
    return far_side(d, 'ws10r', ['ws15r', 'ws30r'])


def i15_list(d):
    a = {r['k']: r for r in i6_list(d)}
    for r in i10_list(d):
        a[r['k']] = r
    return sorted(a.values(), key=lambda r: r['k'])


# ---------------------------------------------------------------------------------------------------------------- 26
@idea(26, idea='first of the episode: of the idea 10 predictions, keep only the FIRST ws10r extremum after each deep ws30r '
               'extremum (the earliest one alone)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='a deep ws30r extremum q (trough <= 25 / peak >= 75) is the latest ws30r extremum; the first ws10r '
                'extremum of the same kind known while q is the latest -> trough: over77, peak: under23; later ws10r '
                'extrema under the same q are dropped; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= idea 10 (0.743 / 0.815) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] >= 0.743 and o['3min']['res']['precision'] >= 0.815,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i26(d):
    e30, st = last_ext(d, 'ws30r')
    seen, out = set(), []
    for r in i10_list(d):
        j = st[r['k']]
        if j in seen:
            continue
        seen.add(j)
        out.append(r)
    return P(out)


def nth_since(d, trig, line, rule='close50'):
    """per trigger extremum r: (q, count) where q = the latest `line` extremum known at r's known row k and count =
    how many `trig` extrema of r's kind have been known at rows in [q.k, k] (r included)"""
    exs, st = last_ext(d, line, rule)
    cnt, out = {}, []
    for r in ex(d, trig):
        j = st[r['k']]
        if j < 0:
            out.append((r, None, 0)); continue
        key = (j, r['kind'])
        cnt[key] = cnt.get(key, 0) + 1
        out.append((r, exs[j], cnt[key]))
    return out


# ---------------------------------------------------------------------------------------------------------------- 27
@idea(27, idea='the repeat: a ws10r extremum that is the 2nd or later ws10r extremum of its kind since the latest ws30r '
               'extremum, when that ws30r extremum is the same kind (any depth)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k; the latest ws30r extremum known at or before k is a trough; at least one '
                'earlier ws10r trough was known at a row >= that ws30r trough\'s known row -> over77; peaks mirrored -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 13 (0.571 / 0.614, the same without the 2nd-or-later rule) + 0.10 on both',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.671 and o['3min']['res']['precision'] > 0.714,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i27(d):
    return P([r for r, q, c in nth_since(d, 'ws10r', 'ws30r') if same(r, q) and c >= 2])


# ---------------------------------------------------------------------------------------------------------------- 28
@idea(28, idea='the repeat under a deep ws30r: a ws10r extremum that is the 2nd or later ws10r extremum of its kind since '
               'the latest ws30r extremum, when that ws30r extremum is the same kind and deep (trough <= 25 / peak >= 75)',
      lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k; the latest ws30r extremum known at or before k is a trough <= 25; at least one '
                'earlier ws10r trough was known at a row >= that ws30r trough\'s known row -> over77; peaks mirrored '
                '(>= 75) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] >= 0.85 and o['3min']['res']['precision'] >= 0.85,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i28(d):
    return P([r for r, q, c in nth_since(d, 'ws10r', 'ws30r') if same(r, q) and deep(q, 25) and c >= 2])


# ---------------------------------------------------------------------------------------------------------------- 29
@idea(29, idea='idea 28 with three trigger lines pooled: a ws3r, ws5r or ws10r extremum that is the 2nd or later extremum of '
               'its kind ON ITS OWN LINE since the latest ws30r extremum, when that ws30r extremum is the same kind and deep '
               '(trough <= 25 / peak >= 75)', lines=['ws3r', 'ws5r', 'ws10r', 'ws30r'],
      extremum_rule='close50 on each line (2 h lookback min/max, known at the cross back over/under 50)',
      condition='for each trigger line separately: its trough known at k, the latest ws30r extremum known at or before k a '
                'trough <= 25, and at least one earlier trough of the same trigger line known at a row >= that ws30r '
                'trough\'s known row -> over77; peaks mirrored (>= 75) -> under23; each is its own prediction; lasts until '
                'the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.75 and events_predicted >= 15 on both tables',
      yes=lambda o: yes_std(o) and all(o[w]['res']['precision'] >= 0.75 and o[w]['res']['events_predicted'] >= 15
                                       for w in ('1min', '3min')),
      base=base_of('ws3r', 'ws5r', 'ws10r'))
def i29(d):
    out = []
    for t in ('ws3r', 'ws5r', 'ws10r'):
        out += [r for r, q, c in nth_since(d, t, 'ws30r') if same(r, q) and deep(q, 25) and c >= 2]
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 30
@idea(30, idea='x-axis order: a ws10r extremum when the latest ws15r and ws30r extrema are the same kind and sit on the x axis '
               'in the order ws30r row <= ws15r row <= ws10r row (the higher line\'s extremum came first)',
      lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50); the '
                    'extremum row = the row of that min/max',
      condition='ws10r trough known at k; the latest ws15r and ws30r extrema known at or before k are troughs; '
                'ws30r_trough_row <= ws15r_trough_row <= ws10r_trough_row -> over77; peaks mirrored -> under23; lasts '
                'until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i30(d):
    out = []
    for r in ex(d, 'ws10r'):
        q15, _ = latest(d, 'ws15r', r['k'])
        q30, _ = latest(d, 'ws30r', r['k'])
        if same(r, q15) and same(r, q30) and q30['pos'] <= q15['pos'] <= r['pos']:
            out.append(r)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 31
@idea(31, idea='x-axis proximity: a ws10r extremum when the latest ws30r extremum is the same kind and its row sits within '
               '30 min of the ws10r extremum\'s row on the x axis (either side)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50); the '
                    'extremum row = the row of that min/max',
      condition='ws10r trough known at k; the latest ws30r extremum known at or before k is a trough; |ws10r_trough_row - '
                'ws30r_trough_row| <= 30 min -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i31(d):
    out = []
    for r in ex(d, 'ws10r'):
        q, _ = latest(d, 'ws30r', r['k'])
        if same(r, q) and abs(r['pos'] - q['pos']) * d['step'] <= 30:
            out.append(r)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 32
@idea(32, idea='x-axis age: a ws10r extremum when the latest ws30r extremum is the same kind and became known within the '
               '60 min before the ws10r extremum\'s known row (a fresh ws30r extremum)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k; the latest ws30r extremum known at or before k is a trough with known row k30 '
                'and (k - k30) <= 60 min -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i32(d):
    out = []
    for r in ex(d, 'ws10r'):
        q, _ = latest(d, 'ws30r', r['k'])
        if same(r, q) and (r['k'] - q['k']) * d['step'] <= 60:
            out.append(r)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 33
@idea(33, idea='ws15r\'s depth with ws30r\'s position: a ws10r extremum with ws30r on the far side of 50 at the known row AND '
               'the latest ws15r extremum the same kind and deep (trough <= 25 / peak >= 75)', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws15r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k, ws30r[k] >= 50, and the latest ws15r extremum known at or before k a trough <= 25 '
                '-> over77; peaks mirrored (ws30r[k] <= 50, ws15r peak >= 75) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 2 (0.723 / 0.685) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.723 and o['3min']['res']['precision'] > 0.685,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i33(d):
    return P(last_deep(d, far_side(d, 'ws10r', ['ws30r']), ['ws15r']))


def prev_same(d, line):
    """per extremum of `line`: the previous extremum of the same kind (dict or None)"""
    last, out = {}, {}
    for r in ex(d, line):
        out[(r['k'], r['kind'])] = last.get(r['kind'])
        last[r['kind']] = r
    return out


# ---------------------------------------------------------------------------------------------------------------- 34
@idea(34, idea='the trigger\'s own sequence: a ws10r extremum with ws30r on the far side of 50 (idea 2) AND a higher trough than '
               'the previous ws10r trough (peak: a lower peak than the previous ws10r peak)', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50); the previous trough = '
                    'the ws10r trough before it in known-row order',
      condition='ws10r trough known at k, ws30r[k] >= 50, and its value > the previous ws10r trough\'s value -> over77; peak '
                'with ws30r[k] <= 50 and value < the previous ws10r peak\'s value -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 2 (0.723 / 0.685) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.723 and o['3min']['res']['precision'] > 0.685,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i34(d):
    pv = prev_same(d, 'ws10r')
    out = []
    for r in far_side(d, 'ws10r', ['ws30r']):
        q = pv[(r['k'], r['kind'])]
        if q is None:
            continue
        if (r['kind'] == 'trough' and r['val'] > q['val']) or (r['kind'] == 'peak' and r['val'] < q['val']):
            out.append(r)
    return P(out)


def higher_low(d, line, rs):
    pv = prev_same(d, line)
    out = []
    for r in rs:
        q = pv[(r['k'], r['kind'])]
        if q is None:
            continue
        if (r['kind'] == 'trough' and r['val'] > q['val']) or (r['kind'] == 'peak' and r['val'] < q['val']):
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 35
@idea(35, idea='idea 34\'s higher trough on ws3r under the full stack: a ws3r extremum with ws10r, ws15r, ws30r on the far side '
               'of 50 (idea 23) AND a higher trough than the previous ws3r trough (peak: lower than the previous ws3r peak)',
      lines=['ws3r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws3r (2 h lookback min/max, known at the cross back over/under 50); previous = the ws3r '
                    'extremum of the same kind before it in known-row order',
      condition='ws3r trough known at k, ws10r/ws15r/ws30r all >= 50 at k, value > previous ws3r trough value -> over77; '
                'peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 23 (0.692 / 0.675) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.692 and o['3min']['res']['precision'] > 0.675,
      base=lambda d: h5.to_preds(ex(d, 'ws3r')))
def i35(d):
    return P(higher_low(d, 'ws3r', far_side(d, 'ws3r', ['ws10r', 'ws15r', 'ws30r'])))


# ---------------------------------------------------------------------------------------------------------------- 36
@idea(36, idea='the higher trough alone: a ws10r trough higher than the previous ws10r trough (peak: lower than the previous '
               'ws10r peak), with no other line in the condition', lines=['ws10r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50); previous = the ws10r '
                    'extremum of the same kind before it in known-row order',
      condition='ws10r trough known at k with value > the previous ws10r trough value -> over77; peak with value < the '
                'previous ws10r peak value -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i36(d):
    return P(higher_low(d, 'ws10r', ex(d, 'ws10r')))


# ---------------------------------------------------------------------------------------------------------------- 37
@idea(37, idea='idea 6 plus idea 34\'s higher trough: a ws10r extremum with ws15r AND ws30r on the far side of 50 and a higher '
               'trough than the previous ws10r trough (peak: lower than the previous ws10r peak)',
      lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50); previous = the ws10r '
                    'extremum of the same kind before it in known-row order',
      condition='ws10r trough known at k, ws15r[k] >= 50, ws30r[k] >= 50, value > previous ws10r trough value -> over77; '
                'peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 6 (0.811 / 0.741) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.811 and o['3min']['res']['precision'] > 0.741,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i37(d):
    return P(higher_low(d, 'ws10r', far_side(d, 'ws10r', ['ws15r', 'ws30r'])))


# ---------------------------------------------------------------------------------------------------------------- 38
@idea(38, idea='idea 34 moved up one line: a ws15r extremum with ws30r on the far side of 50 AND a higher trough than the '
               'previous ws15r trough (peak: lower than the previous ws15r peak)', lines=['ws15r', 'ws30r'],
      extremum_rule='close50 on ws15r (2 h lookback min/max, known at the cross back over/under 50); previous = the ws15r '
                    'extremum of the same kind before it in known-row order',
      condition='ws15r trough known at k, ws30r[k] >= 50, value > previous ws15r trough value -> over77; peaks mirrored '
                '-> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 3 (0.723 / 0.689) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.723 and o['3min']['res']['precision'] > 0.689,
      base=lambda d: h5.to_preds(ex(d, 'ws15r')))
def i38(d):
    return P(higher_low(d, 'ws15r', far_side(d, 'ws15r', ['ws30r'])))


def mean_depth(d, trig_exs, lines, thr):
    """keep trigger extrema whose `lines` latest extrema are all the same kind and the mean of their values <= thr
    (trough) / >= 100 - thr (peak)"""
    out = []
    for r in trig_exs:
        qs = [latest(d, ln, r['k'])[0] for ln in lines]
        if not all(same(r, q) for q in qs):
            continue
        mv = float(np.mean([q['val'] for q in qs]))
        if (r['kind'] == 'trough' and mv <= thr) or (r['kind'] == 'peak' and mv >= 100 - thr):
            out.append(r)
    return out


# ---------------------------------------------------------------------------------------------------------------- 39
@idea(39, idea='the depth of two lines\' last extremum together: a ws10r extremum when the latest ws15r and ws30r extrema are '
               'both the same kind and the mean of their two values is deep (trough mean <= 30 / peak mean >= 70)',
      lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k; the latest ws15r and ws30r extrema known at or before k are troughs with '
                '(ws15r_val + ws30r_val) / 2 <= 30 -> over77; peaks mirrored (mean >= 70) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i39(d):
    return P(mean_depth(d, ex(d, 'ws10r'), ['ws15r', 'ws30r'], 30.0))


# ---------------------------------------------------------------------------------------------------------------- 40
@idea(40, idea='idea 39 with a looser mean depth: the mean of the latest ws15r and ws30r same-kind extremum values <= 35 '
               '(peak mean >= 65), on a ws10r trigger', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k; the latest ws15r and ws30r extrema known at or before k are troughs with '
                '(ws15r_val + ws30r_val) / 2 <= 35 -> over77; peaks mirrored (mean >= 65) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted > idea 39 (11 / 12) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['events_predicted'] > 11 and o['3min']['res']['events_predicted'] > 12,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i40(d):
    return P(mean_depth(d, ex(d, 'ws10r'), ['ws15r', 'ws30r'], 35.0))


# ---------------------------------------------------------------------------------------------------------------- 41
@idea(41, idea='idea 39 on ws3r with three lines\' depth: a ws3r extremum when the latest ws10r, ws15r and ws30r extrema are '
               'all the same kind and the mean of their three values is deep (trough mean <= 30 / peak mean >= 70)',
      lines=['ws3r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws3r, ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws3r trough known at k; the latest ws10r, ws15r, ws30r extrema known at or before k are troughs with the '
                'mean of their values <= 30 -> over77; peaks mirrored (mean >= 70) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.75 on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] >= 0.75 and o['3min']['res']['precision'] >= 0.75,
      base=lambda d: h5.to_preds(ex(d, 'ws3r')))
def i41(d):
    return P(mean_depth(d, ex(d, 'ws3r'), ['ws10r', 'ws15r', 'ws30r'], 30.0))


# ---------------------------------------------------------------------------------------------------------------- 42
@idea(42, idea='idea 39 on a ws3r trigger: a ws3r extremum when the latest ws15r and ws30r extrema are both the same kind and '
               'the mean of their two values is deep (trough mean <= 30 / peak mean >= 70)',
      lines=['ws3r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws3r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws3r trough known at k; the latest ws15r and ws30r extrema known at or before k are troughs with '
                '(ws15r_val + ws30r_val) / 2 <= 30 -> over77; peaks mirrored (mean >= 70) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.75 on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] >= 0.75 and o['3min']['res']['precision'] >= 0.75,
      base=lambda d: h5.to_preds(ex(d, 'ws3r')))
def i42(d):
    return P(mean_depth(d, ex(d, 'ws3r'), ['ws15r', 'ws30r'], 30.0))


# ---------------------------------------------------------------------------------------------------------------- 43
@idea(43, idea='idea 15 OR idea 39 on ws10r: a ws10r extremum when ws15r and ws30r sit on the far side of 50, OR the latest ws30r '
               'extremum is the same kind and deep (<= 25 / >= 75), OR the latest ws15r and ws30r extrema are the same kind '
               'with a mean value <= 30 / >= 70', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='one prediction per qualifying ws10r extremum (trough -> over77, peak -> under23); lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.75 on both tables and events_predicted >= 20 on 1min and >= 18 on 3min',
      yes=lambda o: yes_std(o) and all(o[w]['res']['precision'] >= 0.75 for w in ('1min', '3min')) and
      o['1min']['res']['events_predicted'] >= 20 and o['3min']['res']['events_predicted'] >= 18,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i43(d):
    a = {r['k']: r for r in i15_list(d)}
    for r in mean_depth(d, ex(d, 'ws10r'), ['ws15r', 'ws30r'], 30.0):
        a[r['k']] = r
    return P(a.values())


def i34_list(d):
    return higher_low(d, 'ws10r', far_side(d, 'ws10r', ['ws30r']))


# ---------------------------------------------------------------------------------------------------------------- 44
@idea(44, idea='idea 15 OR idea 34 on ws10r: a ws10r extremum when ws15r and ws30r sit on the far side of 50, OR the latest ws30r '
               'extremum is the same kind and deep (<= 25 / >= 75), OR ws30r sits on the far side of 50 and the ws10r trough '
               'is higher than the previous ws10r trough (peak: lower than the previous peak)', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max, known at the cross back over/under 50); previous = '
                    'the ws10r extremum of the same kind before it in known-row order',
      condition='one prediction per qualifying ws10r extremum (trough -> over77, peak -> under23); lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.75 on both tables and events_predicted >= 22 on 1min and >= 20 on 3min',
      yes=lambda o: yes_std(o) and all(o[w]['res']['precision'] >= 0.75 for w in ('1min', '3min')) and
      o['1min']['res']['events_predicted'] >= 22 and o['3min']['res']['events_predicted'] >= 20,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i44(d):
    a = {r['k']: r for r in i15_list(d)}
    for r in i34_list(d):
        a[r['k']] = r
    return P(a.values())


def i35_list(d):
    return higher_low(d, 'ws3r', far_side(d, 'ws3r', ['ws10r', 'ws15r', 'ws30r']))


# ---------------------------------------------------------------------------------------------------------------- 45
@idea(45, idea='idea 44 plus idea 35 on ws3r: the idea 44 ws10r extrema, plus a ws3r extremum with ws10r, ws15r, ws30r on the far '
               'side of 50 and a higher trough than the previous ws3r trough (peak: lower than the previous ws3r peak)',
      lines=['ws3r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max, known at the cross back over/under 50); previous = the '
                    'extremum of the same kind on the same line before it in known-row order',
      condition='each qualifying ws10r or ws3r extremum is its own prediction (trough -> over77, peak -> under23); lasts until '
                'the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.75 on both tables and events_predicted > idea 44 (24 / 21) on both tables',
      yes=lambda o: yes_std(o) and all(o[w]['res']['precision'] >= 0.75 for w in ('1min', '3min')) and
      o['1min']['res']['events_predicted'] > 24 and o['3min']['res']['events_predicted'] > 21,
      base=base_of('ws3r', 'ws10r'))
def i45(d):
    a = {('ws10r', r['k']): r for r in i15_list(d) + i34_list(d)}
    for r in i35_list(d):
        a[('ws3r', r['k'])] = r
    return P(a.values())


# ---------------------------------------------------------------------------------------------------------------- 46
@idea(46, idea='idea 35 on ws5r: a ws5r extremum with ws10r, ws15r, ws30r on the far side of 50 and a higher trough than the '
               'previous ws5r trough (peak: lower than the previous ws5r peak)', lines=['ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws5r (2 h lookback min/max, known at the cross back over/under 50); previous = the ws5r '
                    'extremum of the same kind before it in known-row order',
      condition='ws5r trough known at k, ws10r/ws15r/ws30r all >= 50 at k, value > previous ws5r trough value -> over77; '
                'peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 7 (0.618 / 0.679, the same without the higher trough) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.618 and o['3min']['res']['precision'] > 0.679,
      base=lambda d: h5.to_preds(ex(d, 'ws5r')))
def i46(d):
    return P(higher_low(d, 'ws5r', far_side(d, 'ws5r', ['ws10r', 'ws15r', 'ws30r'])))


# ---------------------------------------------------------------------------------------------------------------- 47
@idea(47, idea='ws15r\'s position alone as the filter: a ws10r extremum with ws15r on the far side of 50 at the known row (idea 2 '
               'used ws30r, idea 6 both)', lines=['ws10r', 'ws15r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k and ws15r[k] >= 50 -> over77; ws10r peak and ws15r[k] <= 50 -> under23; lasts until '
                'the next ws60r-to-oob',
      yes_if=STD_YES, yes=yes_std,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i47(d):
    return P(far_side(d, 'ws10r', ['ws15r']))


def stack_complete(d, trig, filt, thr=50.0):
    """for each extremum r of `trig`: the first row t >= r.k, while r is still the latest `trig` extremum, at which every
    `filt` line sits on the far side of thr (trough: >= thr, peak: <= 100 - thr). Returns copies of r with k = t."""
    exs = ex(d, trig)
    n = len(d['ws60r'])
    out = []
    for i, r in enumerate(exs):
        end = exs[i + 1]['k'] if i + 1 < len(exs) else n
        for t in range(r['k'], end):
            if all(far(d, f, t, r['kind'], thr) for f in filt):
                q = dict(r); q['k'] = t; out.append(q); break
    return out


# ---------------------------------------------------------------------------------------------------------------- 48
@idea(48, idea='idea 6 read as a state: the prediction is made at the first row, from a ws10r extremum\'s known row until the next '
               'ws10r extremum is known, at which ws15r AND ws30r both sit on the far side of 50 (idea 6 checked only the known '
               'row itself)', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='after a ws10r trough is known at k, the first row t >= k (before the next ws10r extremum is known) with '
                'ws15r[t] >= 50 and ws30r[t] >= 50 -> over77 at t; peaks mirrored (<= 50) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted > idea 6 (16 / 13) on both tables and precision >= 0.75 on both',
      yes=lambda o: yes_std(o) and o['1min']['res']['events_predicted'] > 16 and o['3min']['res']['events_predicted'] > 13
      and all(o[w]['res']['precision'] >= 0.75 for w in ('1min', '3min')),
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i48(d):
    return P(stack_complete(d, 'ws10r', ['ws15r', 'ws30r']))


# ---------------------------------------------------------------------------------------------------------------- 49
@idea(49, idea='idea 6 with the filter lines further from 50: a ws10r extremum with ws15r AND ws30r >= 60 at the known row '
               '(peak: both <= 40)', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50)',
      condition='ws10r trough known at k with ws15r[k] >= 60 and ws30r[k] >= 60 -> over77; ws10r peak with both <= 40 -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 6 (0.811 / 0.741) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.811 and o['3min']['res']['precision'] > 0.741,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i49(d):
    return P(far_side(d, 'ws10r', ['ws15r', 'ws30r'], thr=60.0))


def prev_opp(d, line):
    """per extremum of `line`: the latest extremum of the OTHER kind known before it (dict or None)"""
    last, out = {}, {}
    for r in ex(d, line):
        other = 'peak' if r['kind'] == 'trough' else 'trough'
        out[(r['k'], r['kind'])] = last.get(other)
        last[r['kind']] = r
    return out


# ---------------------------------------------------------------------------------------------------------------- 50
@idea(50, idea='the depth of the trigger\'s last opposite extremum: a ws10r trough with ws30r on the far side of 50 (idea 2) whose '
               'preceding ws10r peak was high (>= 75); a ws10r peak whose preceding ws10r trough was low (<= 25)',
      lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r (2 h lookback min/max, known at the cross back over/under 50); preceding = the latest '
                    'ws10r extremum of the other kind known before this one',
      condition='ws10r trough known at k, ws30r[k] >= 50, the preceding ws10r peak value >= 75 -> over77; ws10r peak, '
                'ws30r[k] <= 50, the preceding ws10r trough value <= 25 -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision > idea 2 (0.723 / 0.685) on both tables',
      yes=lambda o: yes_std(o) and o['1min']['res']['precision'] > 0.723 and o['3min']['res']['precision'] > 0.685,
      base=lambda d: h5.to_preds(ex(d, 'ws10r')))
def i50(d):
    po = prev_opp(d, 'ws10r')
    out = []
    for r in far_side(d, 'ws10r', ['ws30r']):
        q = po[(r['k'], r['kind'])]
        if q is not None and deep(q, 25):
            out.append(r)
    return P(out)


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
        e[w]['days_held'] = out[w]['res']['days_held']
    e['result'] = res
    e['script'] = SCRIPT
    json.dump(e, open(pend, 'w'))
    print('#%d result=%s' % (n, res))


if __name__ == '__main__':
    main()
