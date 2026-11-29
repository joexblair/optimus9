"""scribe run: (1) every member of the voted top 5, my own build from the rule text against a fresh run of its
author's code (fresh2/, built in my scratch copy of the tree with caches re-read from the DB); (2) my scores of the
five candidates on both tables, overall and per day, with the base rate beside them. Writes results.json."""
import json
import os

import numpy as np

import mine as M
import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
FR = os.path.join(HERE, 'fresh2')
T52, T4, T3, T3q = 'A10i52', 'A10i52L:ws3r,ws10r,ws15r,ws30r', 'A10i52L:ws3r', 'A10i52L:ws3r,ws15r,ws30r'
MEMBERS = {
    'C1': M.m_C1, 'C16': M.m_C16, 'C41c': M.m_C41c, 'A01NEW2': M.m_C52, 'C47': M.m_C47, 'C48c4': M.m_C56,
    'C12': M.m_C12, T52: lambda d: M.m_turn(d, ('ws3r', 'ws5r', 'ws10r')),
    T4: lambda d: M.m_turn(d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')), T3: lambda d: M.m_turn(d, ('ws3r',)),
    T3q: lambda d: M.m_turn(d, ('ws3r', 'ws15r', 'ws30r')),
}
CAND_MEMBERS = {'C78': ('C1', 'C16', 'C41c', T52), 'C79': ('A01NEW2', 'C41c', T4), 'C47': ('C47',),
                'C81': ('C48c4', T3), 'C82': ('C12', T3q)}
AUTHOR = {  # the author's numbers from the candidate list: 1min C, P, ev, lead ; 3min C, P, ev, lead
    'C78': (431, 431, 17, 536, 327, 327, 17, 534), 'C79': (382, 382, 17, 536, 286, 286, 17, 534),
    'C47': (380, 384, 17, 477, 266, 268, 17, 468), 'C81': (279, 283, 17, 477, 221, 225, 17, 468),
    'C82': (327, 328, 17, 486, 251, 253, 17, 486)}


def author_rows(name, k, d):
    z = json.loads(open(os.path.join(FR, name + '.out')).read().split('@@JSON@@', 1)[1])[k]
    assert z['n'] == d['n'] and z['ts0'] == int(d['ts_ms'][0])
    return {(int(a), b) for a, b in z['P']}


def inw(d, P):
    return {p for p in P if d['in_window'][p[0]]}


def main():
    out = {'members': {}, 'cands': {}, 'c12_literal': {}}
    print('## 1. members: my build from the rule text vs a fresh run of the author\'s code (in-window calls)')
    print('| member | table | mine | author | only mine | only author |')
    print('|---|---|---|---|---|---|')
    mine_rows = {}
    for k in ('1min', '3min'):
        d = M.get(k)
        mine_rows[k] = {}
        for name, f in MEMBERS.items():
            a, m = inw(d, author_rows(name, k, d)), inw(d, f(d))
            mine_rows[k][name] = m
            om, oa = sorted(m - a), sorted(a - m)
            print('| %s | %s | %d | %d | %s | %s |' % (name, k, len(m), len(a),
                  ', '.join('%s %s' % (d['ts_utc'][r], q) for r, q in om) or '0',
                  ', '.join('%s %s' % (d['ts_utc'][r], q) for r, q in oa) or '0'))
            out['members']['%s|%s' % (name, k)] = [len(m), len(a), len(om), len(oa)]

    print('\n## 2. candidates: my union vs the author union, then my scores')
    res = {}
    for k in ('1min', '3min'):
        d = M.get(k)
        res[k] = {}
        for cid, mem in CAND_MEMBERS.items():
            P = set().union(*[mine_rows[k][m] for m in mem])
            A = set().union(*[inw(d, author_rows(m, k, d)) for m in mem])
            Pc = inw(d, M.CANDS[cid](d))
            assert Pc == P, cid
            S = M.score(d, P)
            Bset = inw(d, M.BASES[cid](d))
            B = M.score(d, Bset)
            rate, per, pdays, held = M.base_rate(d, B, S)
            # per (kind, level) cell rate, for reference
            bk = np.array([q for r, q in sorted({(int(r), q) for r, q in Bset}) if M.np.searchsorted(d['ev_i'], r, 'right') < len(d['ev_i'])])
            ik = np.array([q for r, q in sorted(P) if M.np.searchsorted(d['ev_i'], r, 'right') < len(d['ev_i'])])
            cell = M.rate_cells(d, B['_rows'], B['_ok'], bk, S['_rows'], ik)
            res[k][cid] = dict(S=S, B=B, rate=rate, per=per, pdays=pdays, held=held, cell=cell,
                               same_as_author=(P == A), n_author=len(A))
    print('| id | table | rows = author | C/P | pending | events | median lead | lead17 | wrong gaps | days held | base (D.base_at_level) | base rows above50 / below50 | base per kind+level | author C/P, ev, lead |')
    print('|' + '---|' * 14)
    for cid in CAND_MEMBERS:
        for j, k in enumerate(('1min', '3min')):
            r = res[k][cid]; S = r['S']; a = AUTHOR[cid][4 * j:4 * j + 4]
            d = M.get(k)
            wg = ', '.join(d['ts_utc'][d['ev_i'][g]] for g in S['wrong_gaps']) or 'none'
            print('| %s | %s | %s | %d/%d | %d | %d/17 | %g | %.1f | %s | %d/7 | %.3f | %d/%d ; %d/%d | %.3f | %d/%d, %d, %d |' % (
                cid, k, 'yes' if r['same_as_author'] else 'NO', S['C'], S['P'], S['pending'], S['ev'], S['median_lead'],
                S['lead17'], wg, r['held'], r['rate'], r['per'][1][0], r['per'][1][1], r['per'][0][0], r['per'][0][1],
                r['cell'], a[0], a[1], a[2], a[3]))
            out['cands']['%s|%s' % (cid, k)] = {
                'C': S['C'], 'P': S['P'], 'pending': S['pending'], 'ev': S['ev'], 'median_lead': S['median_lead'],
                'lead17': round(S['lead17'], 1), 'wrong_gaps': [d['ts_utc'][d['ev_i'][g]] for g in S['wrong_gaps']],
                'held': r['held'], 'base': round(r['rate'], 3), 'base_per': {str(L): r['per'][L] for L in (1, 0)},
                'base_cell': round(r['cell'], 3), 'per_day': S['per_day'],
                'base_day': {x: (None if v is None else round(v, 3)) for x, v in r['pdays'].items()},
                'first': {d['ts_utc'][d['ev_i'][j_]]: v for j_, v in S['first'].items()},
                'rows_equal_author': r['same_as_author']}

    print('\n## 3. per day: C/P (base at level that day)')
    print('| id | table | ' + ' | '.join(M.DAYS) + ' |')
    print('|' + '---|' * 9)
    for cid in CAND_MEMBERS:
        for k in ('1min', '3min'):
            r = res[k][cid]
            print('| %s | %s | ' % (cid, k) + ' | '.join('%d/%d (%.3f)' % (*r['S']['per_day'][x], r['pdays'][x])
                                                         if r['pdays'][x] is not None else '0/0 (-)' for x in M.DAYS) + ' |')

    print('\n## 4. per event: earliest-correct lead (min), 1min / 3min')
    d1, d3 = M.get('1min'), M.get('3min')
    print('| # | event 1min | event 3min | kind | ' + ' | '.join(CAND_MEMBERS) + ' |')
    print('|' + '---|' * (4 + len(CAND_MEMBERS)))
    for j in range(17):
        print('| %d | %s | %s | %s | ' % (j + 1, d1['ts_utc'][d1['ev_i'][j]], d3['ts_utc'][d3['ev_i'][j]], d1['ev_k'][j]) +
              ' | '.join('%s / %s' % (('%g' % res['1min'][c]['S']['first'][j]) if j in res['1min'][c]['S']['first'] else '-',
                                      ('%g' % res['3min'][c]['S']['first'][j]) if j in res['3min'][c]['S']['first'] else '-')
                         for c in CAND_MEMBERS) + ' |')

    print('\n## 5. C12 seam hold read literally (10 min = 4 rows on 3min) instead of the script\'s 3 rows')
    d = M.get('3min')
    P = inw(d, M.m_C12(d, 'literal')) | mine_rows['3min'][T3q]
    S = M.score(d, P); B = M.score(d, inw(d, M.BASES['C82'](d)))
    rate, per, pdays, held = M.base_rate(d, B, S)
    print('| id | table | C/P | events | median lead | lead17 | days held | base |')
    print('|---|---|---|---|---|---|---|---|')
    print('| C82 literal | 3min | %d/%d | %d/17 | %g | %.1f | %d/7 | %.3f |' % (S['C'], S['P'], S['ev'], S['median_lead'],
                                                                         S['lead17'], held, rate))
    out['c12_literal'] = {'C': S['C'], 'P': S['P'], 'ev': S['ev'], 'median_lead': S['median_lead'],
                          'lead17': round(S['lead17'], 1), 'held': held, 'base': round(rate, 3),
                          'per_day': S['per_day'], 'c12_rows_literal': len(inw(d, M.m_C12(d, 'literal'))),
                          'c12_rows_script': len(mine_rows['3min']['C12'])}
    json.dump(out, open(os.path.join(HERE, 'results.json'), 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
