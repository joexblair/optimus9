"""round 4 (agent05): fresh re-runs of the vote set, plus three tests.

python3 -B r4_score.py   -> tables on stdout, r4_score.json
Builds: bash r4_run.sh (fresh scratch copy a05/tree4, every member from its author's own builder) -> a05/r4preds.
Scorer and base = r2_score.evaluate (r1_score.score; D.base_at_level on every close50 extremum of the trigger lines,
plus every turn-rule extremum of the turn part's lines for the unions that hold a turn part).

Tests (each bar set here, before the run):
  T1 control row: every fresh member equals its round-3 build (a05/r3preds), row for row, both tables.
  T2 bootstrap over the 17 events (agent03's method: 20,000 draws with replacement, seed 3, the same draws for every
     pair; per draw the sum of the earliest-correct lead, a miss = 0). A step A > B is SETTLED when A > B in >= 95% of
     draws on both tables.
  T3 armed-only: drop every call whose kind is not armed at its row (over77 armed = ws60r has been under 50 at some row
     since its last cross over 77; under23 armed = ws60r has been over 50 since its last cross under 23; every cross,
     rows from the table's first row; armed when there is no earlier cross). Re-rank the six-line and the five-line
     slots on the shared rule (events lower table -> gaps with a wrong -> lead17 lower table).
  T4 the turn-rule fence part (agent10 i52 rule, dp 10) on ws3r alone, added to C56 and to C12 (their trigger line).
     yes_if: on both tables the wrong-call count is not above the base id's, 17 / 17 events, the earliest-correct lead
     is >= the base id's on every event, and lead17 on the lower table is above the base id's.
  T5 the ceiling: per event, the gap length (previous event -> event; window open for the first). No call can lead by
     more, because a call made before the previous event points at that event.
"""
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
HERE = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05'
sys.path.insert(0, HERE)
S = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05'
sys.argv = sys.argv[:1] + [S + '/r4preds']
import r2_score as R  # noqa: E402
import r1_score as RS  # noqa: E402
import h5  # noqa: E402
import h5n  # noqa: E402
import data as D  # noqa: E402

L5, L4 = R.L5, R.L4
T52, T4L, T3 = 'A10i52', 'A10i52L:ws3r,ws10r,ws15r,ws30r', 'A10i52L:ws3r'
TB = {T52: 'A10turnbase:ws3r,ws5r,ws10r', T4L: 'A10turnbase:ws3r,ws10r,ws15r,ws30r', T3: 'A10turnbase:ws3r'}
# id -> (members, trigger lines, author's numbers 1min C, P, ev, lead ; 3min C, P, ev, lead)
CANDS = {
    'C78': (('C1', 'C16', 'C41c', T52), L5, (431, 431, 17, 536, 327, 327, 17, 534)),
    'C79': (('A01NEW2', 'C41c', T4L), L4, (382, 382, 17, 536, 286, 286, 17, 534)),
    'C54': (('C1', 'C16', 'C41c'), L5, (282, 282, 17, 536, 217, 217, 17, 534)),
    'C65': (('C65a01',), L4, (282, 282, 17, 536, 203, 203, 17, 534)),
    'C65 (C52 + C41c build)': (('A01NEW2', 'C41c'), L4, (282, 282, 17, 536, 203, 203, 17, 534)),
    'C47': (('C47',), ('ws3r', 'ws5r', 'ws10r'), (380, 384, 17, 477, 266, 268, 17, 468)),
    'C56': (('C48c4',), ('ws3r',), (212, 216, 17, 477, 161, 165, 17, 462)),
    'C59': (('C48c8',), ('ws3r',), (212, 216, 17, 477, 161, 165, 17, 462)),
    'C12': (('C12',), ('ws3r',), (203, 204, 17, 486, 153, 155, 17, 486)),
    'C13': (('C13',), ('ws3r',), (196, 197, 17, 477, 150, 152, 17, 462)),
    'C53': (('C53',), L5, (314, 314, 17, 477, 230, 230, 17, 465)),
    'C56 + turn ws3r': (('C48c4', T3), ('ws3r',), None),
    'C12 + turn ws3r': (('C12', T3), ('ws3r',), None),
}
R.CANDS.clear()
R.CANDS.update(CANDS)


def load(pd, name, w):
    return [(int(a), b) for a, b in json.loads(open(os.path.join(pd, name + '.out')).read().split('@@JSON@@', 1)[1])[w]['P']]


def armed(d):
    """armed[kind][t] per the T3 rule (every ws60r cross, from the table's first row)."""
    w = d['ws60r']; n = len(w)
    a_o = np.ones(n, bool); a_u = np.ones(n, bool)
    so = su = True                       # armed state; no earlier cross = armed
    for t in range(n):
        if t > 0 and w[t - 1] <= 77 < w[t]:
            so = False
        if t > 0 and w[t - 1] >= 23 > w[t]:
            su = False
        if w[t] < 50:
            so = True
        if w[t] > 50:
            su = True
        a_o[t] = so; a_u[t] = su
    return {'over77': a_o, 'under23': a_u}


def evaluate(d, w, members, lines, keep=None):
    P = sorted(set(p for m in members for p in load(S + '/r4preds', m, w)))
    if keep is not None:
        P = [p for p in P if keep(p)]
    s = RS.score(d, P)
    base = [p for L in lines for p in h5.to_preds(h5.extrema(d, L))]
    for m in members:
        if m in TB:
            base += load(S + '/r4preds', TB[m], w)
    base = sorted(set(base))
    b = h5n.score(d, base); r = h5n.score(d, P)
    rate, per = D.base_at_level(d, b['_rows'], b['_ok'], r['_rows'])
    held = sum(1 for c, p in r['per_day'].values() if p and c / p > rate)
    s.update(held=held, base=round(float(rate), 3), per_day_h5=r['per_day'], Pset=P)
    return s


def main():
    out = {'T1': {}, 'score': {}, 'T2': {}, 'T3': {}, 'T4': {}, 'T5': {}}
    print('## T1 control row: fresh builds vs round-3 builds')
    print('| member | 1min rows r4 / r3 | 3min rows r4 / r3 | same |')
    print('|---|---|---|---|')
    mem = sorted(set(m for c in CANDS.values() for m in c[0]) | set(TB.values()))
    for m in mem:
        cells = []; same = True
        for w in ('1min', '3min'):
            a = set(load(S + '/r4preds', m, w))
            p3 = os.path.join(S, 'r3preds', m + '.out')
            b = set(load(S + '/r3preds', m, w)) if os.path.exists(p3) else None
            cells.append('%d / %s' % (len(a), '-' if b is None else len(b)))
            same &= b is not None and a == b
        print('| %s | %s | %s | %s |' % (m, cells[0], cells[1], 'yes' if same else 'NO / not built in r3'))
        out['T1'][m] = same

    res = {}
    D_ = {w: h5n.load(w) for w in ('1min', '3min')}
    for w, d in D_.items():
        res[w] = {cid: evaluate(d, w, m, l) for cid, (m, l, _) in CANDS.items()}
    print('\n## re-runs')
    print('| id | 1min C/P | 3min C/P | ev 1m / 3m | median lead 1m / 3m | lead17 1m / 3m | run17 1m / 3m | wrong gaps 1m ; 3m | held 1m / 3m | base 1m / 3m | = author |')
    print('|' + '---|' * 11)
    for cid, (m, l, a) in CANDS.items():
        s1, s3 = res['1min'][cid], res['3min'][cid]
        eq = '(no id)' if a is None else ('yes' if (s1['C'], s1['P'], s1['ev'], s1['lead'], s3['C'], s3['P'], s3['ev'], s3['lead']) ==
                                          tuple(float(x) if i in (3, 7) else x for i, x in enumerate(a)) else 'NO %s' % (a,))
        print('| %s | %d/%d | %d/%d | %d / %d | %g / %g | %.1f / %.1f | %.1f / %.1f | %s ; %s | %d / %d | %.3f / %.3f | %s |' % (
            cid, s1['C'], s1['P'], s3['C'], s3['P'], s1['ev'], s3['ev'], s1['lead'], s3['lead'], s1['lead17'], s3['lead17'],
            s1['run17'], s3['run17'], ' '.join(map(str, s1['wrong_gaps'])) or '-', ' '.join(map(str, s3['wrong_gaps'])) or '-',
            s1['held'], s3['held'], s1['base'], s3['base'], eq))
        out['score'][cid] = {w: {k: v for k, v in res[w][cid].items() if k not in ('Pset',)} for w in res}
    days = sorted(res['1min']['C78']['per_day_h5'])
    print('\n| id | table | ' + ' | '.join(days) + ' |')
    print('|' + '---|' * (len(days) + 2))
    for cid in ('C78', 'C79', 'C54', 'C65', 'C47', 'C56', 'C12'):
        for w in ('1min', '3min'):
            pd = res[w][cid]['per_day_h5']
            print('| %s | %s | ' % (cid, w) + ' | '.join('%d/%d' % tuple(pd.get(x, (0, 0))) for x in days) + ' |')
    for w in ('1min', '3min'):
        a = set(map(tuple, res[w]['C65']['Pset'])); b = set(map(tuple, res[w]['C65 (C52 + C41c build)']['Pset']))
        c = set(map(tuple, res[w]['C56']['Pset'])); e = set(map(tuple, res[w]['C59']['Pset']))
        print('%s: C65 (agent01 script) vs C52 + C41c: %d / %d, same %s | C56 vs C59: %d / %d, same %s' % (
            w, len(a), len(b), a == b, len(c), len(e), c == e))

    # T2 bootstrap
    print('\n## T2 bootstrap over the 17 events (20,000 draws, seed 3)')
    print('| step | table | events A > B / = / A < B | draws A > B | draws A < B | verdict |')
    print('|---|---|---|---|---|---|')
    rng = np.random.default_rng(3)
    idx = rng.integers(0, 17, size=(20000, 17))
    pairs = [('C78', 'C54'), ('C79', 'C65'), ('C78', 'C79'), ('C79', 'C47'), ('C54', 'C65'),
             ('C56 + turn ws3r', 'C56'), ('C12 + turn ws3r', 'C12')]
    for A, B in pairs:
        vs = []
        for w in ('1min', '3min'):
            la = np.array([res[w][A]['per_ev'].get(j, 0.0) for j in range(17)])
            lb = np.array([res[w][B]['per_ev'].get(j, 0.0) for j in range(17)])
            g, e, l_ = int((la > lb).sum()), int((la == lb).sum()), int((la < lb).sum())
            sa, sb = la[idx].sum(1), lb[idx].sum(1)
            pg, pl = float((sa > sb).mean()), float((sa < sb).mean())
            vs.append(pg >= 0.95)
            out['T2']['%s > %s %s' % (A, B, w)] = [g, e, l_, pg, pl]
            print('| %s > %s | %s | %d / %d / %d | %.4f | %.4f | %s |' % (A, B, w, g, e, l_, pg, pl, '' if w == '1min' else
                                                                       ('SETTLED' if all(vs) else 'OPEN')))

    # T3 armed-only
    print('\n## T3 armed-only (every unarmed call dropped)')
    print('| id | unarmed calls 1m / 3m | 1min C/P | 3min C/P | ev 1m / 3m | wrong gaps 1m ; 3m | lead17 1m / 3m |')
    print('|---|---|---|---|---|---|---|')
    for cid in ('C78', 'C79', 'C54', 'C65', 'C53', 'C47', 'C56', 'C12'):
        m, l, _ = CANDS[cid]
        row = []
        for w, d in D_.items():
            A = armed(d)
            s = evaluate(d, w, m, l, keep=lambda p: A[p[1]][p[0]])
            nun = len([p for p in res[w][cid]['Pset'] if not A[p[1]][p[0]] and p[0] >= d['w0']])
            row.append((nun, s))
            out['T3'][cid + ' ' + w] = {k: v for k, v in s.items() if k != 'Pset'}
        print('| %s | %d / %d | %d/%d | %d/%d | %d / %d | %s ; %s | %.1f / %.1f |' % (
            cid, row[0][0], row[1][0], row[0][1]['C'], row[0][1]['P'], row[1][1]['C'], row[1][1]['P'], row[0][1]['ev'],
            row[1][1]['ev'], ' '.join(map(str, row[0][1]['wrong_gaps'])) or '-', ' '.join(map(str, row[1][1]['wrong_gaps'])) or '-',
            row[0][1]['lead17'], row[1][1]['lead17']))
    for w, d in D_.items():
        A = armed(d)
        un = [(str(d['ts_utc'][k]), kd) for k, kd in load(S + '/r4preds', 'C41c', w) if not A[kd][k] and k >= d['w0']]
        print('%s unarmed C41c calls: %s' % (w, un))
        for m in ('C1', 'A01NEW2'):
            bad = [k for k, kd in load(S + '/r4preds', m, w) if not A[kd][k]]
            print('%s check: %s calls not armed by my rule: %d (agent01 arms every one)' % (w, m, len(bad)))

    # T4 turn on ws3r for C56 / C12
    print('\n## T4 turn rule on ws3r added to C56 and C12')
    print('| union | base id | wrong calls 1m / 3m (base) | ev 1m / 3m | longer / shorter events 1m ; 3m | lead17 1m / 3m (base) | yes_if |')
    print('|---|---|---|---|---|---|---|')
    for U, B in (('C56 + turn ws3r', 'C56'), ('C12 + turn ws3r', 'C12')):
        ok = True; c = {}
        for w in ('1min', '3min'):
            u, z = res[w][U], res[w][B]
            lo = sum(1 for j in range(17) if u['per_ev'].get(j, 0) > z['per_ev'].get(j, 0))
            sh = sum(1 for j in range(17) if u['per_ev'].get(j, 0) < z['per_ev'].get(j, 0))
            c[w] = (u['P'] - u['C'], z['P'] - z['C'], u['ev'], lo, sh)
            ok &= (u['P'] - u['C']) <= (z['P'] - z['C']) and u['ev'] == 17 and sh == 0
        lw = min(('1min', '3min'), key=lambda w: res[w][U]['lead17'])
        ok &= res[lw][U]['lead17'] > res[lw][B]['lead17']
        out['T4'][U] = ok
        print('| %s | %s | %d (%d) / %d (%d) | %d / %d | %d / %d ; %d / %d | %.1f (%.1f) / %.1f (%.1f) | %s |' % (
            U, B, c['1min'][0], c['1min'][1], c['3min'][0], c['3min'][1], c['1min'][2], c['3min'][2], c['1min'][3],
            c['1min'][4], c['3min'][3], c['3min'][4], res['1min'][U]['lead17'], res['1min'][B]['lead17'],
            res['3min'][U]['lead17'], res['3min'][B]['lead17'], 'yes' if ok else 'no'))

    # per-event table + T5 ceiling
    print('\n## per event: earliest-correct lead (min), 1min / 3min, and the ceiling (gap length)')
    ids = ('C78', 'C54', 'C79', 'C65', 'C47', 'C56', 'C56 + turn ws3r', 'C12', 'C12 + turn ws3r')
    print('| # | event | kind | gap length | ' + ' | '.join(ids) + ' |')
    print('|' + '---|' * (4 + len(ids)))
    G = {w: RS.gaps_of(D_[w]) for w in D_}
    for j in range(17):
        d1 = D_['1min']
        i, kd = d1['ev'][j]
        cells = ['%g / %g' % (res['1min'][c]['per_ev'].get(j, 0), res['3min'][c]['per_ev'].get(j, 0)) for c in ids]
        print('| %d | %s | %s | %.0f / %.0f | ' % (j, d1['ts_utc'][i], kd, G['1min'][j][2], G['3min'][j][2]) + ' | '.join(cells) + ' |')
        out['T5'][j] = [G['1min'][j][2], G['3min'][j][2]]
    for w in ('1min', '3min'):
        print('%s: mean gap length (ceiling of lead17) %.1f' % (w, float(np.mean([g[2] for g in G[w]]))))
    json.dump(out, open(os.path.join(HERE, 'r4_score.json'), 'w'), indent=0, default=str)


if __name__ == '__main__':
    main()
