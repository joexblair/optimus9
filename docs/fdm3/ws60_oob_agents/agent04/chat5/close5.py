"""Chat round 5 (agent04): test K5 - where does the one-addition step (G5 in jack5.py) end?
For each slot id S (C78, C80, C79, C47, C81, C82): add, one at a time, the pool candidate X (lines inside S's line set)
that gives the largest lower-table lead17 gain with, on both tables, no more wrong calls than S and 17 / 17 events;
repeat until no X gains. Run twice: every call, and with unarmed calls refused (an X whose added calls include an
unarmed call is skipped).
Printed per slot: the members added in order, the end C/P, lead17 1m / 3m, events lengthened against S, and the
bootstrap (agent03's: 20,000 draws, seed 3) share of draws where the end union beats S on each table.
Run: python3 -B close5.py"""
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import jack5 as J5  # noqa: E402

J = J5.J
S3 = J5.S3
S = J5.S
SLOTS = ['C78', 'C80', 'C79', 'C47', 'C81', 'C82']


def uni(*Gs):
    return {k: [[t, kd, None] for t, kd in sorted(set((x[0], x[1]) for G in Gs for x in G[k]))] for k in ('1min', '3min')}


def summ(G):
    out = {}
    for k in ('1min', '3min'):
        PE = J.per_event(k, G[k])
        R = S.resolve(k, G[k])
        out[k] = dict(ev=sum(1 for v in PE.values() if v[0] is not None), wrong=sum(1 for r in R if not r[2]),
                      P=len(R), C=sum(1 for r in R if r[2]), lead=sum(v[0] or 0 for v in PE.values()) / 17,
                      pe=np.array([(PE.get(j, (None,))[0] or 0) for j in range(17)], float), R=R)
    return out


def main():
    arm = {k: S3.armed_mask(k) for k in ('1min', '3min')}
    rng = np.random.default_rng(3)
    draws = rng.integers(0, 17, size=(20000, 17))
    print('| slot | reading | members added, in order | end 1min C/P | end 3min C/P | lead17 1m / 3m: slot -> end | events lengthened 1m ; 3m | bootstrap end > slot 1m / 3m |')
    print('|---|---|---|---|---|---|---|---|')
    for s in SLOTS:
        ls = set(J.LINES[s].split())
        cand = [x for x in J5.POOL if x != s and set(J.LINES[x].split()) <= ls]
        for reading in ('every call', 'armed only'):
            cur = J.g(s); base = summ(cur); now = base; added = []
            while True:
                best = None
                for x in cand:
                    if x in added:
                        continue
                    G = uni(cur, J.g(x)); u = summ(G)
                    if not all(u[k]['ev'] == 17 and u[k]['wrong'] <= base[k]['wrong'] for k in ('1min', '3min')):
                        continue
                    if reading == 'armed only':
                        new = [(k, r) for k in ('1min', '3min') for r in u[k]['R'] if (r[0], r[1]) not in set((q[0], q[1]) for q in now[k]['R'])]
                        if any(not (arm[k][0][r[0]] if r[1] == 'over77' else arm[k][1][r[0]]) for k, r in new):
                            continue
                    g = min(u['1min']['lead'], u['3min']['lead']) - min(now['1min']['lead'], now['3min']['lead'])
                    if g > 1e-9 and (best is None or g > best[0]):
                        best = (g, x, G, u)
                if best is None:
                    break
                added.append(best[1]); cur = best[2]; now = best[3]
            lng = ['%d' % (now[k]['pe'] > base[k]['pe']).sum() for k in ('1min', '3min')]
            bs = ['%.3f' % ((now[k]['pe'][draws].mean(1) - base[k]['pe'][draws].mean(1) > 1e-9).mean()) for k in ('1min', '3min')]
            print('| %s | %s | %s | %d/%d | %d/%d | %.1f / %.1f -> %.1f / %.1f | %s ; %s | %s / %s |' % (
                s, reading, ', '.join(added) or 'none', now['1min']['C'], now['1min']['P'], now['3min']['C'], now['3min']['P'],
                base['1min']['lead'], base['3min']['lead'], now['1min']['lead'], now['3min']['lead'], lng[0], lng[1], bs[0], bs[1]))


if __name__ == '__main__':
    main()
