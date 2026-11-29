"""Sitting 3 top-5: re-run the candidate rules fresh on the 50-crossed list (data.py default) on both tables, with the
scoring of their ledger entry (S2), and print each with the S3 swing horizon beside it for reference.
Ranking (stated, structural): gate = >= 15 predictions, >= 9 events called, >= 5 days held on BOTH tables. Score = rank
of the lower precision of the two tables + rank of the lower mean called lead per event of the two tables, where the
mean is over all 17 events and an event not called counts 0 min (so dropping a hard event cannot raise the lead).
Tie-break: more events called. One entry per line combo. Run: python3 top5_rerun.py"""
import json
import os

import numpy as np

import a04lib as A
import ideas as I1
import ideas2 as I2
import ideas3 as I3

HERE = os.path.dirname(os.path.abspath(__file__))
CAND = {10: I1.i10, 27: I2.i27, 33: I2.i33, 34: I2.i34, 36: I2.i36, 37: I2.i37, 46: I2.i46, 66: I3.i66, 67: I3.i67,
        68: I3.i68, 70: I3.i70, 72: I3.i72, 73: I3.i73, 74: I3.i74, 75: I3.i75}


def per_event_mean(r):
    v = [x[1] or 0 for x in r['per_event'].values()]
    return float(np.mean(v))


def rankdata(v):
    order = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for t in range(i, j + 1):
            r[order[t]] = (i + j) / 2 + 1
        i = j + 1
    return r


def main():
    rows = []
    for n, f in CAND.items():
        spec = f()
        res = A.evaluate2(spec['make'], quiet=True)
        res3 = A.evaluate2(I3.s3(spec['make']), quiet=True)
        row = {'n': n, 'lines': spec['lines']}
        for k in ('1min', '3min'):
            r, b = res[k]; r3, _ = res3[k]
            row[k] = dict(C=r['correct'], P=r['predictions'], prec=r['precision'], lvl=r['level_base'],
                          evp=r['events_predicted'], called=r['called']['events'], lead=r['called']['median_lead_min'],
                          mean17=round(per_event_mean(r), 1), held=r['days_held'],
                          base=[b['correct'], b['predictions']], per_day=r['per_day'],
                          s3=dict(C=r3['correct'], P=r3['predictions'], called=r3['called']['events'],
                                  lead=r3['called']['median_lead_min'], lvl=r3['level_base']))
        rows.append(row)
    G = [r for r in rows if all(r[k]['P'] >= 15 and r[k]['called'] >= 9 and r[k]['held'] >= 5 for k in ('1min', '3min'))]
    mp = [min(r['1min']['prec'], r['3min']['prec']) for r in G]
    ml = [min(r['1min']['mean17'], r['3min']['mean17']) for r in G]
    for r, a, b in zip(G, rankdata([-x for x in mp]), rankdata([-x for x in ml])):
        r['rs'] = a + b; r['mc'] = min(r['1min']['called'], r['3min']['called'])
    G.sort(key=lambda r: (r['rs'], -r['mc'], r['n']))
    print('| rank | n | lines | rank-sum | table | C/P | level base | events pred | called | median called lead | '
          'mean lead / event (17) | held | S3: C/P, called, lead |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    seen = set(); rk = 0
    for r in G:
        dup = tuple(r['lines']) in seen; seen.add(tuple(r['lines']))
        if not dup:
            rk += 1
        for k in ('1min', '3min'):
            x = r[k]; s = x['s3']
            print('| %s | %d | %s | %.1f | %s | %d/%d = %.3f | %.3f | %d/17 | %d/17 | %s | %s | %d/7 | %d/%d, %d, %s |' % (
                ('-' if dup else rk), r['n'], ' '.join(r['lines']), r['rs'], k, x['C'], x['P'], x['prec'], x['lvl'],
                x['evp'], x['called'], x['lead'], x['mean17'], x['held'], s['C'], s['P'], s['called'], s['lead']))
    json.dump(rows, open(os.path.join(HERE, 'top5_rerun.json'), 'w'), indent=0, default=A._jd)


if __name__ == '__main__':
    main()
