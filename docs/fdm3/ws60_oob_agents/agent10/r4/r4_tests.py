"""round 4 (agent10): two tests on the ws3r turn-rule fence part T3 (h10y.ex_rows(('ws3r',), rule='turn') filtered by
h10x.beyond) that NEW1 = C56 + T3 and NEW2 = C12 + T3 add.

python3 -B r4/r4_tests.py

yes_if, set before the run (the same bar agent05 set for C78 / C79):
  on BOTH tables, at dp 10: the union's wrong calls are the base id's own wrong calls and no more, 17 / 17 events,
  no event with a shorter earliest-correct lead than the base id, and a higher lead17 on the lower table.
Test DP: the same union at dp 5, 7.5, 10, 12.5, 15, 20 (the knob), printed beside the base id.
Test CUT: T3 built on the table cut at row c gives the same calls at rows <= c as T3 on the full table, at 12 cuts per
  table (every 1/13 of the window).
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
import xc_score as S  # noqa: E402

DPS = (5.0, 7.5, 10.0, 12.5, 15.0, 20.0)


def t3(d, dp=10.0):
    e = H.extrema(d, 'ws3r', 'turn', dp=dp)
    i, k = e['known'].astype(int), e['kind'].astype(int)
    m = X.beyond(d, i, k)
    return set(zip(i[m].tolist(), k[m].tolist()))


def load_dump(cid, w):
    z = json.load(open(MY + '/xc/%s.json' % cid))[w]
    return {(r, H.OVER if q == 'over77' else H.UNDER) for r, q in zip(z['rows'], z['kinds'])}


def sc(d, P):
    P = sorted(P)
    return S.score_one(d, [p[0] for p in P], ['over77' if p[1] == H.OVER else 'under23' for p in P])


def main():
    out = []
    out.append('## Test DP: base id + T3 at each dp\n')
    out.append('| union | dp | 1min C/P | 3min C/P | events 1m / 3m | wrong gaps 1m / 3m | lead17 1m / 3m | events longer / shorter than base 1m ; 3m |')
    out.append('|---|---|---|---|---|---|---|---|')
    for base, name in (('C48c4', 'NEW1 = C56 + T3'), ('C12', 'NEW2 = C12 + T3')):
        R0 = {}
        for w in ('1min', '3min'):
            d = H.load(w)
            R0[w] = sc(d, load_dump(base, w))
        out.append('| %s (base) | - | %d/%d | %d/%d | %d / %d | %s / %s | %.1f / %.1f | - |' % (
            base if base != 'C48c4' else 'C56', R0['1min']['C'], R0['1min']['P'], R0['3min']['C'], R0['3min']['P'],
            R0['1min']['evp'], R0['3min']['evp'], R0['1min']['wrong_events'], R0['3min']['wrong_events'],
            R0['1min']['lead17_mean'], R0['3min']['lead17_mean']))
        for dp in DPS:
            R = {}
            for w in ('1min', '3min'):
                d = H.load(w)
                R[w] = sc(d, load_dump(base, w) | t3(d, dp))
            lo = {w: sum(a > b for a, b in zip(R[w]['early'], R0[w]['early'])) for w in R}
            sh = {w: sum(a < b for a, b in zip(R[w]['early'], R0[w]['early'])) for w in R}
            out.append('| %s | %g | %d/%d | %d/%d | %d / %d | %s / %s | %.1f / %.1f | %d / %d ; %d / %d |' % (
                name, dp, R['1min']['C'], R['1min']['P'], R['3min']['C'], R['3min']['P'], R['1min']['evp'],
                R['3min']['evp'], R['1min']['wrong_events'], R['3min']['wrong_events'], R['1min']['lead17_mean'],
                R['3min']['lead17_mean'], lo['1min'], sh['1min'], lo['3min'], sh['3min']))
    out.append('\n## Test CUT: T3 on the cut table vs the full table, calls at rows <= c\n')
    out.append('| table | cuts | cuts with identical calls | calls compared (sum) |')
    out.append('|---|---|---|---|')
    for w in ('1min', '3min'):
        d = H.load(w)
        n = len(d['ws60r'])
        full = t3(d)
        w0 = int(np.flatnonzero(d['in_window'])[0])
        cuts = [w0 + (n - w0) * j // 13 for j in range(1, 13)]
        same = 0; tot = 0
        for c in cuts:
            d2 = {k: (v[:c + 1] if isinstance(v, np.ndarray) and len(v) == n else v) for k, v in d.items()}
            cut = t3(d2)
            a = {p for p in full if p[0] <= c}
            same += a == cut
            tot += len(a)
        out.append('| %s | %d | %d | %d |' % (w, len(cuts), same, tot))
    txt = '\n'.join(out)
    print(txt)
    open(MY + '/r4/tests_r4.md', 'w').write(txt + '\n')


if __name__ == '__main__':
    main()
