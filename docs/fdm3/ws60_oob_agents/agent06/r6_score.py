"""Chat round 6 (agent06): copy of r5_score.py. Fresh captures r6/ against r5/, every id I vote for re-scored,
copies, tests S / F / D, base, per day, wrong calls, plus section 10 (per-event earliest lead of the voted five).

Sources
  r6/preds_*.json  fresh captures from the authors' own code (r6_capture.py = r5_capture.py writing to r6/)
  r5/preds_*.json  my round-5 captures (same-rows check)
  other agents' stored row files (copies check only; never written to)
Ids (round-4 list):
  C54 = C1 + C16 + C41c        C78 = C54 + T52 (agent10 i52.gen: turn rule on ws3r ws5r ws10r)
  C80 = C54 + T5 (turn rule on all five lines)     C79 = C65 + T4 (turn rule on ws3r ws10r ws15r ws30r)
  C81 = C56 + T1 (turn rule on ws3r)               C82 = C12 + T3a (turn rule on ws3r ws15r ws30r)
  C89 = C12 + T1                                   C47 = agent10 i58.gen
  turn rule = agent10 h10y.ex_rows(d, lines, rule='turn', dp=10) filtered by h10x.beyond (ws60r < 23 for a trough,
  > 77 for a peak at the known row)
Scorer: r1_score.score; a call lasts until the next 50-crossed ws60r-to-oob. lead17 = mean over the 17 events of the
EARLIEST correct lead (a miss counts 0). m17 = the same from the first row of the unbroken run of right calls that ends
at the event. wrong gaps = gaps (one per event) holding a wrong call. "lower" = the table with the lower value.

Tests, with the bar set before the run:
  S (event bootstrap, agent03's method): resample the 17 events with replacement, 20,000 draws, seed 3, on the
    per-event earliest-correct lead. A step "A over B" is SETTLED when A's mean > B's in >= 95% of draws on BOTH
    tables and A has no more wrong gaps than B. Expected before the run: C81 > C56, C82 > C12, C82 > C89, C89 > C12
    settled; C80 > C78 open (one 3min event).
  F (folds): leave one event out (17 folds) and leave one day out (7 folds, the events whose 1min row falls on that
    day). In each fold the slot is picked by the shared rule: events on the lower table, then wrong gaps (1min +
    3min), then lead17 on the lower table, then the lower id. Count the folds each id wins.
  D (dp): the turn part at dp 5, 7.5, 10, 12.5, 15, 20, both members of each split at the same dp: events where A is
    shorter than B, and lead17 on the lower table.
Run: python3 -B r6_score.py > r6_score.txt
"""
import datetime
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

sys.path.insert(1, ROOT + '/agent10')
_o = sys.stdout; sys.stdout = io.StringIO()
import h10  # noqa: E402
import h10y as Y  # noqa: E402
import data as D  # noqa: E402
sys.stdout = _o
T = ('1min', '3min')
DP = (5, 7.5, 10, 12.5, 15, 20)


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


def U(*m):
    return {k: sorted({tuple(p) for x in m for p in x[k]}) for k in T}


def window_set(k, L):
    t = S.table(k)
    return {(s, kk) for s, kk in L if s in t['row'] and t['d']['in_window'][t['row'][s]]}


def sc(k, L):
    s = S.score(k, L)
    s['lead17'] = sum(s['_lead1'].values()) / 17.0
    s['wg'] = s['gaps'] - s['clean']
    ao, au = S.table(k)['arm']
    s['unarmed'] = sum(1 for r, kind, j, ok in s['_rows'] if not (ao[r] if kind == 'over77' else au[r]))
    return s


NEW = load(ME + '/r6/preds_*.json')
OLD = load(ME + '/r5/preds_*.json')


def part(p, dp=10):
    return NEW[p if dp == 10 else '%s@%g' % (p, dp)]


def build(cid, dp=10):
    C54 = U(NEW['C1'], NEW['C16'], NEW['C41c'])
    return {'C54': lambda: C54, 'C78': lambda: U(C54, part('T52', dp)), 'C80': lambda: U(C54, part('T5', dp)),
            'C65': lambda: NEW['C65'], 'C79': lambda: U(NEW['C65'], part('T4', dp)), 'C47': lambda: NEW['C47'],
            'C56': lambda: NEW['C56'], 'C81': lambda: U(NEW['C56'], part('T1', dp)), 'C12': lambda: NEW['C12'],
            'C82': lambda: U(NEW['C12'], part('T3a', dp)), 'C89': lambda: U(NEW['C12'], part('T1', dp))}[cid]()


IDS = ('C78', 'C80', 'C79', 'C47', 'C56', 'C81', 'C12', 'C82', 'C89')
L = {c: build(c) for c in IDS + ('C54', 'C65')}
RES = {(c, k): sc(k, L[c][k]) for c in L for k in T}

# ---------------------------------------------------------------- 1. fresh against round 4
print('## 1. Fresh captures (r6) against my round-5 captures, (row, kind) pairs in the window')
print()
print('| member / part | 1min pairs | same as round 5 | 3min pairs | same as round 5 |')
print('|---|---|---|---|---|')
for c in ('C1', 'C16', 'C41c', 'C52', 'C65', 'C47', 'C56', 'C12', 'T52', 'T4', 'T5', 'T1', 'T3a'):
    cells = []
    for k in T:
        a, b = window_set(k, NEW[c][k]), window_set(k, OLD[c][k])
        cells += [str(len(a)), 'yes' if a == b else 'NO (%d / %d)' % (len(a - b), len(b - a))]
    print('| %s | %s |' % (c, ' | '.join(cells)))
nd = sum(1 for c in NEW for k in T if c in OLD and window_set(k, NEW[c][k]) != window_set(k, OLD[c][k]))
print()
print('All %d captured parts (incl. every dp variant and turn base): %d (part, table) cells differ from round 5.' % (
    sum(1 for c in NEW if c in OLD), nd))

# ---------------------------------------------------------------- 2. scored
AUTH = {
    'C78': ((431, 431), (327, 327), (536, 534)), 'C80': ((464, 464), (345, 345), (536, 534)),
    'C79': ((382, 382), (286, 286), (536, 534)), 'C47': ((380, 384), (266, 268), (477, 468)),
    'C56': ((212, 216), (161, 165), (477, 462)), 'C81': ((279, 283), (221, 225), (477, 468)),
    'C12': ((203, 204), (153, 155), (486, 486)), 'C82': ((327, 328), (251, 253), (486, 486)),
    'C89': ((270, 271), (213, 215), (486, 486)),
}
print()
print('## 2. Scored (one scorer), with the author\'s numbers beside')
print()
print('| id | table | C/P | author C/P | events | median lead | author median lead | lead17 | m17 | wrong gaps | '
      'unarmed calls | days all right |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|')
for c in IDS:
    for ti, k in enumerate(T):
        s = RES[(c, k)]
        a = AUTH[c]
        print('| %s | %s | %d/%d | %d/%d | %d/17 | %s | %s | %.1f | %.1f | %d | %d | %d/%d |' % (
            c, k, s['C'], s['P'], a[ti][0], a[ti][1], s['ev'], s['lead1'], a[2][ti], s['lead17'], s['m17'], s['wg'],
            s['unarmed'], s['days_clean'], s['days_with']))

# ---------------------------------------------------------------- 3. copies
D1 = {k: D.load(k) for k in T}
TS0 = datetime.datetime(1970, 1, 1)


def from_idx(k, rows, kinds):
    return [(str(D1[k]['ts_utc'][int(r)]), kk) for r, kk in zip(rows, kinds)]


def from_ms(L2):
    return [((TS0 + datetime.timedelta(milliseconds=int(ms))).strftime('%Y-%m-%d %H:%M:%S'), kk) for ms, kk in L2]


def a10(name):
    x = jl(ROOT + '/agent10/xc/%s.json' % name)
    return {k: from_idx(k, x[k]['rows'], x[k]['kinds']) for k in T}


def ts_file(p, key=None):
    x = jl(p)
    if key:
        x = x[key]
    return {k: [tuple(v) for v in x[k]] for k in T}


def ms_file(p):
    x = jl(p)
    return {k: from_ms(x[k]) for k in T}


def a08(name):
    x = jl(ROOT + '/agent08/capt4/%s.json' % name)
    return {k: [(str(D1[k]['ts_utc'][int(r)]), kk) for r, kk in x[k]['preds']] for k in T}


A1 = ROOT + '/agent01/r4/preds/'
A2 = ROOT + '/agent02/chat4/preds/'
A3 = ROOT + '/agent03/chat4/'
COPIES = {
    'C78': [('agent10 xc/C78.json', lambda: a10('C78')),
            ('agent05 r4_new.json C78', lambda: ts_file(ROOT + '/agent05/r4_new.json', 'C78'))],
    'C79': [('agent10 xc/C79.json', lambda: a10('C79')),
            ('agent05 r4_new.json C79', lambda: ts_file(ROOT + '/agent05/r4_new.json', 'C79'))],
    'C80': [('C83: agent02 C1 + C16 + C41c + T5', lambda: U(*[ts_file(A2 + x + '.json') for x in ('C1', 'C16', 'C41c', 'T5')])),
            ('C93: agent10 xc/U2.json (agent08 names it)', lambda: a10('U2')),
            ('C93: agent08 C1 + C16 + C41c + TL five lines', lambda: U(*[a08(x) for x in ('C1', 'C16', 'C41c', 'TL_ws3r-ws5r-ws10r-ws15r-ws30r')])),
            ('agent03 auth C1 + C16 + C41c + TL5 (its five-line part)', lambda: U(*[ms_file(A3 + 'auth_%s.json' % x) for x in ('C1', 'C16', 'C41c', 'TL5')])),
            ('C80: agent01 C16 + C41c + MYTL five lines, + my C1', lambda: U(NEW['C1'], *[ts_file(A1 + x + '.json') for x in ('C16', 'C41c', 'MYTL:ws3r,ws5r,ws10r,ws15r,ws30r')]))],
    'C81': [('C81: agent01 C56 + MYTL ws3r', lambda: U(*[ts_file(A1 + x + '.json') for x in ('C56', 'MYTL:ws3r')])),
            ('C84: agent02 C56 + T3', lambda: U(*[ts_file(A2 + x + '.json') for x in ('C56', 'T3')])),
            ('C86: agent03 auth C56 + T3', lambda: U(*[ms_file(A3 + 'auth_%s.json' % x) for x in ('C56', 'T3')])),
            ('C88: agent05 r4_new.json NEW1', lambda: ts_file(ROOT + '/agent05/r4_new.json', 'NEW1')),
            ('C94: agent08 C48c4 + TL ws3r', lambda: U(*[a08(x) for x in ('C48c4', 'TL_ws3r')])),
            ('C96: agent10 xc/C56T.json', lambda: a10('C56T'))],
    'C82': [('C82: agent01 C12 + MYTL ws3r ws15r ws30r', lambda: U(*[ts_file(A1 + x + '.json') for x in ('C12', 'MYTL:ws3r,ws15r,ws30r')])),
            ('C85: agent02 C12 + T3_15_30', lambda: U(*[ts_file(A2 + x + '.json') for x in ('C12', 'T3_15_30')])),
            ('C87: agent03 auth C12 + T3q', lambda: U(*[ms_file(A3 + 'auth_%s.json' % x) for x in ('C12', 'T3q')])),
            ('C95: agent08 C12 + TL ws3r ws15r ws30r', lambda: U(*[a08(x) for x in ('C12', 'TL_ws3r-ws15r-ws30r')])),
            ('agent10 xc/C12T.json', lambda: a10('C12T'))],
    'C89': [('C89: agent05 r4_new.json NEW2', lambda: ts_file(ROOT + '/agent05/r4_new.json', 'NEW2')),
            ('C97: agent10 xc/C12T3.json', lambda: a10('C12T3'))],
}
print()
print('## 3. The round-4 copies: my fresh build against each author\'s stored rows, (row, kind) pairs in the window')
print()
print('| rule (lowest id) | my 1min pairs | my 3min pairs | other file | its 1min pairs | its 3min pairs | same rows |')
print('|---|---|---|---|---|---|---|')
for cid, srcs in COPIES.items():
    mine = {k: window_set(k, L[cid][k]) for k in T}
    for name, f in srcs:
        try:
            o = f()
            ow = {k: window_set(k, o[k]) for k in T}
            same = all(ow[k] == mine[k] for k in T)
            diff = '; '.join('%s %d / %d' % (k, len(mine[k] - ow[k]), len(ow[k] - mine[k])) for k in T if ow[k] != mine[k])
            print('| %s | %d | %d | %s | %d | %d | %s |' % (cid, len(mine['1min']), len(mine['3min']), name,
                                                          len(ow['1min']), len(ow['3min']), 'yes' if same else 'NO: ' + diff))
        except Exception as e:  # a missing file is reported, never guessed
            print('| %s | %d | %d | %s | - | - | could not load: %s |' % (cid, len(mine['1min']), len(mine['3min']),
                                                                       name, type(e).__name__))

# ---------------------------------------------------------------- 4. per event
print()
print('## 4. Earliest-correct lead per event (min), 1min / 3min, on events where a split pair differs')
print()
COLS = ('C78', 'C80', 'C56', 'C81', 'C12', 'C89', 'C82')
t1 = S.table('1min')
print('| # | event (1min row) | kind | ' + ' | '.join(COLS) + ' |')
print('|---|---|---|' + '---|' * len(COLS))
for j in range(17):
    vals = [(RES[(c, '1min')]['_lead1'].get(j, 0), RES[(c, '3min')]['_lead1'].get(j, 0)) for c in COLS]
    pairs = (('C78', 'C80'), ('C56', 'C81'), ('C12', 'C89'), ('C89', 'C82'))
    if all(vals[COLS.index(a)] == vals[COLS.index(b)] for a, b in pairs):
        continue
    print('| %d | %s | %s | %s |' % (j, t1['d']['ts_utc'][t1['ei'][j]], t1['ek'][j],
                                     ' | '.join('%d / %d' % v for v in vals)))

# ---------------------------------------------------------------- 5. test S
print()
print('## 5. Test S: event bootstrap on the earliest-correct lead (20,000 draws, seed 3)')
print()
print('| step A over B | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m | wrong gaps A / B (1m + 3m) | verdict |')
print('|---|---|---|---|---|')
rng = np.random.default_rng(3)
IDX = rng.integers(0, 17, size=(20000, 17))
STEPS = (('C78', 'C54'), ('C80', 'C78'), ('C79', 'C65'), ('C81', 'C56'), ('C82', 'C12'), ('C89', 'C12'),
         ('C82', 'C89'), ('C78', 'C79'), ('C79', 'C47'), ('C47', 'C81'), ('C81', 'C82'))
for a, b in STEPS:
    fr, cnt = [], []
    for k in T:
        la = np.array([RES[(a, k)]['_lead1'].get(j, 0) for j in range(17)], float)
        lb = np.array([RES[(b, k)]['_lead1'].get(j, 0) for j in range(17)], float)
        cnt.append('%d / %d / %d' % ((la > lb).sum(), (la == lb).sum(), (la < lb).sum()))
        fr.append(float((la[IDX].mean(1) > lb[IDX].mean(1)).mean()))
    wa = RES[(a, '1min')]['wg'] + RES[(a, '3min')]['wg']
    wb = RES[(b, '1min')]['wg'] + RES[(b, '3min')]['wg']
    ok = min(fr) >= 0.95 and wa <= wb
    print('| %s over %s | %s | %.4f / %.4f | %d / %d | %s |' % (a, b, ' ; '.join(cnt), fr[0], fr[1], wa, wb,
                                                             'SETTLED' if ok else 'OPEN'))

# ---------------------------------------------------------------- 6. test F
print()
print('## 6. Test F: the slot pick under the shared rule when one event, or one day, is left out')
print()
SLOTS = {'all six': ('C54', 'C78', 'C80'), 'ws3r ws60r': ('C56', 'C81'), 'ws3r ws15r ws30r ws60r': ('C12', 'C82', 'C89')}
DAYJ = {}
for j in range(17):
    DAYJ.setdefault(str(t1['d']['date'][t1['ei'][j]]), []).append(j)


def pick(ids, keep):
    def key(c):
        per = {}
        for k in T:
            s = RES[(c, k)]
            ev = sum(1 for j in keep if j in s['_lead1'])
            wrong = {j for r, kind, j, ok in s['_rows'] if not ok}
            per[k] = (ev, len(wrong & set(keep)), sum(s['_lead1'].get(j, 0) for j in keep) / len(keep))
        return (-min(per[k][0] for k in T), per['1min'][1] + per['3min'][1], -min(per[k][2] for k in T), int(c[1:]))
    return min(ids, key=key)


print('| slot | ids | full week | leave one event out (17 folds): wins | leave one day out (7 folds): wins | folds where the full-week pick loses |')
print('|---|---|---|---|---|---|')
for slot, ids in SLOTS.items():
    full = pick(ids, list(range(17)))
    we = {c: 0 for c in ids}
    wd = {c: 0 for c in ids}
    lose = []
    for j in range(17):
        p = pick(ids, [x for x in range(17) if x != j]); we[p] += 1
        if p != full:
            lose.append('event #%d -> %s' % (j, p))
    for day, js in sorted(DAYJ.items()):
        p = pick(ids, [x for x in range(17) if x not in js]); wd[p] += 1
        if p != full:
            lose.append('day %s -> %s' % (day, p))
    print('| %s | %s | %s | %s | %s | %s |' % (slot, ' '.join(ids), full, ', '.join('%s %d' % x for x in we.items()),
                                               ', '.join('%s %d' % x for x in wd.items()), '; '.join(lose) or '-'))

# ---------------------------------------------------------------- 7. test D
print()
print('## 7. Test D: each split pair at the same dp of the turn part')
print()
print('| pair A / B | dp | A 1min C/P | A 3min C/P | B 1min C/P | B 3min C/P | events A shorter than B, 1m ; 3m | '
      'events A longer, 1m ; 3m | lead17 lower table A / B | wrong gaps A / B |')
print('|---|---|---|---|---|---|---|---|---|---|')
for a, b in (('C80', 'C78'), ('C82', 'C89')):
    for dp in DP:
        La, Lb = build(a, dp), build(b, dp)
        sa = {k: sc(k, La[k]) for k in T}
        sb = {k: sc(k, Lb[k]) for k in T}
        sh = [sum(1 for j in range(17) if sa[k]['_lead1'].get(j, 0) < sb[k]['_lead1'].get(j, 0)) for k in T]
        lo = [sum(1 for j in range(17) if sa[k]['_lead1'].get(j, 0) > sb[k]['_lead1'].get(j, 0)) for k in T]
        print('| %s / %s | %g | %d/%d | %d/%d | %d/%d | %d/%d | %d ; %d | %d ; %d | %.1f / %.1f | %d / %d |' % (
            a, b, dp, sa['1min']['C'], sa['1min']['P'], sa['3min']['C'], sa['3min']['P'], sb['1min']['C'],
            sb['1min']['P'], sb['3min']['C'], sb['3min']['P'], sh[0], sh[1], lo[0], lo[1],
            min(sa[k]['lead17'] for k in T), min(sb[k]['lead17'] for k in T),
            sa['1min']['wg'] + sa['3min']['wg'], sb['1min']['wg'] + sb['3min']['wg']))

# ---------------------------------------------------------------- 8. base at level, per day
print()
print('## 8. Base at ws60r level and days held (one base rule for every id)')
print()
print('- Base rows: every agent10 cross-rule extremum (known at the cross back over / under 50) plus every turn-rule')
print('  extremum (dp 10) of the id\'s lines other than ws60r, same kind (trough -> over77), no condition.')
print('  D.base_at_level splits by ws60r above / below 50 at the known row, weighted by the id\'s own calls. A day is')
print('  held when that day\'s precision is above that day\'s base at level.')
print()
BL = {'C78': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'C80': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'),
      'C79': ('ws3r', 'ws10r', 'ws15r', 'ws30r'), 'C47': ('ws3r', 'ws5r', 'ws10r'), 'C81': ('ws3r',),
      'C82': ('ws3r', 'ws15r', 'ws30r'), 'C89': ('ws3r', 'ws15r', 'ws30r')}
print('| id | table | C/P | base rows scored | base C/P | above 50 | below 50 | base at level | days held |')
print('|---|---|---|---|---|---|---|---|---|')
BASE = {}
for k in T:
    _o = sys.stdout; sys.stdout = io.StringIO()
    d10 = h10.load(k)
    sys.stdout = _o
    t = S.table(k)
    d, ei, ek = t['d'], t['ei'], t['ek']
    for cid, lines in BL.items():
        rows = set()
        for rule in ('cross', 'turn'):
            i, kk, r, v, l = Y.ex_rows(d10, lines, rule=rule)
            rows |= {(int(a), int(b)) for a, b in zip(i, kk)}
        br, bo = [], []
        for r, kind in sorted(rows):
            rr = t['row'].get(str(d10['ts_utc'][r]))
            if rr is None or not d['in_window'][rr]:
                continue
            j = int(np.searchsorted(ei, rr, side='right'))
            if j < len(ei):
                br.append(rr); bo.append(ek[j] == ('over77' if kind == 1 else 'under23'))
        s = RES[(cid, k)]
        ir = [r for r, _, _, _ in s['_rows']]
        lv, per = D.base_at_level(d, br, bo, ir)
        BASE[(cid, k)] = lv
        br_a, bo_a = np.array(br), np.array(bo)
        held = 0
        for day in S.DAYS:
            c, n = s['per_day'][day]
            if not n:
                continue
            m = np.array([str(d['date'][r]) == day for r in br])
            lvd, _ = D.base_at_level(d, br_a[m].tolist(), bo_a[m].tolist(), [r for r in ir if str(d['date'][r]) == day])
            held += (c / n) > lvd
        print('| %s | %s | %d/%d | %d | %d/%d | %d/%d | %d/%d | %.3f | %d/7 |' % (
            cid, k, s['C'], s['P'], len(br), sum(bo), len(bo), per[1][0], per[1][1], per[0][0], per[0][1], lv, held))

print()
print('Per day C/P:')
print()
print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
print('|---|---|' + '---|' * 7)
for c in ('C78', 'C79', 'C47', 'C81', 'C82'):
    for k in T:
        s = RES[(c, k)]
        print('| %s | %s | ' % (c, k) + ' | '.join('%d/%d' % tuple(s['per_day'][x]) for x in S.DAYS) + ' |')

# ---------------------------------------------------------------- 9. wrong calls
print()
print('## 9. Wrong calls (row, kind), per id')
print()
print('| id | table | wrong calls |')
print('|---|---|---|')
for c in ('C47', 'C81', 'C82'):
    for k in T:
        t = S.table(k)
        w = ['%s %s' % (t['d']['ts_utc'][r], kind) for r, kind, j, ok in RES[(c, k)]['_rows'] if not ok]
        print('| %s | %s | %s |' % (c, k, '; '.join(w) or '-'))


# ---------------------------------------------------------------- 10. per event, the voted five
print()
print('## 10. Earliest-correct lead per event (min), 1min / 3min, for the five I vote for')
print()
V5 = ('C78', 'C79', 'C47', 'C81', 'C82')
print('| # | event (1min row) | kind | ' + ' | '.join(V5) + ' |')
print('|---|---|---|' + '---|' * len(V5))
for j in range(17):
    print('| %d | %s | %s | %s |' % (j, t1['d']['ts_utc'][t1['ei'][j]], t1['ek'][j], ' | '.join(
        '%d / %d' % (RES[(c, '1min')]['_lead1'].get(j, 0), RES[(c, '3min')]['_lead1'].get(j, 0)) for c in V5)))

json.dump({'%s|%s' % ck: {'C': RES[ck]['C'], 'P': RES[ck]['P'], 'ev': RES[ck]['ev'], 'lead1': RES[ck]['lead1'],
                          'lead17': RES[ck]['lead17'], 'base': BASE.get(ck)} for ck in RES},
          open(ME + '/r6/score6.json', 'w'), indent=1)
