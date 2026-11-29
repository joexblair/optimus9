"""Chat round 4 (agent06): re-run the ids I vote for, reproduce agent05's C78 / C79, and test the same turn-rule fence
part on the other slots (C56, C12, C13).

Sources
  r4/preds_*.json   fresh captures from the authors' own code (r4_capture.py): C1, C52, C65, C12, C13, C16, C41c, C56,
                    C47, and agent10's turn-rule fence part (h10y.ex_rows(rule='turn', dp) filtered by h10x.beyond):
                    T52 = agent10 i52.gen (ws3r ws5r ws10r), T4 = ws3r ws10r ws15r ws30r, T1 = ws3r, T3a = ws3r ws15r
                    ws30r, T3b = ws3r ws30r, T5 = the five lines; '@dp' = the same at another dp; 'B..' = every
                    turn-rule extremum of that set (base)
  r3/preds_*.json   my round-3 captures (same-rows check)
Unions: a (row, kind) pair counts once. C54 = C1 + C16 + C41c. C78 = C54 + T52. C79 = C65 + T4.
Scorer: r1_score.score (a call lasts until the next 50-crossed ws60r-to-oob).
  lead17 = mean over the 17 events of the EARLIEST correct lead (a miss counts 0)
  m17    = mean over the 17 events of the STABLE lead (first row of the unbroken run of right calls ending at the event)
  wrong gaps = gaps (one per event) that hold a wrong call
yes_if for a turn-rule union, set before the run (agent05's round-3 bar): on BOTH tables 0 added wrong calls,
  17 / 17 events kept, no event with a shorter earliest lead than its base id, and lead17 on the lower table above the
  base id's.
Run: python3 -B r4_score.py > r4_score.txt
"""
import glob
import io
import json
import sys

import numpy as np

sys.dont_write_bytecode = True
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06'
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ME)
import r1_score as S  # noqa: E402

sys.path.insert(1, ROOT + '/agent01')
_o = sys.stdout; sys.stdout = io.StringIO()
import h  # noqa: E402  agent01
import h2  # noqa: E402  agent01
import data as D  # noqa: E402
sys.stdout = _o

T = ('1min', '3min')


def jl(p):
    return json.load(open(p))


def load(pat):
    P = {}
    for f in sorted(glob.glob(pat)):
        P.update(jl(f))
    for c in P:
        for k in list(P[c]):
            P[c][k] = [tuple(x) for x in P[c][k]]
    return P


def window_set(k, L):
    t = S.table(k)
    return {(s, kk) for s, kk in L if s in t['row'] and t['d']['in_window'][t['row'][s]]}


def U(*m):
    return {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}


def sc(k, L):
    s = S.score(k, L)
    s['lead17'] = sum(s['_lead1'].values()) / 17.0
    s['wg'] = s['gaps'] - s['clean']
    ao, au = S.table(k)['arm']
    s['unarmed'] = sum(1 for r, kind, j, ok in s['_rows'] if not (ao[r] if kind == 'over77' else au[r]))
    return s


NEW = load(ME + '/r4/preds_*.json')
OLD = load(ME + '/r3/preds_*.json')
OLD.update({c: v for c, v in load(ME + '/r1/preds_*.json').items() if c not in OLD})
NEW['C54'] = U(NEW['C1'], NEW['C16'], NEW['C41c'])
OLD['C54'] = U(OLD['C1'], OLD['C16'], OLD['C41c'])
NEW['C78'] = U(NEW['C54'], NEW['T52'])
NEW['C79'] = U(NEW['C65'], NEW['T4'])
TESTS = {  # union: (base id, turn part)
    'C78': ('C54', 'T52'), 'C79': ('C65', 'T4'), 'C54+T5': ('C54', 'T5'),
    'C56+T1': ('C56', 'T1'), 'C12+T3a': ('C12', 'T3a'), 'C13+T3b': ('C13', 'T3b'), 'C12+T1': ('C12', 'T1'),
    'C13+T1': ('C13', 'T1'),
}
for u, (b, p) in TESTS.items():
    NEW[u] = U(NEW[b], NEW[p])

# ---------------------------------------------------------------- 1. fresh against round 3
print('## 1. Fresh captures (r4) against my round-3 / round-1 captures, (row, kind) pairs in the window')
print()
print('| id | 1min pairs | same as before | 3min pairs | same as before |')
print('|---|---|---|---|---|')
for c in ('C1', 'C16', 'C41c', 'C52', 'C54', 'C65', 'C47', 'C56', 'C12', 'C13'):
    cells = []
    for k in T:
        a, b = window_set(k, NEW[c][k]), window_set(k, OLD[c][k])
        cells += [str(len(a)), 'yes' if a == b else 'NO (%d / %d)' % (len(a - b), len(b - a))]
    print('| %s | %s |' % (c, ' | '.join(cells)))

# ---------------------------------------------------------------- 2. the candidates scored
AUTH = {
    'C54': ((282, 282), (217, 217), (536, 534)), 'C65': ((282, 282), (203, 203), (536, 534)),
    'C47': ((380, 384), (266, 268), (477, 468)), 'C56': ((212, 216), (161, 165), (477, 462)),
    'C12': ((203, 204), (153, 155), (486, 486)), 'C13': ((196, 197), (150, 152), (477, 462)),
    'C78': ((431, 431), (327, 327), (536, 534)), 'C79': ((382, 382), (286, 286), (536, 534)),
}
print()
print('## 2. Scored (one scorer)')
print()
print('| id | table | C/P | author C/P | events | median lead | author median lead | lead17 | m17 | gaps with a wrong | '
      'unarmed calls | days clean |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
ORDER = ('C54', 'C78', 'C54+T5', 'C65', 'C79', 'C47', 'C56', 'C56+T1', 'C12', 'C12+T3a', 'C12+T1', 'C13', 'C13+T3b',
         'C13+T1')
RES = {}
for c in ORDER:
    for ti, k in enumerate(T):
        s = sc(k, NEW[c][k])
        RES[(c, k)] = s
        a = AUTH.get(c)
        print('| %s | %s | %d/%d | %s | %d/17 | %s | %s | %.1f | %.1f | %d | %d | %d/%d |' % (
            c, k, s['C'], s['P'], '%d/%d' % a[ti] if a else '-', s['ev'], s['lead1'], a[2][ti] if a else '-',
            s['lead17'], s['m17'], s['wg'], s['unarmed'], s['days_clean'], s['days_with']))

# ---------------------------------------------------------------- 3. the yes_if test for each union
print()
print('## 3. Turn-rule unions against their base id (yes_if set before the run)')
print()
print('| union | base id | added calls 1m / 3m | added wrong 1m / 3m | events 1m / 3m | longer / shorter earliest lead, '
      '1m ; 3m | lead17 lower table, union vs base | yes_if |')
print('|---|---|---|---|---|---|---|---|')
for u, (b, p) in TESTS.items():
    ok = True
    cells = {}
    for k in T:
        su, sb = RES[(u, k)], RES[(b, k)]
        lo = sum(1 for j in range(17) if su['_lead1'].get(j, 0) > sb['_lead1'].get(j, 0))
        sh = sum(1 for j in range(17) if su['_lead1'].get(j, 0) < sb['_lead1'].get(j, 0))
        add = su['P'] - sb['P']
        addw = (su['P'] - su['C']) - (sb['P'] - sb['C'])
        cells[k] = (add, addw, su['ev'], lo, sh)
        ok &= addw == 0 and su['ev'] == 17 and sh == 0
    lw = min(T, key=lambda k: RES[(u, k)]['lead17'])
    ok &= RES[(u, lw)]['lead17'] > RES[(b, lw)]['lead17']
    print('| %s | %s | %d / %d | %d / %d | %d / %d | %d / %d ; %d / %d | %.1f vs %.1f | %s |' % (
        u, b, cells['1min'][0], cells['3min'][0], cells['1min'][1], cells['3min'][1], cells['1min'][2],
        cells['3min'][2], cells['1min'][3], cells['1min'][4], cells['3min'][3], cells['3min'][4],
        RES[(u, lw)]['lead17'], RES[(b, lw)]['lead17'], 'yes' if ok else 'no'))

# ---------------------------------------------------------------- 4. per-event earliest lead
print()
print('## 4. Earliest-correct lead per event (min), 1min / 3min; events where any column differs')
print()
COLS = ('C54', 'C78', 'C65', 'C79', 'C47', 'C56', 'C56+T1', 'C12', 'C12+T3a')
t1 = S.table('1min')
print('| # | event (1min row) | kind | ' + ' | '.join(COLS) + ' |')
print('|---|---|---|' + '---|' * len(COLS))
for j in range(17):
    vals = [(RES[(c, '1min')]['_lead1'].get(j, 0), RES[(c, '3min')]['_lead1'].get(j, 0)) for c in COLS]
    if len(set(vals)) == 1:
        continue
    print('| %d | %s | %s | %s |' % (j, t1['d']['ts_utc'][t1['ei'][j]], t1['ek'][j],
                                     ' | '.join('%d / %d' % v for v in vals)))

# ---------------------------------------------------------------- 5. dp sweep
print()
print('## 5. dp sweep of the turn part (agent10 dp 10): union C/P and lead17, 1min / 3min')
print()
print('| union | dp | 1min C/P | 3min C/P | events | lead17 1m / 3m | gaps with a wrong 1m / 3m |')
print('|---|---|---|---|---|---|---|')
for u, (b, p) in (('C78', ('C54', 'T52')), ('C79', ('C65', 'T4')), ('C56+T1', ('C56', 'T1')),
                  ('C12+T3a', ('C12', 'T3a'))):
    for dp in (5, 7.5, 10, 12.5, 15, 20):
        part = p if dp == 10 else '%s@%g' % (p, dp)
        L = U(NEW[b], NEW[part])
        s1, s3 = sc('1min', L['1min']), sc('3min', L['3min'])
        print('| %s | %g | %d/%d | %d/%d | %d / %d | %.1f / %.1f | %d / %d |' % (
            u, dp, s1['C'], s1['P'], s3['C'], s3['P'], s1['ev'], s3['ev'], s1['lead17'], s3['lead17'], s1['wg'],
            s3['wg']))

# ---------------------------------------------------------------- 6. causal cut on the turn parts
print()
print('## 6. Cut test: the turn part rebuilt on a table cut at row c gives the same calls at rows <= c')
sys.path.insert(0, ROOT + '/agent10')
_o = sys.stdout; sys.stdout = io.StringIO()
import h10  # noqa: E402
import h10x as X  # noqa: E402
import h10y as Y  # noqa: E402
sys.stdout = _o
print()
print('| part | table | cuts | cuts with a changed call |')
print('|---|---|---|---|')
for name, lines in (('T52', X.FAST), ('T4', ('ws3r', 'ws10r', 'ws15r', 'ws30r')), ('T1', ('ws3r',)),
                    ('T3a', ('ws3r', 'ws15r', 'ws30r'))):
    for k in T:
        _o = sys.stdout; sys.stdout = io.StringIO()
        d = h10.load(k)
        sys.stdout = _o
        n = len(d['ws60r'])
        i, kk, r, v, l = Y.ex_rows(d, tuple(lines), rule='turn')
        m = X.beyond(d, i, kk)
        full = {(int(a), int(b)) for a, b in zip(i[m], kk[m])}
        bad = 0
        cuts = np.linspace(int(n * 0.1), n - 2, 12).astype(int)
        for c in cuts:
            dc = {key: (val[:c + 1] if hasattr(val, '__len__') and not isinstance(val, str) and len(val) == n else val)
                  for key, val in d.items()}
            i2, k2, r2, v2, l2 = Y.ex_rows(dc, tuple(lines), rule='turn')
            m2 = X.beyond(dc, i2, k2)
            cut = {(int(a), int(b)) for a, b in zip(i2[m2], k2[m2])}
            if cut != {x for x in full if x[0] <= c}:
                bad += 1
        print('| %s | %s | %d | %d |' % (name, k, len(cuts), bad))

# ---------------------------------------------------------------- 7. base at level
print()
print('## 7. Base at ws60r level (union of the members\' base rows, D.base_at_level, level split only)')
a4 = {c: jl(ROOT + '/agent04/chat1/preds/%s.json' % c) for c in ('C1', 'C16', 'C41c')}
print()
print('| id | table | base rows scored | base C/P | above 50 | below 50 | base at level | candidate C/P |')
print('|---|---|---|---|---|---|---|---|')
for k in T:
    d1 = h2.load(k) if False else None
    _o = sys.stdout; sys.stdout = io.StringIO()
    d1 = h2.load(k)
    b52 = {(str(d1['ts_utc'][t]), 'over77' if kk == 'trough' else 'under23') if kk in ('trough', 'peak')
           else (str(d1['ts_utc'][t]), kk)
           for L in ('ws3r', 'ws10r', 'ws15r', 'ws30r') for t, kk in h.allext(d1, L)}
    sys.stdout = _o
    bas = {
        'C54': set().union(*[{tuple(p[:2]) for p in a4[c]['b' + k]} for c in a4]),
        'C65': b52 | {tuple(p[:2]) for p in a4['C41c']['b' + k]},
    }
    bas['C78'] = bas['C54'] | set(NEW['BT52'][k])
    bas['C79'] = bas['C65'] | set(NEW['BT4'][k])
    t = S.table(k)
    d, ei, ek = t['d'], t['ei'], t['ek']
    for cid in ('C54', 'C78', 'C65', 'C79'):
        br, bo = [], []
        for s, kind in sorted(bas[cid]):
            r = t['row'].get(s)
            if r is None or not d['in_window'][r]:
                continue
            j = int(np.searchsorted(ei, r, side='right'))
            if j < len(ei):
                br.append(r); bo.append(ek[j] == kind)
        s = RES[(cid, k)]
        ir = [r for r, _, _, _ in s['_rows']]
        lv, per = D.base_at_level(d, br, bo, ir)
        print('| %s | %s | %d | %d/%d | %d/%d | %d/%d | %.3f | %d/%d |' % (
            cid, k, len(br), sum(bo), len(bo), per[1][0], per[1][1], per[0][0], per[0][1], lv, s['C'], s['P']))

# ---------------------------------------------------------------- 8. per day
print()
print('## 8. Per day C/P')
print()
print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
print('|---|---|' + '---|' * 7)
for c in ('C78', 'C79', 'C47', 'C56', 'C12', 'C56+T1', 'C12+T3a'):
    for k in T:
        s = RES[(c, k)]
        print('| %s | %s | ' % (c, k) + ' | '.join('%d/%d' % tuple(s['per_day'][x]) for x in S.DAYS) + ' |')

# ---------------------------------------------------------------- 9. wrong rows
print()
print('## 9. Wrong calls (row, kind -> event), per id')
print()
print('| id | table | wrong calls |')
print('|---|---|---|')
for c in ('C47', 'C56', 'C56+T1', 'C12', 'C12+T3a', 'C13'):
    for k in T:
        t = S.table(k)
        w = ['%s %s' % (t['d']['ts_utc'][r], kind) for r, kind, j, ok in RES[(c, k)]['_rows'] if not ok]
        print('| %s | %s | %s |' % (c, k, '; '.join(w) or '-'))
