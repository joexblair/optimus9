"""chat round 2 (agent02): detail for the vote set and the two new unions, on the round-1 scorer.
  - per-event earliest-correct lead (1min / 3min, minutes), 'w' = wrong calls in that gap
  - base at ws60r level (my h2.level_base convention: per kind, then D.base_at_level per level, weighted by the idea's
    own predictions of each kind); days held = days where the day's precision > the day's base, or is 1.0
  - repeat calls: calls of the same kind as the last ws60r-to-oob (the only calls the event order cannot make)
  - the in-sample ablations of NEW1 (= C52 + C41c, my round-2 NEW1) and U53c (= C53 + C41c, tested, not proposed)
run: python3 detail2.py"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, HERE)
import score_all as S  # noqa: E402
import score2 as S2  # noqa: E402
import data as D  # noqa: E402

S2.UNIONS.update({
    'U53c': ['C53', 'C41c'], 'NEW1': ['C52', 'C41c'],
    'N1_noI': ['C11', 'C41c'], 'N1_core': ['C53', 'C41core'], 'N1_none': ['C11', 'C41core'],
    'N2_nojump': ['C52nj', 'C41c'], 'N2_core': ['C52', 'C41core'], 'N2_none': ['C52nj', 'C41core'],
})
BASE = {'U53c': ['B_C53', 'B_C41'], 'NEW1': ['B_C52', 'B_C41']}
DAYS = S.DAYS


def rows(k, P):
    d = S.load(k)
    return sorted({(d['row'][t], kd) for t, kd in P if d['in_window'][d['row'][t]]})


def ok_of(k, R):
    d = S.load(k)
    out = []
    for T, kd in R:
        j = int(np.searchsorted(d['evi'], T, side='right'))
        if j < len(d['evi']):
            out.append((T, kd, d['evk'][j] == kd))
    return out


def level_base(k, idea, base, day=None):
    d = S.load(k)
    tot, n = 0.0, 0
    for kind in ('over77', 'under23'):
        br = [(T, o) for T, kd, o in base if kd == kind and (day is None or str(d['date'][T]) == day)]
        ir = [T for T, kd, o in idea if kd == kind and (day is None or str(d['date'][T]) == day)]
        if not ir:
            continue
        if not br:
            return None
        r, _ = D.base_at_level(d, [t for t, _ in br], [o for _, o in br], ir)
        tot += r * len(ir); n += len(ir)
    return tot / n if n else None


def base_block(cid):
    out = {}
    for k in ('1min', '3min'):
        B = set()
        for b in BASE[cid]:
            B |= {tuple(x) for x in json.load(open('preds/%s.json' % b))[k]}
        base = ok_of(k, rows(k, B))
        idea = ok_of(k, rows(k, S2.preds(cid)[k]))
        held = 0
        pday = {}
        for dd in DAYS:
            dl = [x for x in idea if str(S.load(k)['date'][x[0]]) == dd]
            c, p = sum(x[2] for x in dl), len(dl)
            pday[dd] = (c, p)
            if p and (c == p or c / p > (level_base(k, idea, base, dd) or 1)):
                held += 1
        out[k] = {'base': round(level_base(k, idea, base), 4), 'base_n': '%d/%d' % (sum(x[2] for x in base), len(base)),
                  'held': held, 'per_day': pday}
    return out


def repeat(k, P):
    d = S.load(k)
    rep, ok = 0, 0
    for T, kd, o in ok_of(k, rows(k, P)):
        j = int(np.searchsorted(d['evi'], T, side='right'))
        if j and d['evk'][j - 1] == kd:
            rep += 1; ok += o
    return '%d/%d' % (ok, rep)


if __name__ == '__main__':
    SET = ['U53c', 'C54', 'C53', 'C51', 'NEW1', 'C55', 'C52', 'C47', 'C56', 'C12', 'C14']
    R = {c: {k: S.score(k, S2.preds(c)[k]) for k in ('1min', '3min')} for c in SET}
    print('\n## per-event earliest-correct lead, 1min / 3min (w = wrong calls in that gap)\n')
    print('| # | event | gap | ' + ' | '.join(SET) + ' |')
    print('|---|---|---|' + '---|' * len(SET))
    d1, d3 = S.load('1min'), S.load('3min')
    for j in range(17):
        cells = []
        for c in SET:
            v = []
            for k, dd in (('1min', d1), ('3min', d3)):
                L = R[c][k]['lead_by_event'][j]
                wr = sum(1 for T, kd, o in ok_of(k, rows(k, S2.preds(c)[k])) if not o and
                         int(np.searchsorted(dd['evi'], T, side='right')) == j)
                v.append(('%d' % L if L is not None else '-') + ('(%dw)' % wr if wr else ''))
            cells.append(' / '.join(v))
        print('| %d | %s %s | %d / %d | %s |' % (j, d1['ev'][j]['ts_utc'], d1['evk'][j], d1['gap'][j], d3['gap'][j],
                                                 ' | '.join(cells)))
    print('\n## summary\n')
    print('| id | C/P 1min | C/P 3min | events | median lead | lead17 1min / 3min | gaps w/ wrong | repeat calls right/all 1min ; 3min |')
    print('|---|---|---|---|---|---|---|---|')
    for c in SET:
        a, b = R[c]['1min'], R[c]['3min']
        print('| %s | %d/%d | %d/%d | %d / %d | %s / %s | %s / %s | %d / %d | %s ; %s |' % (
            c, a['C'], a['P'], b['C'], b['P'], a['ev'], b['ev'], a['lead'], b['lead'], a['lead17'], b['lead17'],
            a['gap_wrong'], b['gap_wrong'], repeat('1min', S2.preds(c)['1min']), repeat('3min', S2.preds(c)['3min'])))
    print('\n## base at level, days held, per day (new candidates)\n')
    for c in ('U53c', 'NEW1'):
        bb = base_block(c)
        for k in ('1min', '3min'):
            x = bb[k]
            print('| %s | %s | base %.4f (base rows right %s) | held %d/7 | %s |' % (
                c, k, x['base'], x['base_n'], x['held'], ' | '.join('%d/%d' % x['per_day'][dd] for dd in DAYS)))
    print('\n## in-sample ablations\n')
    print('| id | members | C/P 1min | C/P 3min | events | lead17 1min / 3min | gaps w/ wrong |')
    print('|---|---|---|---|---|---|---|')
    for c in ('U53c', 'N1_noI', 'N1_core', 'N1_none', 'NEW1', 'N2_nojump', 'N2_core', 'N2_none', 'C41c', 'C41core', 'C52nj'):
        p = S2.preds(c)
        a, b = S.score('1min', p['1min']), S.score('3min', p['3min'])
        print('| %s | %s | %d/%d | %d/%d | %d / %d | %s / %s | %d / %d |' % (
            c, ' + '.join(S2.UNIONS.get(c, [c])), a['C'], a['P'], b['C'], b['P'], a['ev'], b['ev'], a['lead17'],
            b['lead17'], a['gap_wrong'], b['gap_wrong']))
