"""Sitting 4 top-5: re-run the candidate rules fresh on the 50-crossed list (data.py default), both tables, under S2 and
under S3s (the swing horizon ended only by a ws60r cross of 50 on a ws60 seam row). S3s-correct implies S2-correct, so
the ranking uses S3s (the stricter claim); S2 is printed beside it.
Ranking (stated, structural; as sitting 3 but on S3s): gate = >= 15 predictions, >= 9 events called, >= 5 days held on
BOTH tables. Score = rank of the lower precision of the two tables + rank of the lower mean called lead per event over
all 17 events (an event not called counts 0 min). Tie-break: more events called. One entry per line combo.
Run: python3 top5_s4.py"""
import json
import os

import numpy as np

import a04lib as A
import ideas as I1
import ideas2 as I2
import ideas3 as I3
import ideas4 as I4

HERE = os.path.dirname(os.path.abspath(__file__))
CAND = {10: I1.i10, 33: I2.i33, 34: I2.i34, 36: I2.i36, 37: I2.i37, 66: I3.i66, 67: I3.i67, 68: I3.i68, 72: I3.i72,
        73: I3.i73, 75: I3.i75, 82: I4.i82, 87: I4.i87, 88: I4.i88, 89: I4.i89, 91: I4.i91, 93: I4.i93, 94: I4.i94,
        99: I4.i99}


def strip(P):
    return [(p[0], p[1]) for p in P]


def as_s2(make):
    def m(d, k):
        P, B = make(d, k); return strip(P), strip(B)
    return m


def as_s3s(make):
    def m(d, k):
        P, B = make(d, k); return A.with_h_seam(d, strip(P)), A.with_h_seam(d, strip(B))
    return m


def mean17(r):
    return float(np.mean([x[1] or 0 for x in r['per_event'].values()]))


def summ(res):
    out = {}
    for k, (r, b) in res.items():
        out[k] = dict(C=r['correct'], P=r['predictions'], prec=r['precision'], lvl=r['level_base'],
                      evp=r['events_predicted'], called=r['called']['events'], lead=r['called']['median_lead_min'],
                      mean17=round(mean17(r), 1), held=r['days_held'], base=[b['correct'], b['predictions']],
                      per_day=r['per_day'])
    return out


def main():
    rows = []
    for n, f in CAND.items():
        spec = f()
        rows.append({'n': n, 'lines': spec['lines'], 'S3s': summ(A.evaluate2(as_s3s(spec['make']), quiet=True)),
                     'S2': summ(A.evaluate2(as_s2(spec['make']), quiet=True))})
    G = [r for r in rows if all(r['S3s'][k]['P'] >= 15 and r['S3s'][k]['called'] >= 9 and r['S3s'][k]['held'] >= 5
                                for k in ('1min', '3min'))]
    mp = [min(r['S3s']['1min']['prec'], r['S3s']['3min']['prec']) for r in G]
    ml = [min(r['S3s']['1min']['mean17'], r['S3s']['3min']['mean17']) for r in G]
    ra, rb = I3_rank([-x for x in mp]), I3_rank([-x for x in ml])
    for r, a, b in zip(G, ra, rb):
        r['rs'] = a + b; r['mc'] = min(r['S3s']['1min']['called'], r['S3s']['3min']['called'])
    G.sort(key=lambda r: (r['rs'], -r['mc'], r['n']))
    print('| rank | n | lines | rank-sum | table | S3s C/P | level base | called | median called lead | mean lead / event (17) '
          '| held | S2 C/P | S2 called | S2 median lead |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    seen = set(); rk = 0
    for r in G:
        dup = tuple(r['lines']) in seen; seen.add(tuple(r['lines']))
        if not dup:
            rk += 1
        for k in ('1min', '3min'):
            x, y = r['S3s'][k], r['S2'][k]
            print('| %s | %d | %s | %.1f | %s | %d/%d = %.3f | %.3f | %d/17 | %s | %s | %d/7 | %d/%d = %.3f | %d/17 | %s |' % (
                ('-' if dup else rk), r['n'], ' '.join(r['lines']), r['rs'], k, x['C'], x['P'], x['prec'], x['lvl'],
                x['called'], x['lead'], x['mean17'], x['held'], y['C'], y['P'], y['prec'], y['called'], y['lead']))
    json.dump(rows, open(os.path.join(HERE, 'top5_s4.json'), 'w'), indent=0, default=A._jd)


def I3_rank(v):
    import top5_rerun as T
    return T.rankdata(v)


if __name__ == '__main__':
    main()
