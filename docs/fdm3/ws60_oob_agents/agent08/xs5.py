"""agent08 chat round 3: re-run the 5 ids I vote for (C54, C65, C47, C56, C12) from the FRESH captures in capt3/
(cap3.py, authors' own builders), with my one scorer (xs.score), and check them three ways:
  (1) control rows: each fresh member against my round-2 capture in capt/ (same (row, kind) set expected);
  (2) each member against the AUTHORS' OWN stored outputs, where they banked them (agent01 r2/preds, agent04 chat1/preds,
      agent02 chat2/preds, agent10 xc/U61c.json = C76): same (row, kind) set expected;
  (3) C/P, events, median lead against the numbers in the candidate list.
Then base at level, per day, days held, per-event leads, and the core test (author-flagged in-sample parts removed).
python3 -B xs5.py  -> prints markdown, writes capt3/xs5.json
"""
import json
import sys

import numpy as np

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import xs  # noqa: E402
from xs3 import base  # noqa: E402

A = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'
ME = xs.ME
T = xs.T


def P(cid, folder='capt3'):
    z = json.load(open(ME + '%s/%s.json' % (folder, cid)))
    return {k: sorted(set((int(p[0]), p[1]) for p in z[k]['preds'])) for k in T}


def U(*ids, folder='capt3'):
    G = [P(c, folder) for c in ids]
    return {k: sorted(set(p for g in G for p in g[k])) for k in T}


def ts_file(path, key=None):
    """authors' stored [ts, kind, ...] lists -> {table: set((row, kind))}"""
    z = json.load(open(path))
    out = {}
    for k in T:
        d = xs.get(k)[0]
        idx = {str(s): i for i, s in enumerate(d['ts_utc'])}
        out[k] = set((idx[q[0]], q[1]) for q in z[k])
    return out


def a10_file(path):
    z = json.load(open(path))
    out = {}
    for k in T:
        d = xs.get(k)[0]
        v = z[k]
        assert int(v['ts0']) == int(d['ts_ms'][0]) and int(v['n']) == len(d['ts_ms']), (k, v['ts0'], v['n'])
        out[k] = set((int(r), s) for r, s in zip(v['rows'], v['kinds']))
    return out


def diff(a, b):
    return {k: len(set(a[k]) ^ set(b[k])) for k in T}


VOTE = {  # id -> members, numbers in the candidate list ((C, P, ev, lead) 1min, 3min), base spec
    'C54': (('C1', 'C16', 'C41c'), ((282, 282, 17, 536), (217, 217, 17, 534)), 'a04'),
    'C65': (('A01NEW2', 'C41c'), ((282, 282, 17, 536), (203, 203, 17, 534)), ('B_A01x4', 'B_A09')),
    'C47': (('C47',), ((380, 384, 17, 477), (266, 268, 17, 468)), (0.5322, 0.5465)),
    'C56': (('C48c4',), ((212, 216, 17, 477), (161, 165, 17, 462)), ('B_i95',)),
    'C12': (('C12',), ((203, 204, 17, 486), (153, 155, 17, 486)), (0.5355, 0.5371)),
}
OTHER = {'C53': ('A03NEW1x',), 'C55': ('C1', 'C41c'), 'C52': ('A01NEW2',)}

if __name__ == '__main__':
    out = {}
    print('## 1. control rows: fresh capt3 member vs my round-2 capt (symmetric difference, 1min / 3min)')
    print('| member | n 1min / 3min | diff vs round 2 |')
    print('|---|---|---|')
    for m in ('C1', 'C16', 'C41c', 'A01NEW2', 'C47', 'C48c4', 'C12', 'A03NEW1x', 'C32', 'B_A01x4', 'B_A09', 'B_i95',
              'C3', 'C41core', 'A01NEW2B'):
        a, b = P(m), P(m, 'capt')
        dd = diff(a, b)
        print('| %s | %d / %d | %d / %d |' % (m, len(a['1min']), len(a['3min']), dd['1min'], dd['3min']))
    print()
    print("## 2. fresh members / unions vs the authors' own stored outputs (symmetric difference, 1min / 3min)")
    print('| mine | theirs | diff |')
    print('|---|---|---|')
    CK = [('C41c', A + 'agent01/r2/preds/C41c.json', 'ts'), ('C41c', A + 'agent04/chat1/preds/C41c.json', 'ts'),
          ('C1', A + 'agent04/chat1/preds/C1.json', 'ts'), ('C16', A + 'agent04/chat1/preds/C16.json', 'ts'),
          ('C41c', A + 'agent02/chat2/preds/C41c.json', 'ts'), ('A01NEW2', A + 'agent02/chat2/preds/C52.json', 'ts'),
          ('C47', A + 'agent02/chat2/preds/C47.json', 'ts'), ('C48c4', A + 'agent02/chat2/preds/C56.json', 'ts'),
          ('C12', A + 'agent02/chat2/preds/C12.json', 'ts'), ('U:A01NEW2+C41c', A + 'agent10/xc/U61c.json', 'a10')]
    for mine, path, fmt in CK:
        a = U(*mine[2:].split('+')) if mine.startswith('U:') else P(mine)
        try:
            b = ts_file(path) if fmt == 'ts' else a10_file(path)
        except Exception as e:  # noqa: BLE001
            print('| %s | %s | read failed: %s |' % (mine, path.replace(A, ''), e))
            continue
        dd = diff(a, b)
        print('| %s | %s | %d / %d |' % (mine, path.replace(A, ''), dd['1min'], dd['3min']))
    print()
    print('## 3. the 5 ids, one scorer, against the candidate list')
    print('| id | table | list C/P, ev, lead | C/P | events | median lead | gaps with a wrong | mean17 | match | base at level | per day C/P | held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    R = {}
    for cid, (mem, auth, bs) in VOTE.items():
        pr = U(*mem)
        R[cid] = {}
        for i, k in enumerate(T):
            r = xs.score(k, pr[k])
            R[cid][k] = r
            ok = (r['C'], r['P'], r['ev_any'], r['lead_any']) == auth[i]
            if bs == 'a04':
                bb = set()
                for m in mem:
                    for q in json.load(open(A + 'agent04/chat1/preds/%s.json' % m))['b' + k]:
                        bb.add((q[0], q[1]))
                d = xs.get(k)[0]
                idx = {str(s): j for j, s in enumerate(d['ts_utc'])}
                rate, per, bc, bn = base(k, [(idx[t], s) for t, s in bb], pr[k]); bt = '%.4f (%d/%d)' % (rate, bc, bn)
            elif isinstance(bs[0], str):
                rate, per, bc, bn = base(k, U(*bs)[k], pr[k]); bt = '%.4f (%d/%d)' % (rate, bc, bn)
            else:
                rate = bs[i]; bt = "%.4f (author's)" % rate
            held = sum(1 for x in xs.DAYS if r['per_day'][x][1] and r['per_day'][x][0] / r['per_day'][x][1] > rate)
            r['base'] = rate; r['held'] = held
            print('| %s | %s | %d/%d, %d, %s | %d/%d | %d/17 | %s | %d | %.1f | %s | %s | %s | %d/7 |' % (
                cid, k, *auth[i], r['C'], r['P'], r['ev_any'], r['lead_any'], len(r['wrong_by_event']), r['mean17'],
                'yes' if ok else 'NO', bt, ' '.join('%d/%d' % tuple(r['per_day'][x]) for x in xs.DAYS), held))
    for cid, mem in OTHER.items():
        R[cid] = {k: xs.score(k, U(*mem)[k]) for k in T}
    print()
    d1, E1, K1 = xs.get('1min')
    ids = list(VOTE) + list(OTHER)
    print('## 4. per event: lead (min) of the unbroken correct run, 1min / 3min; (w) = wrong calls in the gap')
    print('| # | event (1min row) | kind | ' + ' | '.join(ids) + ' |')
    print('|---|---|---|' + '---|' * len(ids))
    for j in range(len(E1)):
        cells = []
        for c in ids:
            s = []
            for k in T:
                r = R[c][k]
                v = r['lead_by_event'].get(j)
                w = r['wrong_by_event'].get(j)
                s.append(('%g' % v if v is not None else '0') + ('(%dw)' % w if w else ''))
            cells.append(' / '.join(s))
        print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][E1[j]], K1[j], ' | '.join(cells)))
    print('| | mean17 | | ' + ' | '.join('%.1f / %.1f' % (R[c]['1min']['mean17'], R[c]['3min']['mean17']) for c in ids) + ' |')
    print()
    print('## 5. core (author-flagged in-sample parts removed), fresh members')
    print('| id | core = | table | C/P | events | gaps with a wrong (event: wrong calls) | mean17 |')
    print('|---|---|---|---|---|---|---|')
    for cid, mem in (('C54', ('C3', 'C16', 'C41core')), ('C65', ('A01NEW2B', 'C41core'))):
        pr = U(*mem)
        for k in T:
            r = xs.score(k, pr[k])
            print('| %s | %s | %s | %d/%d | %d/17 | %s | %.1f |' % (cid, '+'.join(mem), k, r['C'], r['P'], r['ev_any'],
                                                              r['wrong_by_event'] or '-', r['mean17']))
    json.dump({c: R[c] for c in R}, open(ME + 'capt3/xs5.json', 'w'), indent=0, default=float)
