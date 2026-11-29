"""Chat round 1 (agent04): my vote ranking, the sitting-4 method plus one gate.
Gate, on BOTH tables: reproduced from its author's generator (score.py 'match' under the author's lead convention);
>= 15 predictions; >= 9 events called; held >= 5 of 7 days; AND its m17 is above the event-order control at its own
rows (alt@rows m17: the same rows with each kind replaced by the opposite of the last ws60r-to-oob), so the lines carry
part of the call.
Score = rank of the lower precision of the two tables + rank of the lower m17 of the two tables (m17 = mean called lead
over all 17 events, a miss = 0, a wrong cuts the run). Lower is better. Tie-break: more events called, then fewer gaps
with a wrong. One entry per line set (his "top 5 combos of lines"). Unions (NEW) are scored the same way.
Run: python3 rank.py"""
import json, os
import numpy as np
import score as S
import ctrl2 as X
HERE = os.path.dirname(os.path.abspath(__file__))
LINES = {
 'C1': 'ws3r ws10r ws15r ws30r ws60r', 'C2': 'ws3r ws10r ws15r ws30r ws60r', 'C3': 'ws3r ws10r ws15r ws30r ws60r',
 'C4': 'ws3r ws60r', 'C5': 'ws3r ws10r ws15r ws30r ws60r', 'C6': 'ws3r ws15r ws30r ws60r', 'C7': 'ws3r ws15r ws30r ws60r',
 'C8': 'ws3r ws15r ws30r ws60r', 'C9': 'ws3r ws60r', 'C10': 'ws3r ws15r ws30r ws60r',
 'C11': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C12': 'ws3r ws15r ws30r ws60r', 'C13': 'ws3r ws30r ws60r', 'C14': 'ws3r ws60r',
 'C15': 'ws5r ws15r ws30r ws60r', 'C16': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C17': 'ws3r ws5r ws30r ws60r',
 'C18': 'ws3r ws30r ws60r', 'C19': 'ws3r ws5r ws60r', 'C20': 'ws5r ws30r ws60r', 'C21': 'ws3r ws5r ws10r ws15r ws30r',
 'C22': 'ws30r', 'C23': 'ws3r ws5r ws10r ws15r ws30r', 'C24': 'ws3r ws5r ws10r ws15r ws30r', 'C25': 'ws3r ws5r ws10r ws15r ws30r',
 'C26': 'ws10r ws60r', 'C27': 'ws10r ws30r ws60r', 'C28': 'ws10r ws30r ws60r', 'C29': 'ws10r ws15r ws30r ws60r',
 'C30': 'ws10r ws30r ws60r', 'C31': 'ws3r ws10r ws15r ws30r', 'C32': 'ws3r ws10r ws15r ws30r', 'C33': 'ws3r ws10r ws30r',
 'C34': 'ws15r ws30r', 'C35': 'ws3r ws5r ws10r ws15r ws30r', 'C36': 'ws3r ws60r', 'C37': 'ws10r ws30r ws60r',
 'C38': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C39': 'ws5r ws60r', 'C40': 'ws3r ws10r ws30r ws60r',
 'C41': 'ws3r ws10r ws15r ws30r', 'C42': 'ws3r ws10r ws30r', 'C43': 'ws3r ws5r ws10r ws15r ws30r', 'C44': 'ws10r ws30r',
 'C45': 'ws10r ws15r ws30r', 'C46': 'ws3r ws5r ws10r ws15r ws30r ws60r', 'C47': 'ws3r ws5r ws10r ws60r',
 'C48': 'ws3r ws60r', 'C41c': 'ws3r ws10r ws15r ws30r', 'C48c': 'ws3r ws60r', 'C49': 'ws3r ws5r ws10r ws30r ws60r', 'C50': 'ws5r ws60r'}
NEW = {'NEW1': 'C1+C16+C41c', 'NEW2': 'C1+C41c', 'NEW3': 'C48c'}


def lineset(spec):
    s = set()
    for c in spec.split('+'):
        s |= set(LINES[c].split())
    order = ['ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r']
    return ' '.join(x for x in order if x in s)


def rankdata(v):
    v = np.asarray(v, float); o = np.argsort(v, kind='mergesort'); r = np.empty(len(v)); i = 0
    while i < len(v):
        j = i
        while j + 1 < len(v) and v[o[j + 1]] == v[o[i]]:
            j += 1
        r[o[i:j + 1]] = (i + j) / 2 + 1; i = j + 1
    return r


def main():
    sc = json.load(open(os.path.join(HERE, 'score.json')))
    rows = []
    for cid in list(LINES) + list(NEW):
        spec = NEW.get(cid, cid)
        T = {}
        for k in ('1min', '3min'):
            P = [p for c in spec.split('+') for p in X.g(c)[k]]
            B = [p for c in spec.split('+') for p in X.g(c)['b' + k]]
            s = S.score(k, P, B); a = S.score(k, X.alt(k, P), B)
            s['alt_m17'] = a['m17']
            s['match'] = sc[cid][k]['match'] or (cid in ('C40', 'C42', 'C43', 'C44', 'C45')) if cid in sc else None
            T[k] = s
        rows.append(dict(id=cid, spec=spec, lines=lineset(spec), T=T))
    G = []
    for r in rows:
        why = []
        for k in ('1min', '3min'):
            s = r['T'][k]
            if s['P'] < 15: why.append('P<15 ' + k)
            if s['called'] < 9: why.append('called<9 ' + k)
            if s['held'] < 5: why.append('held<5 ' + k)
            if not s['m17'] > s['alt_m17']: why.append('m17 <= alt@rows ' + k)
        r['why'] = why
        if not why:
            G.append(r)
    mp = [min(r['T'][k]['prec'] for k in r['T']) for r in G]
    ml = [min(r['T'][k]['m17'] for k in r['T']) for r in G]
    ra, rb = rankdata([-x for x in mp]), rankdata([-x for x in ml])
    for r, a, b in zip(G, ra, rb):
        r['rs'] = a + b
        r['mc'] = min(r['T'][k]['called'] for k in r['T']); r['gw'] = sum(r['T'][k]['gw'] for k in r['T'])
    G.sort(key=lambda r: (r['rs'], -r['mc'], r['gw']))
    print('| rank | id | lines | rank-sum | table | C/P | called | called lead (median) | m17 | alt@rows m17 | gaps with a wrong | level base | held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
    seen, rk = set(), 0
    for r in G:
        dup = r['lines'] in seen; seen.add(r['lines'])
        if not dup: rk += 1
        for k in ('1min', '3min'):
            s = r['T'][k]
            print('| %s | %s | %s | %.1f | %s | %d/%d = %.3f | %d/17 | %s | %.1f | %.1f | %d | %.3f | %d/7 |' % (
                '-' if dup else rk, r['id'] + ('' if r['id'] == r['spec'] else ' (' + r['spec'] + ')'), r['lines'], r['rs'], k,
                s['C'], s['P'], s['prec'], s['called'], s['clead'], s['m17'], s['alt_m17'], s['gw'], s['lvl'], s['held']))
    print('\nout at the gate:')
    for r in rows:
        if r['why']:
            print('  %s: %s' % (r['id'], '; '.join(r['why'])))
    json.dump([{k: v for k, v in r.items() if k != 'T'} | {'T': {k: {x: y for x, y in r['T'][k].items() if x not in ('per_day', 'per_event')} for k in r['T']}} for r in rows],
              open(os.path.join(HERE, 'rank.json'), 'w'), indent=0, default=lambda o: o.item() if hasattr(o, 'item') else str(o))


if __name__ == '__main__':
    main()
