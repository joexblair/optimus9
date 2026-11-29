"""round 5, test B5: which slot steps and which vote order do the 17 events settle? (reads r5/vote5.json)

Draw 17 events with replacement, 20,000 draws, seed 5. Event q is the same q-th event on both tables, so one draw is one
set of event indices used on both tables.

(a) pairwise steps. Statistic: lead17 (mean earliest-correct lead over the drawn events) and run17. SETTLED (agent03's
    bar, round 3 / 4): A > B in >= 95% of draws on BOTH tables. Otherwise OPEN.
(b) slot winners. In each draw, every slot is decided by the shared rule: events predicted among the drawn events, then
    gaps with a wrong among the drawn events (counted with the draw's multiplicity, 1min + 3min), then lead17 on the
    lower table; a tie goes to the lower id. Pools: slot six lines {C78, C80}; ws3r ws60r {C81, C56};
    ws3r ws15r ws30r ws60r {C82, C89, C12}. Slots five lines {C79} and C47's set {C47} have one id each.
    Then the five slot winners are ranked by the same rule. Reported: the share of draws in which each id wins its slot,
    and the share in which the whole voted order (C78, C79, C47, C81, C82) comes out, and the most common orders.
yes_if (set before the run): the voted order is the most common order across draws, AND every slot's voted id wins
its slot in more draws than any other id of that slot, OR is the incumbent where the step to the challenger is OPEN.
python3 -B boot5.py -> boot5.txt
"""
import collections
import json

import numpy as np

R = json.load(open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r5/vote5.json'))
IDS = list(R)
K = ('1min', '3min')


def arrays(cid, k):
    x = R[cid][k]
    evs = sorted(x['per_event'])
    lead = np.array([x['per_event'][e] for e in evs])
    run = np.array([x['run_event'][e] for e in evs])
    wg = np.array([1 if e in x['wgap_events'] else 0 for e in evs])
    hit = np.array([1 if x['per_event'][e] > 0 else 0 for e in evs])
    return lead, run, wg, hit


A = {c: {k: arrays(c, k) for k in K} for c in IDS}
rng = np.random.default_rng(5)
N = 20000
DR = rng.integers(0, 17, size=(N, 17))


def stat(c, k, j):          # j = 0 lead17, 1 run17 ; per draw
    return A[c][k][j][DR].mean(axis=1)


def key(c):                 # per draw: (-events, wrong gaps, -lead17 lower table)
    ev = np.minimum(A[c]['1min'][3][DR].sum(1), A[c]['3min'][3][DR].sum(1))
    wg = A[c]['1min'][2][DR].sum(1) + A[c]['3min'][2][DR].sum(1)
    lo = np.minimum(stat(c, '1min', 0), stat(c, '3min', 0))
    return ev, wg, lo


def better(a, b):           # per draw: a ranks above b under the shared rule (tie -> lower id)
    ea, wa, la = key(a)
    eb, wb, lb = key(b)
    lower = int(a[1:]) < int(b[1:])
    return (ea > eb) | ((ea == eb) & (wa < wb)) | ((ea == eb) & (wa == wb) & ((la > lb) | ((la == lb) & lower)))


if __name__ == '__main__':
    out = ['(a) pairwise steps: share of draws with A > B (= ties not counted as >)', '',
           '| A vs B | events A > B / = / < , 1min ; 3min | draws A > B lead17 1m / 3m | draws A > B run17 1m / 3m | verdict (lead17) |',
           '|---|---|---|---|---|']
    steps = [('C80', 'C78'), ('C81', 'C56'), ('C82', 'C12'), ('C82', 'C89'), ('C89', 'C12'), ('C78', 'C79'),
             ('C79', 'C47'), ('C47', 'C81'), ('C81', 'C82')]
    for a, b in steps:
        cnt = []
        for k in K:
            la, lb = A[a][k][0], A[b][k][0]
            cnt.append('%d / %d / %d' % ((la > lb).sum(), (la == lb).sum(), (la < lb).sum()))
        p0 = [(stat(a, k, 0) > stat(b, k, 0)).mean() for k in K]
        p1 = [(stat(a, k, 1) > stat(b, k, 1)).mean() for k in K]
        v = 'SETTLED' if min(p0) >= 0.95 else 'OPEN'
        out.append('| %s vs %s | %s | %.3f / %.3f | %.3f / %.3f | %s |' % (a, b, ' ; '.join(cnt), p0[0], p0[1], p1[0], p1[1], v))

    pools = {'all six': ['C78', 'C80'], 'ws3r ws10r ws15r ws30r ws60r': ['C79'], 'ws3r ws5r ws10r ws60r': ['C47'],
             'ws3r ws60r': ['C81', 'C56'], 'ws3r ws15r ws30r ws60r': ['C82', 'C89', 'C12']}
    win = {}
    out += ['', '(b) slot winners per draw (shared rule inside each line set)', '',
            '| line set | id | draws won |', '|---|---|---|']
    W = {}
    for s, P in pools.items():
        m = np.zeros((len(P), N), bool)
        for i, a in enumerate(P):
            m[i] = np.all([better(a, b) for b in P if b != a], axis=0) if len(P) > 1 else True
        W[s] = np.array(P)[m.argmax(0)]
        for i, a in enumerate(P):
            out.append('| %s | %s | %.3f |' % (s, a, m[i].mean()))
    # rank the five winners per draw
    orders = collections.Counter()
    ids_by_draw = np.stack([W[s] for s in pools], axis=1)
    KEYS = {c: key(c) for c in IDS}
    for n in range(N):
        cs = list(ids_by_draw[n])
        cs.sort(key=lambda c: (-KEYS[c][0][n], KEYS[c][1][n], -KEYS[c][2][n], int(c[1:])))
        orders[tuple(cs)] += 1
    voted = ('C78', 'C79', 'C47', 'C81', 'C82')
    out += ['', '(c) the top-5 order per draw', '', '| order | draws |', '|---|---|']
    for o, c in orders.most_common(8):
        out.append('| %s | %.3f |' % (', '.join(o), c / N))
    out.append('| voted order %s | %.3f |' % (', '.join(voted), orders[voted] / N))
    same_set = sum(c for o, c in orders.items() if set(o) == set(voted)) / N
    out.append('| the voted 5 ids, any order | %.3f |' % same_set)
    SLOT = {'C78': 'six', 'C80': 'six', 'C79': 'five', 'C47': 'C47 set', 'C81': 'ws3r', 'C56': 'ws3r', 'C82': 'ws3r15/30', 'C89': 'ws3r15/30', 'C12': 'ws3r15/30'}
    lo = collections.Counter()
    for o, c in orders.items():
        lo[tuple(SLOT[x] for x in o)] += c
    out += ['', '(d) the same orders by line set (six lines, five lines, C47 set, ws3r ws60r, ws3r ws15r ws30r ws60r)', '',
            '| order by line set | draws |', '|---|---|']
    for o, c in lo.most_common(5):
        out.append('| %s | %.3f |' % (', '.join(o), c / N))
    gap2 = (DR == 2).any(axis=1).mean()
    out.append('| (draws holding event #2, 2026-09-29 08:00:00, where every wrong call of C47 / C81 / C82 sits) | %.3f |' % gap2)
    txt = '\n'.join(out)
    open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r5/boot5.txt', 'w').write(txt + '\n')
    print(txt)
