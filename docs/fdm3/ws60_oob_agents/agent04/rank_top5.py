"""Sitting 3: S2 entries only (S3 / S3s / S4 entries use another horizon and are listed apart).
Rank every ledger entry for the top 5 on ONE event rule (the data.py default, 50-crossed): entries 26+ from the
ledger, entries 1-25 from rescore_s2.jsonl (their sitting-1 rule rescored with S2). Gate: >= 15 predictions, >= 9 events
called and >= 5 days held on BOTH tables. Score = rank of the lower precision of the two tables + rank of the lower
median called lead of the two tables (ties share the mean rank). Tie-break: more events called, then lower n."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def rankdata(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[order[j + 1]] == v[order[i]]:
            j += 1
        for t in range(i, j + 1):
            r[order[t]] = (i + j) / 2 + 1
        i = j + 1
    return r


def cand():
    C = []
    led = [json.loads(s) for s in open(os.path.join(HERE, 'ledger.jsonl'))]
    lines = {r['n']: tuple(r['lines']) for r in led}
    pick = lambda x: dict(p=x['precision'] or 0, P=x['predictions'], c=x['called']['events'],
                          L=x['called']['median_lead_min'] or 0, h=x['days_held'])
    for r in led:
        if r['n'] >= 26 and str(r.get('scoring', '')).startswith('S2'):   # one scoring for the ranking (S2)
            C.append(dict(n=r['n'], src='ledger', lines=lines[r['n']], **{k: pick(r[k]) for k in ('1min', '3min')}))
    for s in open(os.path.join(HERE, 'rescore_s2.jsonl')):
        r = json.loads(s)
        C.append(dict(n=r['n'], src='rescore', lines=lines[r['n']], **{k: pick(r[k]) for k in ('1min', '3min')}))
    return C


if __name__ == '__main__':
    G = [c for c in cand() if all(c[k]['P'] >= 15 and c[k]['c'] >= 9 and c[k]['h'] >= 5 for k in ('1min', '3min'))]
    mp = [min(c['1min']['p'], c['3min']['p']) for c in G]; ml = [min(c['1min']['L'], c['3min']['L']) for c in G]
    rp, rl = rankdata([-x for x in mp]), rankdata([-x for x in ml])
    for c, a, b, x, y in zip(G, rp, rl, mp, ml):
        c.update(rs=a + b, mp=x, ml=y, mc=min(c['1min']['c'], c['3min']['c']))
    G.sort(key=lambda c: (c['rs'], -c['mc'], c['n']))
    seen = set()
    for c in G:
        print(c['n'], c['src'], '+'.join(c['lines']), 'rank-sum %.1f | min prec %.3f | min called lead %s | min called %d%s' % (
            c['rs'], c['mp'], c['ml'], c['mc'], '' if c['lines'] not in seen else ' (same line combo as above)'))
        seen.add(c['lines'])
