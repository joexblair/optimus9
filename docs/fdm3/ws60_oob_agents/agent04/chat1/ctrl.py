"""Chat round 1 (agent04): the event-order controls and the ceiling, with the same scorer as score.py.
  ceiling   every in-window row predicts the kind of the next ws60r-to-oob (not causal: the reach limit of any rule)
  alt-all   every in-window row predicts the opposite of the last ws60r-to-oob at or before it (causal; no line read)
  alt@rows  the candidate's own rows, its kind replaced by the opposite of the last ws60r-to-oob (rows before the first
            event keep the candidate's kind)
Run: python3 ctrl.py"""
import json, os, sys
import numpy as np
import score as S

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out = {}
    for k in ('1min', '3min'):
        d, ev, evi, evk, idx = S.get(k)
        ts = d['ts_utc']
        rows = np.flatnonzero(d['in_window'])
        ceil = []
        alt = []
        for r in rows:
            j = int(np.searchsorted(evi, r, side='right'))
            if j >= len(evi):
                continue
            ceil.append([ts[r], evk[j], None])
            if j > 0:
                alt.append([ts[r], 'over77' if evk[j - 1] == 'under23' else 'under23', None])
        for nm, P in (('ceiling', ceil), ('alt-all', alt)):
            s = S.score(k, P, P)
            out[(nm, k)] = s
            print('| %s | %s | %d/%d | %d/17 | %s | %.1f | %d |' % (nm, k, s['C'], s['P'], s['called'], s['clead'], s['m17'], s['gw']))
        gaps = [(evi[0] - rows[0]) * S.STEP[k]] + [int((evi[j] - evi[j - 1]) * S.STEP[k]) for j in range(1, len(evi))]
        print(k, 'gap lengths (min), event j minus event j-1 (first: minus window open):', gaps, 'median', np.median(gaps))
        for j in range(len(evi)):
            print('   ', ts[evi[j]], evk[j], gaps[j])
    sc = json.load(open(os.path.join(HERE, 'score.json')))
    print('| id | table | rule m17 | alt@rows m17 | alt@rows C/P | rule C/P |')
    for i in range(1, 51):
        cid = 'C%d' % i
        g = json.load(open(os.path.join(HERE, 'preds', cid + '.json')))
        for k in ('1min', '3min'):
            d, ev, evi, evk, idx = S.get(k)
            P = []
            for t, kind, h in g[k]:
                r = idx[t]
                j = int(np.searchsorted(evi, r, side='right'))
                P.append([t, kind if j == 0 else ('over77' if evk[j - 1] == 'under23' else 'under23'), h])
            s = S.score(k, P, g['b' + k])
            sc[cid][k]['alt_rows_m17'] = s['m17']; sc[cid][k]['alt_rows_CP'] = [s['C'], s['P']]
            print('| %s | %s | %.1f | %.1f | %d/%d | %d/%d |' % (cid, k, sc[cid][k]['m17'], s['m17'], s['C'], s['P'], sc[cid][k]['C'], sc[cid][k]['P']))
    json.dump(sc, open(os.path.join(HERE, 'score.json'), 'w'), indent=0)


if __name__ == '__main__':
    main()
