"""Chat round 1 (agent04): the vote table. Gate as rank.py. Reliability = clean events: events called with EVERY prediction
pointing at them right (an episode count, n = 17), lower of the two tables. Distance = m17 (mean called lead over all 17
events, a miss = 0), lower of the two tables. Score = rank(clean) + rank(m17), lower is better; tie-break fewer gaps with a
wrong, then fewer lines. One entry per line set. Run: python3 vote.py"""
import json, os
import numpy as np
import score as S
import ctrl2 as X
import rank as R
HERE = os.path.dirname(os.path.abspath(__file__))


def clean(k, spec):
    P = [p for c in spec.split('+') for p in X.g(c)[k]]
    Rr = S.resolve(k, P)
    byj = {}
    for r, kind, ok, j in Rr:
        byj.setdefault(j, []).append(ok)
    return sum(1 for j, L in byj.items() if all(L))


def main():
    rows = json.load(open(os.path.join(HERE, 'rank.json')))
    G = [r for r in rows if not r['why']]
    for r in G:
        r['clean'] = {k: clean(k, r['spec']) for k in ('1min', '3min')}
        r['cl'] = min(r['clean'].values()); r['ml'] = min(r['T'][k]['m17'] for k in r['T'])
        r['gws'] = sum(r['T'][k]['gw'] for k in r['T']); r['nl'] = len(r['lines'].split())
    ra, rb = R.rankdata([-r['cl'] for r in G]), R.rankdata([-r['ml'] for r in G])
    for r, a, b in zip(G, ra, rb):
        r['sc'] = a + b
    G.sort(key=lambda r: (r['sc'], r['gws'], r['nl']))
    print('| rank | id | lines | score | clean events 1min / 3min | called 1min / 3min | m17 1min / 3min | alt@rows m17 1min / 3min | C/P 1min | C/P 3min | held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    seen, rk, top = set(), 0, []
    for r in G:
        dup = r['lines'] in seen; seen.add(r['lines'])
        if not dup:
            rk += 1; top.append(r['id'])
        a, b = r['T']['1min'], r['T']['3min']
        print('| %s | %s | %s | %.1f | %d / %d | %d / %d | %.1f / %.1f | %.1f / %.1f | %d/%d | %d/%d | %d / %d |' % (
            '-' if dup else rk, r['id'] + ('' if r['id'] == r['spec'] else ' = ' + r['spec']), r['lines'], r['sc'],
            r['clean']['1min'], r['clean']['3min'], a['called'], b['called'], a['m17'], b['m17'], a['alt_m17'], b['alt_m17'],
            a['C'], a['P'], b['C'], b['P'], a['held'], b['held']))
    print('TOP5', top[:5])
    json.dump(top, open(os.path.join(HERE, 'vote.json'), 'w'))


if __name__ == '__main__':
    main()
