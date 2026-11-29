"""agent05 ideas, sitting 3 (ledger entries 51-75), on the HIS 1129 rules: 50-crossed events (17 per table) and the base
rate at ws60r's level (see h5n.py). `python3 ideas3.py N` runs idea N on both tables and writes pending_N.json;
`python3 ideas3.py N --learned "..."` appends that pending entry to ledger.jsonl.
Every idea's yes_if text and its yes() check are written here BEFORE the idea is run.
Extra field per table: first_in_gap = [correct, gaps]: of the gaps between two events that hold at least one of the
idea's predictions, how often the FIRST prediction in the gap names the event that closes it."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5  # noqa: E402
import h5n  # noqa: E402
import ideas as I0  # noqa: E402
import ideas2 as I2  # noqa: E402

SCRIPT = 'agent05/ideas3.py'
IDEAS = {}
ex, far_side, last_ext, last_deep, union = I0.ex, I0.far_side, I0.last_ext, I0.last_deep, I0.union
same, deep, latest, far, P, base_of = I2.same, I2.deep, I2.latest, I2.far, I2.P, I2.base_of
nth_since, mean_depth, higher_low = I2.nth_since, I2.mean_depth, I2.higher_low
yes_std, STD_YES = h5n.yes_std, h5n.STD_YES


def idea(n, **kw):
    def deco(fn):
        kw['preds'] = fn
        IDEAS[n] = kw
        return fn
    return deco


def B(*lines):
    return lambda d: h5.to_preds(union(d, list(lines)))


def first_in_gap(d, preds):
    nxt, ev, w0 = d['nxt'], d['ev'], d['w0']
    first = {}
    for k, kind in sorted(preds):
        if k < w0 or nxt[k] < 0:
            continue
        j = nxt[k]
        if j not in first:
            first[j] = ev[j][1] == kind
    return [int(sum(first.values())), len(first)]


def evdiag(d, r):
    """one token per event: kind + mm-dd HH:MM + lead (or -)"""
    out = []
    for j, (i, kind) in enumerate(d['ev']):
        L = r['leads'].get(j)
        out.append('%s%s:%s' % (kind[0], d['ts_utc'][i][5:16].replace(' ', '_'), '-' if L is None else int(L)))
    return ' '.join(out)


def ref_rerun(n):
    for l in open(os.path.join(h5.HERE, 'rerun_s3.jsonl')):
        e = json.loads(l)
        if e['n'] == n:
            return e
    return None


def ok_vs(o, w, key, val):
    v = o[w]['res'][key]
    return v is not None and v >= val


# ===================================================================================================== helpers (s3)
def i10_list(d, thr=25.0, trig='ws10r', line='ws30r'):
    return last_deep(d, ex(d, trig), [line], thr)


def i39_list(d, thr=30.0, trig='ws10r'):
    return mean_depth(d, ex(d, trig), ['ws15r', 'ws30r'], thr)


# ---------------------------------------------------------------------------------------------------------------- 51
@idea(51, idea='idea 10 on the 50-crossed events with a looser depth: a ws10r extremum when the latest ws30r extremum is '
               'the same kind and trough <= 30 / peak >= 70', lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r: the min (trough) / max (peak) of the line over the 2 h lookback ending at '
                    'the row where the line crosses back over 50 after a cross under 50 (peak: back under 50 after a cross '
                    'over 50); known at that cross-back row; one per stretch, deduped by row',
      condition='ws10r trough known at k and the latest ws30r extremum known at or before k is a trough <= 30 -> over77; '
                'ws10r peak and the latest ws30r extremum a peak >= 70 -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted >= 13 on both tables (idea 10 re-run on these rules: 11 / 11)',
      yes=lambda o: yes_std(o) and all(o[w]['res']['events_predicted'] >= 13 for w in ('1min', '3min')),
      base=B('ws10r'))
def i51(d):
    return P(i10_list(d, 30.0))


# ---------------------------------------------------------------------------------------------------------------- 52
@idea(52, idea='idea 51\'s filter with four trigger lines pooled: a ws3r, ws5r, ws10r or ws15r extremum when the latest ws30r '
               'extremum is the same kind and trough <= 30 / peak >= 70', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k and the latest ws30r extremum known at or before k is a '
                'trough <= 30 -> over77; peaks mirrored (>= 70) -> under23; each is its own prediction; lasts until the '
                'next ws60r-to-oob',
      yes_if=STD_YES + '; and events_predicted >= 15 and median_lead_min > idea 51 (286 / 285) on both tables',
      yes=lambda o: yes_std(o) and all(o[w]['res']['events_predicted'] >= 15 for w in ('1min', '3min')) and
      o['1min']['res']['median_lead_min'] > 286 and o['3min']['res']['median_lead_min'] > 285,
      base=B('ws3r', 'ws5r', 'ws10r', 'ws15r'))
def i52(d):
    out = []
    for t in ('ws3r', 'ws5r', 'ws10r', 'ws15r'):
        out += i10_list(d, 30.0, trig=t)
    return P(out)


def unswung(d, r, line='ws30r', lvl=70.0):
    """True when `line`'s latest extremum q (known at or before r's known row k) is the same kind as r and `line` has not
    reached lvl (trough) / 100 - lvl (peak) on any row in [q.k, k]"""
    q, _ = latest(d, line, r['k'])
    if not same(r, q):
        return False
    seg = d[line][q['k']:r['k'] + 1]
    return seg.max() < lvl if r['kind'] == 'trough' else seg.min() > 100 - lvl


POOL4 = ('ws3r', 'ws5r', 'ws10r', 'ws15r')


# ---------------------------------------------------------------------------------------------------------------- 53
@idea(53, idea='idea 52 while ws30r has not swung to the other side: keep a trigger extremum only when ws30r has stayed under '
               '70 (trough) / over 30 (peak) on every row since its latest extremum became known',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 30; and max(ws30r over rows q.k .. k) < 70 -> over77; peaks mirrored (q >= 70, min(ws30r) > 30) '
                '-> under23; each is its own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= idea 52 + 0.05 (0.820 / 0.801) and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.820) and ok_vs(o, '3min', 'precision', 0.801) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')),
      base=B(*POOL4))
def i53(d):
    out = []
    for t in POOL4:
        out += [r for r in i10_list(d, 30.0, trig=t) if unswung(d, r)]
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 54
@idea(54, idea='idea 53 with the swing level at the ws60r-to-oob fence: keep a trigger extremum only when ws30r has stayed '
               'under 77 (trough) / over 23 (peak) since its latest extremum became known',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 30; and max(ws30r over rows q.k .. k) < 77 -> over77; peaks mirrored (q >= 70, min(ws30r) > 23) '
                '-> under23; each is its own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B(*POOL4))
def i54(d):
    out = []
    for t in POOL4:
        out += [r for r in i10_list(d, 30.0, trig=t) if unswung(d, r, lvl=77.0)]
    return P(out)


def age_ok(d, r, line='ws30r', max_min=120.0):
    """True when `line`'s latest extremum q (known at or before r's known row k) is the same kind as r and was known at
    most max_min minutes before k"""
    q, _ = latest(d, line, r['k'])
    return same(r, q) and (r['k'] - q['k']) * d['step'] <= max_min


# ---------------------------------------------------------------------------------------------------------------- 55
@idea(55, idea='x-axis distance (his note): idea 52 when the ws30r extremum became known at most 120 min (the brief\'s 2 h '
               'lookback) before the trigger extremum became known', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 30 and (k - q.k) <= 120 min -> over77; peaks mirrored (q >= 70) -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B(*POOL4))
def i55(d):
    out = []
    for t in POOL4:
        out += [r for r in i10_list(d, 30.0, trig=t) if age_ok(d, r)]
    return P(out)


def same_age(d, trig, max_min=120.0, line='ws30r'):
    """trigger extrema whose `line` latest extremum is the same kind (any depth) and known at most max_min before"""
    return [r for r in ex(d, trig) if age_ok(d, r, line, max_min)]


# ---------------------------------------------------------------------------------------------------------------- 56
@idea(56, idea='idea 55 without the depth: the latest ws30r extremum is the same kind at ANY depth and was known at most '
               '120 min before the trigger extremum (ws3r, ws5r, ws10r or ws15r)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough (any value) and (k - q.k) <= 120 min -> over77; peaks mirrored -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 15 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 15 for w in ('1min', '3min')),
      base=B(*POOL4))
def i56(d):
    out = []
    for t in POOL4:
        out += same_age(d, t)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 57
@idea(57, idea='idea 55 with a looser ws30r depth: trough <= 35 / peak >= 65, known at most 120 min before the trigger',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 35 and (k - q.k) <= 120 min -> over77; peaks mirrored (q >= 65) -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 15 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 15 for w in ('1min', '3min')),
      base=B(*POOL4))
def i57(d):
    out = []
    for t in POOL4:
        out += [r for r in i10_list(d, 35.0, trig=t) if age_ok(d, r)]
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 58
@idea(58, idea='the ws30r extremum alone, made at its own known row: a ws30r trough <= 30 predicts over77, a ws30r peak >= 70 '
               'predicts under23 (no trigger line): is the trigger needed on the 50-crossed events?', lines=['ws30r'],
      extremum_rule='close50 on ws30r (2 h lookback min/max ending at the cross back over / under 50, known at that row; '
                    'one per stretch, deduped by row)',
      condition='ws30r trough known at k with value <= 30 -> over77; ws30r peak >= 70 -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85),
      base=B('ws30r'))
def i58(d):
    return P([r for r in ex(d, 'ws30r') if deep(r, 30.0)])


_SEAM = {}


def seam_rows(d, tf):
    key = (d['which'], tf)
    if key not in _SEAM:
        _SEAM[key] = (h5n.D.seam_in_row(d, tf), h5n.D.minutes_since_seam(d, tf))
    return _SEAM[key]


def post_seam(d, line, tf, k, upto=10.0):
    """HIS 1129 seam jump: s = the first row >= k that holds a seam of `tf` (k itself when k holds one); e = the last row
    of that seam bar whose read is <= `upto` minutes after the seam. Returns (s, e, line[e] - line[s]) or None."""
    sr, ms = seam_rows(d, tf)
    n = len(sr)
    s_ = k
    while s_ < n and not sr[s_]:
        s_ += 1
    if s_ >= n:
        return None
    e = s_
    while e + 1 < n and not sr[e + 1] and ms[e + 1] <= upto:
        e += 1
    return s_, e, float(d[line][e] - d[line][s_])


def intent_ok(d, r, line, tf, upto=10.0):
    """the post-seam direction agrees with r's extremum: up after a trough, down after a peak. Returns the known row
    (the end row e) or None."""
    ps = post_seam(d, line, tf, r['k'], upto)
    if ps is None:
        return None
    s_, e, dv = ps
    if (r['kind'] == 'trough' and dv > 0) or (r['kind'] == 'peak' and dv < 0):
        return e
    return None


def at(r, k):
    q = dict(r); q['k'] = int(k)
    return q


# ---------------------------------------------------------------------------------------------------------------- 59
@idea(59, idea='HIS seam jump on idea 58: a ws30r trough <= 30 / peak >= 70 predicts only when ws30r\'s direction over the '
               'first 10 min after its next ws30 seam (at or after the known row) agrees: up after a trough, down after a '
               'peak', lines=['ws30r'],
      extremum_rule='close50 on ws30r (2 h lookback min/max ending at the cross back over / under 50, known at that row; '
                    'one per stretch, deduped by row)',
      condition='ws30r trough <= 30 known at k; s = the first row >= k holding a ws30 seam (D.seam_in_row(d, 30)); e = the '
                'last row of that seam bar read <= 10 min after the seam (the row labelled hh:09 / hh:39 on both tables); '
                'ws30r[e] > ws30r[s] -> over77 made at row e; peaks >= 70 mirrored (ws30r[e] < ws30r[s]) -> under23; lasts '
                'until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B('ws30r'))
def i59(d):
    out = []
    for r in ex(d, 'ws30r'):
        if deep(r, 30.0):
            e = intent_ok(d, r, 'ws30r', 30)
            if e is not None:
                out.append(at(r, e))
    return P(out)


def post_seam_510(d, line, tf, k):
    """the literal reading of HIS "the 5-10 minutes after a seam": s = the first row >= k holding a seam of `tf`; a = the
    first row of that seam bar read >= 5 min after the seam, e = the last row read <= 10 min after it. Returns
    (a, e, line[e] - line[a]) or None."""
    sr, ms = seam_rows(d, tf)
    n = len(sr)
    s_ = k
    while s_ < n and not sr[s_]:
        s_ += 1
    if s_ >= n:
        return None
    a = s_
    while a < n and ms[a] < 5.0:
        a += 1
    e = a
    while e + 1 < n and not sr[e + 1] and ms[e + 1] <= 10.0:
        e += 1
    if a >= n or ms[a] > 10.0 or (a > s_ and sr[a]):
        return None
    return a, e, float(d[line][e] - d[line][a])


# ---------------------------------------------------------------------------------------------------------------- 60
@idea(60, idea='idea 59 on the literal reading of HIS "the 5-10 minutes after a seam": ws30r\'s direction from the row read '
               '5 min after its next ws30 seam to the row read 10 min after it must agree with the deep ws30r extremum',
      lines=['ws30r'],
      extremum_rule='close50 on ws30r (2 h lookback min/max ending at the cross back over / under 50, known at that row; '
                    'one per stretch, deduped by row)',
      condition='ws30r trough <= 30 known at k; s = the first row >= k holding a ws30 seam; a = the first row of that bar '
                'read >= 5 min after the seam (1min: hh:05, 3min: hh:06), e = the last row read <= 10 min after (hh:09 on '
                'both); ws30r[e] > ws30r[a] -> over77 made at row e; peaks >= 70 mirrored (ws30r[e] < ws30r[a]) -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B('ws30r'))
def i60(d):
    out = []
    for r in ex(d, 'ws30r'):
        if deep(r, 30.0):
            ps = post_seam_510(d, 'ws30r', 30, r['k'])
            if ps and ((r['kind'] == 'trough' and ps[2] > 0) or (r['kind'] == 'peak' and ps[2] < 0)):
                out.append(at(r, ps[1]))
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 61
@idea(61, idea='idea 55 on one trigger line: a ws10r extremum when the latest ws30r extremum is the same kind, trough <= 30 / '
               'peak >= 70, and was known at most 120 min before the ws10r extremum (idea 51 plus the x-axis distance)',
      lines=['ws10r', 'ws30r'],
      extremum_rule='close50 on ws10r and ws30r (2 h lookback min/max ending at the cross back over / under 50, known at '
                    'that row; one per stretch, deduped by row)',
      condition='ws10r trough known at k; the latest ws30r extremum q known at or before k is a trough <= 30 and '
                '(k - q.k) <= 120 min -> over77; peaks mirrored (q >= 70) -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.88 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.88) and ok_vs(o, '3min', 'precision', 0.88) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B('ws10r'))
def i61(d):
    return P([r for r in i10_list(d, 30.0) if age_ok(d, r)])


# ---------------------------------------------------------------------------------------------------------------- 62
@idea(62, idea='idea 55 with a shorter x-axis distance: the ws30r extremum known at most 60 min before the trigger '
               'extremum (ws3r, ws5r, ws10r or ws15r)', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 30 and (k - q.k) <= 60 min -> over77; peaks mirrored (q >= 70) -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= idea 55 (0.901 / 0.857) and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.901) and ok_vs(o, '3min', 'precision', 0.857) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')),
      base=B(*POOL4))
def i62(d):
    out = []
    for t in POOL4:
        out += [r for r in i10_list(d, 30.0, trig=t) if age_ok(d, r, max_min=60.0)]
    return P(out)


POOL3 = ('ws3r', 'ws5r', 'ws10r')


# ---------------------------------------------------------------------------------------------------------------- 63
@idea(63, idea='idea 55 with ws15r as the higher line: a ws3r, ws5r or ws10r extremum when the latest ws15r extremum is the '
               'same kind, trough <= 30 / peak >= 70, and was known at most 120 min before',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r or ws10r known at k; the latest ws15r extremum q known at or before k is a trough '
                '<= 30 and (k - q.k) <= 120 min -> over77; peaks mirrored (q >= 70) -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')),
      base=B(*POOL3))
def i63(d):
    out = []
    for t in POOL3:
        out += [r for r in i10_list(d, 30.0, trig=t, line='ws15r') if age_ok(d, r, line='ws15r')]
    return P(out)


def i55_list(d, thr=30.0, max_min=120.0, pool=POOL4):
    out = []
    for t in pool:
        out += [r for r in i10_list(d, thr, trig=t) if age_ok(d, r, max_min=max_min)]
    return out


# ---------------------------------------------------------------------------------------------------------------- 64
@idea(64, idea='idea 55 with the x-axis distance read in both orders: also predict at the ws30r extremum\'s own known row '
               'when a same-kind trigger extremum (ws3r, ws5r, ws10r or ws15r) was known at most 120 min BEFORE it',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='(a) idea 55: a trigger trough known at k with the latest ws30r extremum a trough <= 30 known at most 120 '
                'min before k -> over77 at k; (b) a ws30r trough <= 30 known at row q.k with at least one trigger trough '
                'known in [q.k - 120 min, q.k] -> over77 at q.k; peaks mirrored (>= 70) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 14 and median_lead_min > idea 55 (330 / 330) on '
             'both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')) and
      o['1min']['res']['median_lead_min'] > 330 and o['3min']['res']['median_lead_min'] > 330,
      base=B(*POOL4, 'ws30r'))
def i64(d):
    out = list(i55_list(d))
    trig = union(d, list(POOL4))
    for q in ex(d, 'ws30r'):
        if not deep(q, 30.0):
            continue
        lo = q['k'] - int(120 / d['step'])
        if any(t['kind'] == q['kind'] and lo <= t['k'] <= q['k'] for t in trig):
            out.append(q)
    return P(out)


def last_post_seam(d, line, tf, k, upto=10.0):
    """the latest seam of `tf` whose first `upto` minutes have closed at or before row k: returns line[e] - line[s] for
    s = that seam row and e = its last row read <= upto min after the seam; None if none"""
    sr, ms = seam_rows(d, tf)
    t = k
    while t >= 0:
        if sr[t]:
            ps = post_seam(d, line, tf, t, upto)
            if ps is not None and ps[1] <= k and (ps[1] < len(ms) - 1 and (sr[ps[1] + 1] or ms[ps[1] + 1] > upto)):
                return ps[2]
        t -= 1
    return None


# ---------------------------------------------------------------------------------------------------------------- 65
@idea(65, idea='HIS seam jump on idea 55: keep a trigger extremum only when ws30r\'s direction over the first 10 min after its '
               'latest ws30 seam (closed at or before the known row) agrees: up for a trough, down for a peak',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='idea 55 (trigger trough at k, latest ws30r extremum a trough <= 30 known at most 120 min before k) AND '
                'ws30r[e] - ws30r[s] > 0, where s = the latest ws30 seam row whose first 10 min have closed at or before k '
                'and e = its row read <= 10 min after the seam (hh:09 / hh:39) -> over77; peaks mirrored (< 0) -> '
                'under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.92 / 0.88 (idea 55 + 0.02) and events_predicted >= 13 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.92) and ok_vs(o, '3min', 'precision', 0.88) and
      all(o[w]['res']['events_predicted'] >= 13 for w in ('1min', '3min')),
      base=B(*POOL4))
def i65(d):
    out = []
    for r in i55_list(d):
        dv = last_post_seam(d, 'ws30r', 30, r['k'])
        if dv is not None and ((r['kind'] == 'trough' and dv > 0) or (r['kind'] == 'peak' and dv < 0)):
            out.append(r)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 66
@idea(66, idea='the deep ws30r extremum at its own known row, when at least TWO different lower lines (of ws3r, ws5r, ws10r, '
               'ws15r) made a same-kind extremum known in the 120 min before it (the lower lines lead on the x axis)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='ws30r trough <= 30 known at row q.k and troughs of at least two different lines of ws3r, ws5r, ws10r, '
                'ws15r known in [q.k - 120 min, q.k] -> over77 at q.k; peaks mirrored (>= 70) -> under23; lasts until the '
                'next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B('ws30r'))
def i66(d):
    trig = union(d, list(POOL4))
    out = []
    for q in ex(d, 'ws30r'):
        if not deep(q, 30.0):
            continue
        lo = q['k'] - int(120 / d['step'])
        ls = {t['line'] for t in trig if t['kind'] == q['kind'] and lo <= t['k'] <= q['k']}
        if len(ls) >= 2:
            out.append(q)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 67
@idea(67, idea='idea 55 with a deeper ws30r extremum: trough <= 25 / peak >= 75, known at most 120 min before the trigger '
               '(ws3r, ws5r, ws10r or ws15r)', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r, ws10r or ws15r known at k; the latest ws30r extremum q known at or before k is a '
                'trough <= 25 and (k - q.k) <= 120 min -> over77; peaks mirrored (q >= 75) -> under23; each is its own '
                'prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= idea 55 (0.901 / 0.857) and events_predicted >= 13 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.901) and ok_vs(o, '3min', 'precision', 0.857) and
      all(o[w]['res']['events_predicted'] >= 13 for w in ('1min', '3min')),
      base=B(*POOL4))
def i67(d):
    return P(i55_list(d, thr=25.0))


# ---------------------------------------------------------------------------------------------------------------- 68
@idea(68, idea='x-axis order of the extremum rows on idea 55: keep a trigger extremum only when its own row (where its 2 h '
               'min / max sits) is AFTER the ws30r extremum\'s row', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row); pos = the row the min / max sits on',
      condition='idea 55 (trigger trough known at k, latest ws30r extremum q a trough <= 30 known at most 120 min before k) '
                'AND trigger.pos > q.pos -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= idea 55 + 0.03 (0.931 / 0.887) and events_predicted >= 13 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.931) and ok_vs(o, '3min', 'precision', 0.887) and
      all(o[w]['res']['events_predicted'] >= 13 for w in ('1min', '3min')),
      base=B(*POOL4))
def i68(d):
    return P([r for r in i55_list(d) if r['pos'] > latest(d, 'ws30r', r['k'])[0]['pos']])


# ---------------------------------------------------------------------------------------------------------------- 69
@idea(69, idea='two lines\' depth with the x-axis distance (his "multiple line\'s" depth): a ws3r, ws5r or ws10r extremum when '
               'the latest ws15r and ws30r extrema are both the same kind with mean value <= 30 / >= 70, and the ws30r one was '
               'known at most 120 min before', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a trough of ws3r, ws5r or ws10r known at k; the latest ws15r and ws30r extrema known at or before k are '
                'troughs with (ws15r_val + ws30r_val) / 2 <= 30, and (k - ws30r trough known row) <= 120 min -> over77; '
                'peaks mirrored (mean >= 70) -> under23; each is its own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.88 and events_predicted >= 13 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.88) and ok_vs(o, '3min', 'precision', 0.88) and
      all(o[w]['res']['events_predicted'] >= 13 for w in ('1min', '3min')),
      base=B(*POOL3))
def i69(d):
    out = []
    for t in POOL3:
        out += [r for r in mean_depth(d, ex(d, t), ['ws15r', 'ws30r'], 30.0) if age_ok(d, r)]
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 70
@idea(70, idea='idea 55 with the trigger extremum known earlier: a trigger trough is known at the first row in its below-50 '
               'stretch where the line is 10 points over its 2 h min (rise D=10), with the same ws30r rule at that row',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='triggers (ws3r, ws5r, ws10r, ws15r): rise D=10 - inside a below-50 stretch (from the cross under 50) '
                    'the trough is known at the first row where line - min(line over the 2 h lookback) >= 10, else at the '
                    'cross back over 50; value = that 2 h min; peaks mirrored. ws30r: close50 (known at the cross back over '
                    '/ under 50). One per stretch, deduped by row',
      condition='a trigger trough known at k (rise D=10); the latest ws30r extremum q known at or before k is a trough <= 30 '
                'and (k - q.k) <= 120 min -> over77; peaks mirrored (q >= 70) -> under23; each is its own prediction; '
                'lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 14 and median_lead_min > idea 55 (330 / 330) on both '
             'tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')) and
      o['1min']['res']['median_lead_min'] > 330 and o['3min']['res']['median_lead_min'] > 330,
      base=lambda d: h5.to_preds(sorted(sum([ex(d, t, 'rise', D=10) for t in POOL4], []), key=lambda r: r['k'])))
def i70(d):
    out = []
    for t in POOL4:
        out += [r for r in last_deep(d, ex(d, t, 'rise', D=10), ['ws30r'], 30.0) if age_ok(d, r)]
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 71
@idea(71, idea='idea 55 on the two middle lines only: a ws10r or ws15r extremum when the latest ws30r extremum is the same kind, '
               'trough <= 30 / peak >= 70, known at most 120 min before', lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max ending at the cross back over / under 50, known at '
                    'that row; one per stretch, deduped by row)',
      condition='a ws10r or ws15r trough known at k; the latest ws30r extremum q known at or before k is a trough <= 30 and '
                '(k - q.k) <= 120 min -> over77; peaks mirrored (q >= 70) -> under23; each is its own prediction; lasts '
                'until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.90 and events_predicted >= 12 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.90) and ok_vs(o, '3min', 'precision', 0.90) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')),
      base=B('ws10r', 'ws15r'))
def i71(d):
    return P(i55_list(d, pool=('ws10r', 'ws15r')))


# ---------------------------------------------------------------------------------------------------------------- 72
@idea(72, idea='idea 55 with the fast lines on the trough side only: ws10r and ws15r troughs and peaks, ws3r and ws5r troughs '
               'only, under the latest same-kind ws30r extremum <= 30 / >= 70 known at most 120 min before (set after reading '
               'the idea 71 / idea 55 split: in-sample)', lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='a ws3r, ws5r, ws10r or ws15r trough known at k, the latest ws30r extremum q a trough <= 30 with (k - q.k) '
                '<= 120 min -> over77; a ws10r or ws15r peak known at k, q a peak >= 70 with (k - q.k) <= 120 min -> '
                'under23; ws3r and ws5r peaks are not used; each is its own prediction; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.93 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.93) and ok_vs(o, '3min', 'precision', 0.93) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')),
      base=B(*POOL4))
def i72(d):
    return P([r for r in i55_list(d) if r['line'] in ('ws10r', 'ws15r') or r['kind'] == 'trough'])


# ---------------------------------------------------------------------------------------------------------------- 73
@idea(73, idea='a middle line confirms the fast line, on idea 55: a ws3r or ws5r trigger counts only when the latest ws10r or '
               'ws15r extremum is also the same kind; ws10r and ws15r triggers as in idea 55 (both kinds; no kind split)',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='idea 55 (trigger trough known at k, latest ws30r extremum q a trough <= 30 known at most 120 min before k); '
                'for a ws3r or ws5r trigger also: the latest ws10r extremum or the latest ws15r extremum known at or before '
                'k is a trough -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.93 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.93) and ok_vs(o, '3min', 'precision', 0.93) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')),
      base=B(*POOL4))
def i73(d):
    out = []
    for r in i55_list(d):
        if r['line'] in ('ws10r', 'ws15r') or same(r, latest(d, 'ws10r', r['k'])[0]) or \
                same(r, latest(d, 'ws15r', r['k'])[0]):
            out.append(r)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 74
@idea(74, idea='idea 73 with both middle lines confirming: a ws3r or ws5r trigger counts only when the latest ws10r AND the '
               'latest ws15r extrema are both the same kind; ws10r and ws15r triggers as in idea 55',
      lines=['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on every line (2 h lookback min/max ending at the cross back over / under 50, known at that '
                    'row; one per stretch, deduped by row)',
      condition='idea 55 (trigger trough known at k, latest ws30r extremum q a trough <= 30 known at most 120 min before k); '
                'for a ws3r or ws5r trigger also: the latest ws10r and the latest ws15r extrema known at or before k are '
                'both troughs -> over77; peaks mirrored -> under23; lasts until the next ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.93 and events_predicted >= 14 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.93) and ok_vs(o, '3min', 'precision', 0.93) and
      all(o[w]['res']['events_predicted'] >= 14 for w in ('1min', '3min')),
      base=B(*POOL4))
def i74(d):
    out = []
    for r in i55_list(d):
        if r['line'] in ('ws10r', 'ws15r') or (same(r, latest(d, 'ws10r', r['k'])[0]) and
                                                same(r, latest(d, 'ws15r', r['k'])[0])):
            out.append(r)
    return P(out)


# ---------------------------------------------------------------------------------------------------------------- 75
@idea(75, idea='the deep ws30r extremum at its own known row, confirmed by the state of both middle lines: the latest ws10r AND '
               'the latest ws15r extrema known at that row are both the same kind (no trigger after it)',
      lines=['ws10r', 'ws15r', 'ws30r'],
      extremum_rule='close50 on ws10r, ws15r, ws30r (2 h lookback min/max ending at the cross back over / under 50, known at '
                    'that row; one per stretch, deduped by row)',
      condition='ws30r trough <= 30 known at row q.k, and the latest ws10r and the latest ws15r extrema known at or before '
                'q.k are both troughs -> over77 at q.k; peaks mirrored (>= 70) -> under23; lasts until the next '
                'ws60r-to-oob',
      yes_if=STD_YES + '; and precision >= 0.85, events_predicted >= 12 and median_lead_min > 330 on both tables',
      yes=lambda o: yes_std(o) and ok_vs(o, '1min', 'precision', 0.85) and ok_vs(o, '3min', 'precision', 0.85) and
      all(o[w]['res']['events_predicted'] >= 12 for w in ('1min', '3min')) and
      o['1min']['res']['median_lead_min'] > 330 and o['3min']['res']['median_lead_min'] > 330,
      base=B('ws30r'))
def i75(d):
    return P([q for q in ex(d, 'ws30r') if deep(q, 30.0) and same(q, latest(d, 'ws10r', q['k'])[0]) and
              same(q, latest(d, 'ws15r', q['k'])[0])])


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
    out = h5n.run('#%d' % n, I['preds'], I['base'])
    res = 'yes' if I['yes'](out) else 'no'
    e = {'n': n, 'idea': I['idea'], 'lines': I['lines'], 'extremum_rule': I['extremum_rule'],
         'condition': I['condition'], 'yes_if': I['yes_if'], 'events_rule': '50-crossed',
         'base': {w: h5n.slim_base(out[w]['base']) for w in out}}
    for w in out:
        d = h5n.load(w)
        e[w] = h5n.slim(out[w]['res'])
        e[w]['first_in_gap'] = first_in_gap(d, I['preds'](d))
        print('#%d %s first_in_gap %d/%d | %s' % (n, w, e[w]['first_in_gap'][0], e[w]['first_in_gap'][1],
                                                  evdiag(d, out[w]['res'])))
    e['result'] = res
    e['script'] = SCRIPT
    json.dump(e, open(pend, 'w'))
    print('#%d result=%s' % (n, res))


if __name__ == '__main__':
    main()
