"""round 5 (agent10): settle the three slot splits of round 4 with one test, and re-check the turn parts.

python3 -B r5/r5_tests.py       -> r5/tests_r5.md

The round-4 splits (each pair has the same line set):
  slot all six            : C80 (= C54 + turn on ws3r ws5r ws10r ws15r ws30r)  against C78 (= C54 + turn on ws3r ws5r ws10r)
  slot ws3r ws60r         : C81 (= C56 + turn on ws3r)                         against C56
  slot ws3r ws15r ws30r ws60r : C82 (= C12 + turn on ws3r ws15r ws30r)          against C89 (= C12 + turn on ws3r) and C12
The members C1, C16, C41c, C48c4 (C56), C12 are the fresh dumps in agent10/xc (built this round from their authors'
builders). The turn part is my h10y.ex_rows(lines, rule='turn', dp) filtered by h10x.beyond, built here at each dp.

yes_if (set before the run), for each pair A (the larger) against B, at EVERY dp in 5, 7.5, 10, 12.5, 15, 20, on BOTH
tables: A's (row, kind) set holds all of B's; A has no wrong call that B does not have; A has 17 / 17 events; and A's
earliest-correct lead is shorter than B's on 0 events.
Test SUB: every turn part used is a subset of the five-line turn part T5 (so one cut test of T5 covers them).
Test CUT: T5 built on the table cut at row c gives the same calls at rows <= c as T5 on the full table (12 cuts per table).
"""
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
MY = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10'
sys.path.insert(0, MY)
import xc_dump  # noqa: E402,F401  (write guard)
import h10 as H  # noqa: E402
import h10x as X  # noqa: E402
import h10y as Y  # noqa: E402
import xc_score as S  # noqa: E402

DPS = (5.0, 7.5, 10.0, 12.5, 15.0, 20.0)
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
TURN = {'T5': L5, 'T52': ('ws3r', 'ws5r', 'ws10r'), 'T3': ('ws3r',), 'T3_15_30': ('ws3r', 'ws15r', 'ws30r'),
        'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r')}
# candidate: (dumped members, turn part or None)
CAND = {'C80': (['C1', 'C16', 'C41c'], 'T5'), 'C78': (['C1', 'C16', 'C41c'], 'T52'),
        'C81': (['C48c4'], 'T3'), 'C56': (['C48c4'], None),
        'C82': (['C12'], 'T3_15_30'), 'C89': (['C12'], 'T3'), 'C12': (['C12'], None),
        'C79': (['A01NEW2', 'C41c'], 'T4'), 'C47': (['C47'], None)}
PAIRS = [('C80', 'C78'), ('C81', 'C56'), ('C82', 'C89'), ('C89', 'C12'), ('C82', 'C12')]


def turn(d, lines, dp=10.0):
    i, k, r, v, l = Y.ex_rows(d, lines, rule='turn', dp=dp)
    m = X.beyond(d, i, k)
    return set(zip(i[m].tolist(), k[m].tolist()))


def dump(cid, w):
    z = json.load(open(MY + '/xc/%s.json' % cid))[w]
    return {(r, H.OVER if q == 'over77' else H.UNDER) for r, q in zip(z['rows'], z['kinds'])}


def build(d, w, cid, dp):
    mem, t = CAND[cid]
    P = set()
    for m in mem:
        P |= dump(m, w)
    if t:
        P |= turn(d, TURN[t], dp)
    return P


def sc(d, P):
    P = sorted(P)
    return S.score_one(d, [p[0] for p in P], ['over77' if p[1] == H.OVER else 'under23' for p in P])


def wrong_set(d, P):
    """(row, kind) pairs inside the window whose next ws60r-to-oob is the other kind."""
    out = set()
    for r, k in P:
        if not d['in_window'][r]:
            continue
        t = d['nxt'][r]
        if t >= 0 and t < len(d['ev_i']) and d['ev_k'][t] != k:
            out.add((r, k))
    return out


def main():
    D = {w: H.load(w) for w in ('1min', '3min')}
    out = ['## Test D: the larger id against the smaller, same line set, at every dp\n',
           '| A vs B | dp | A holds all of B, 1m / 3m | wrong calls A / B, 1m ; 3m | A events 1m / 3m | '
           'events A longer / equal / shorter, 1m ; 3m | lead17 A, 1m / 3m | lead17 B, 1m / 3m |',
           '|---|---|---|---|---|---|---|---|']
    verdict = {}
    for a, b in PAIRS:
        ok_all = True
        for dp in DPS:
            cells = {}
            for w in D:
                d = D[w]
                A, B = build(d, w, a, dp), build(d, w, b, dp)
                RA, RB = sc(d, A), sc(d, B)
                wa, wb = wrong_set(d, A), wrong_set(d, B)
                ea, eb = np.array(RA['early']), np.array(RB['early'])
                cells[w] = dict(sup=A >= B, wa=len(wa), wb=len(wb), extra_wrong=len(wa - wb), ev=RA['evp'],
                                lo=int((ea > eb).sum()), eq=int((ea == eb).sum()), sh=int((ea < eb).sum()),
                                la=RA['lead17_mean'], lb=RB['lead17_mean'])
                ok_all &= cells[w]['sup'] and cells[w]['extra_wrong'] == 0 and RA['evp'] == 17 and cells[w]['sh'] == 0
            c1, c3 = cells['1min'], cells['3min']
            out.append('| %s vs %s | %g | %s / %s | %d / %d ; %d / %d | %d / %d | %d / %d / %d ; %d / %d / %d | '
                       '%.1f / %.1f | %.1f / %.1f |' % (
                           a, b, dp, 'yes' if c1['sup'] else 'no', 'yes' if c3['sup'] else 'no', c1['wa'], c1['wb'],
                           c3['wa'], c3['wb'], c1['ev'], c3['ev'], c1['lo'], c1['eq'], c1['sh'], c3['lo'], c3['eq'],
                           c3['sh'], c1['la'], c3['la'], c1['lb'], c3['lb']))
        verdict[(a, b)] = ok_all
    out.append('\n| A vs B | yes_if (all 6 dp, both tables) |')
    out.append('|---|---|')
    for (a, b), v in verdict.items():
        out.append('| %s vs %s | %s |' % (a, b, 'yes' if v else 'no'))

    out.append('\n## Test SUB: each turn part inside the five-line turn part T5 (dp 10)\n')
    out.append('| part | 1min rows in T5 | 3min rows in T5 |')
    out.append('|---|---|---|')
    for t in ('T52', 'T4', 'T3', 'T3_15_30'):
        c = []
        for w in D:
            p, f = turn(D[w], TURN[t]), turn(D[w], L5)
            c.append('%d of %d' % (len(p & f), len(p)))
        out.append('| %s | %s | %s |' % (t, c[0], c[1]))

    out.append('\n## Test CUT: T5 on the cut table against the full table, calls at rows <= c (dp 10)\n')
    out.append('| table | cuts | cuts with identical calls | calls compared (sum) |')
    out.append('|---|---|---|---|')
    for w in D:
        d = D[w]
        n = len(d['ws60r'])
        full = turn(d, L5)
        w0 = int(np.flatnonzero(d['in_window'])[0])
        cuts = [w0 + (n - w0) * j // 13 for j in range(1, 13)]
        same = tot = 0
        for c in cuts:
            d2 = {k: (v[:c + 1] if isinstance(v, np.ndarray) and len(v) == n else v) for k, v in d.items()}
            a = {p for p in full if p[0] <= c}
            same += a == turn(d2, L5)
            tot += len(a)
        out.append('| %s | %d | %d | %d |' % (w, len(cuts), same, tot))

    out.append('\n## Per day, C/P, dp 10 (the five I vote, and the ids they replace)\n')
    days = ['09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04']
    out.append('| id | table | ' + ' | '.join(days) + ' | base at level (common) | days held |')
    out.append('|---|---|' + '---|' * len(days) + '---|---|')
    for cid in ('C80', 'C79', 'C47', 'C81', 'C82', 'C78', 'C56', 'C89', 'C12'):
        for w in D:
            R = sc(D[w], build(D[w], w, cid, 10.0))
            pd = R['per_day']
            cells = []
            for dd in days:
                v = pd.get(dd)
                cells.append('%d/%d' % (v[0], v[1]) if v else '-')
            out.append('| %s | %s | %s | %.3f | %d / 7 |' % (cid, w, ' | '.join(cells), R['base_common'], R['held']))
    txt = '\n'.join(out)
    print(txt)
    open(MY + '/r5/tests_r5.md', 'w').write(txt + '\n')


if __name__ == '__main__':
    main()
