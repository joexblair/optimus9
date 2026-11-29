"""round 6 (agent05): fresh re-runs of every id I vote for, a control row against my round-5 builds, a row check against
another agent's stored rows, and the bootstrap on the vote's adjacent pairs.

python3 -B r6_score.py   -> tables on stdout, r6_score.json
Builds: bash r6_run.sh (fresh scratch copy a05/tree6, every member from its author's own builder) -> a05/r6preds.
Scorer = r1_score.score (C/P, events, median lead, lead17, run17, wrong gaps, per-event lead); per day = h5n.score;
base = D.base_at_level on every close50 extremum of the trigger lines plus every turn-rule extremum of the turn part's
lines (the r4 base).

Tests (bars set here, before the run):
  T1 control row: every fresh member equals its round-4 build (a05/r4preds), row for row, both tables. A member first
     built this round is compared with its round-3 build when one exists.
  T2 bootstrap over the 17 events (agent03's method: 20,000 draws with replacement, seed 3, the same draws for every
     pair; per draw the sum of the earliest-correct lead, a miss = 0). A step A > B is SETTLED when A > B in >= 95% of
     draws on both tables.
  T7 row check: my fresh rows for C78, C80, C79, C47, C81, C82 against agent10's stored rows of this round
     (agent10/xc/C78, U2, C79, C47, C56T, C12T), both tables. Bar: identical (row, kind) sets.
"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, HERE)
S = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05'
PD = S + '/r6preds'
sys.argv = sys.argv[:1] + [PD]
import r1_score as RS  # noqa: E402
import h5  # noqa: E402
import h5n  # noqa: E402
import data as D  # noqa: E402

L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')
T52 = 'A10i52'                                         # turn part on ws3r ws5r ws10r (agent10 i52.gen)
T5 = 'A10i52L:ws3r,ws5r,ws10r,ws15r,ws30r'
T4L = 'A10i52L:ws3r,ws10r,ws15r,ws30r'
T3 = 'A10i52L:ws3r'
T3q = 'A10i52L:ws3r,ws15r,ws30r'
TB = {T52: 'A10turnbase:ws3r,ws5r,ws10r', T5: 'A10turnbase:ws3r,ws5r,ws10r,ws15r,ws30r',
      T4L: 'A10turnbase:ws3r,ws10r,ws15r,ws30r', T3: 'A10turnbase:ws3r', T3q: 'A10turnbase:ws3r,ws15r,ws30r'}
# id -> (members, trigger lines, author's numbers: 1min C, P, ev, median lead ; 3min C, P, ev, median lead)
CANDS = {
    'C78': (('C1', 'C16', 'C41c', T52), L5, (431, 431, 17, 536, 327, 327, 17, 534)),
    'C80': (('C1', 'C16', 'C41c', T5), L5, (464, 464, 17, 536, 345, 345, 17, 534)),
    'C79': (('A01NEW2', 'C41c', T4L), L4, (382, 382, 17, 536, 286, 286, 17, 534)),
    'C47': (('C47',), ('ws3r', 'ws5r', 'ws10r'), (380, 384, 17, 477, 266, 268, 17, 468)),
    'C81': (('C48c4', T3), ('ws3r',), (279, 283, 17, 477, 221, 225, 17, 468)),
    'C82': (('C12', T3q), ('ws3r',), (327, 328, 17, 486, 251, 253, 17, 486)),
}


def load(pd, name, w):
    z = json.loads(open(os.path.join(pd, name + '.out')).read().split('@@JSON@@', 1)[1])[w]
    return [(int(a), b) for a, b in z['P']], z['n']


def evaluate(d, w, members, lines, extra=None):
    P = sorted(set(p for m in members for p in load(PD, m, w)[0]) | set(extra or ()))
    s = RS.score(d, P)
    base = [p for L in lines for p in h5.to_preds(h5.extrema(d, L))]
    for m in members:
        if m in TB:
            base += load(PD, TB[m], w)[0]
    base = sorted(set(base))
    b = h5n.score(d, base); r = h5n.score(d, P)
    rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
    held = sum(1 for c, p in r['per_day'].values() if p and c / p > rate)
    s.update(held=held, base=round(float(rate), 3), per_day_h5=r['per_day'], Pset=P, nbase=len(base))
    return s


def boot(res, A, B, idx):
    out = []
    for w in ('1min', '3min'):
        la = np.array([res[w][A]['per_ev'].get(j, 0.0) for j in range(17)])
        lb = np.array([res[w][B]['per_ev'].get(j, 0.0) for j in range(17)])
        g, e, l_ = int((la > lb).sum()), int((la == lb).sum()), int((la < lb).sum())
        sa, sb = la[idx].sum(1), lb[idx].sum(1)
        out.append((g, e, l_, float((sa > sb).mean()), float((sa < sb).mean())))
    return out


def main():
    out = {'T1': {}, 'score': {}, 'T2': {}, 'T7': {}}
    D_ = {w: h5n.load(w) for w in ('1min', '3min')}
    print('## T1 control row: fresh builds (r6) vs round-5 builds (r5)')
    print('| member | rows in table 1m / 3m | 1min calls r6 / r5 | 3min calls r6 / r5 | same |')
    print('|---|---|---|---|---|')
    mem = sorted(set(m for c in CANDS.values() for m in c[0]) | set(TB.values()))
    for m in mem:
        cells = []; same = True; ns = []
        for w in ('1min', '3min'):
            a, n = load(PD, m, w); ns.append(n)
            ref = set(load(S + '/r5preds', m, w)[0])
            cells.append('%d / %d' % (len(a), len(ref)))
            same &= set(a) == ref and n == len(D_[w]['ts_utc'])
        print('| %s | %d / %d | %s | %s | %s |' % (m, ns[0], ns[1], cells[0], cells[1], 'yes' if same else 'NO'))
        out['T1'][m] = same

    res = {w: {cid: evaluate(d, w, m, l) for cid, (m, l, _) in CANDS.items()} for w, d in D_.items()}
    print('\n## re-runs')
    print('| id | 1min C/P | 3min C/P | ev 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | run17 1m / 3m | wrong gaps 1m ; 3m | held 1m / 3m | base 1m / 3m | = author |')
    print('|' + '---|' * 11)
    for cid, (m, l, a) in CANDS.items():
        s1, s3 = res['1min'][cid], res['3min'][cid]
        got = (s1['C'], s1['P'], s1['ev'], s1['lead'], s3['C'], s3['P'], s3['ev'], s3['lead'])
        eq = 'yes' if got == tuple(float(x) if i in (3, 7) else x for i, x in enumerate(a)) else 'NO %s' % (a,)
        print('| %s | %d/%d | %d/%d | %d / %d | %g / %g | %.1f / %.1f | %.1f / %.1f | %s ; %s | %d / %d | %.3f / %.3f | %s |' % (
            cid, s1['C'], s1['P'], s3['C'], s3['P'], s1['ev'], s3['ev'], s1['lead'], s3['lead'], s1['lead17'], s3['lead17'],
            s1['run17'], s3['run17'], ' '.join(map(str, s1['wrong_gaps'])) or '-', ' '.join(map(str, s3['wrong_gaps'])) or '-',
            s1['held'], s3['held'], s1['base'], s3['base'], eq))
        out['score'][cid] = {w: {k: v for k, v in res[w][cid].items() if k not in ('Pset',)} for w in res}
    days = sorted(res['1min']['C78']['per_day_h5'])
    print('\n| id | table | ' + ' | '.join(days) + ' |')
    print('|' + '---|' * (len(days) + 2))
    for cid in ('C78', 'C79', 'C47', 'C81', 'C82'):
        for w in ('1min', '3min'):
            pd = res[w][cid]['per_day_h5']
            print('| %s | %s | ' % (cid, w) + ' | '.join('%d/%d' % tuple(pd.get(x, (0, 0))) for x in days) + ' |')

    print('\n## T7 row check against agent10/xc (this round)')
    print('| id | agent10 file | 1min rows mine / his / differ | 3min rows mine / his / differ | same |')
    print('|---|---|---|---|---|')
    X10 = {'C78': 'C78', 'C80': 'U2', 'C79': 'C79', 'C47': 'C47', 'C81': 'C56T', 'C82': 'C12T'}
    for cid, f in X10.items():
        z = json.load(open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10/xc/%s.json' % f))
        cells = []; same = True
        for w in ('1min', '3min'):
            his = set((int(r), k) for r, k in zip(z[w]['rows'], z[w]['kinds']))
            mine = set(res[w][cid]['Pset'])
            dif = len(his ^ mine)
            same &= dif == 0 and z[w]['n'] == len(D_[w]['ts_utc'])
            cells.append('%d / %d / %d' % (len(mine), len(his), dif))
        out['T7'][cid] = same
        print('| %s | xc/%s.json | %s | %s | %s |' % (cid, f, cells[0], cells[1], 'yes' if same else 'NO'))

    print('\n## T2 bootstrap over the 17 events (20,000 draws, seed 3)')
    print('| step | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | draws A < B 1m / 3m | verdict |')
    print('|---|---|---|---|---|')
    idx = np.random.default_rng(3).integers(0, 17, size=(20000, 17))
    pairs = [('C80', 'C78'), ('C78', 'C79'), ('C79', 'C47'), ('C47', 'C81'), ('C81', 'C82'), ('C47', 'C82')]
    for A, B in pairs:
        (g1, e1, l1, p1, q1), (g3, e3, l3, p3, q3) = boot(res, A, B, idx)
        v = 'SETTLED' if p1 >= 0.95 and p3 >= 0.95 else 'OPEN'
        out['T2']['%s > %s' % (A, B)] = [[g1, e1, l1, p1, q1], [g3, e3, l3, p3, q3], v]
        print('| %s > %s | %d / %d / %d ; %d / %d / %d | %.4f / %.4f | %.4f / %.4f | %s |' % (
            A, B, g1, e1, l1, g3, e3, l3, p1, p3, q1, q3, v))

    print('\n## per event: earliest-correct lead (min), 1min / 3min')
    ids = ('C78', 'C80', 'C79', 'C47', 'C81', 'C82')
    print('| # | event | kind | ' + ' | '.join(ids) + ' |')
    print('|' + '---|' * (3 + len(ids)))
    d1 = D_['1min']
    for j in range(17):
        i, kd = d1['ev'][j]
        print('| %d | %s | %s | ' % (j, d1['ts_utc'][i], kd) + ' | '.join(
            '%g / %g' % (res['1min'][c]['per_ev'].get(j, 0), res['3min'][c]['per_ev'].get(j, 0)) for c in ids) + ' |')
    json.dump(out, open(os.path.join(HERE, 'r6_score.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()
