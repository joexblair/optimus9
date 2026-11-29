"""chat round 4 (agent02): score the round-3 vote set and agent05's round-3 unions (C78 = C54 + agent10 i52, C79 = C65 +
the turn-rule fence part on ws3r ws10r ws15r ws30r) from FRESH builds (chat4/preds, extract4.py: every member from its
author's own builder; the turn parts from agent10's own h10y.ex_rows / h10x.beyond / i52.gen).
Scorer = chat1/score_all.score (a call lasts until the next 50-crossed ws60r-to-oob; lead = earliest correct call per
event; lead17 = mean over 17, a miss = 0; gap_wrong = gaps holding >= 1 wrong call).
Also: the same-set check against agent05's own round-3 builds (scratchpad a05/r3preds/*.out), the per-event table with
the fence ceiling (the earliest row in each gap where ws60r is beyond 23 / 77 on the event's side), the dp test, and the
turn-rule fence part added to the other slots (C56, C12).
run: python3 -B score4.py > logs_score4.txt"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A05 = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/r3preds'
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, ROOT)
import score_all as S  # noqa: E402
import data as D  # noqa: E402

U = {'C54': ['C1', 'C16', 'C41c'], 'C65': ['C52', 'C41c'],
     'C78': ['C1', 'C16', 'C41c', 'T52'], 'C79': ['C52', 'C41c', 'T4'],
     'U2': ['C1', 'C16', 'C41c', 'T5'],                 # agent05's U2 (C54 + turn rule on all five lines)
     'C56+T3': ['C56', 'T3'], 'C12+T3_15_30': ['C12', 'T3_15_30'],
     'B_C65': ['B_C52', 'B_C41'], 'B_C79': ['B_C52', 'B_C41', 'B_T4'], 'B_U2': ['B_C52', 'B_C41', 'B_T5']}
for dp in ('5', '7.5', '12.5', '15', '20'):
    U['U2dp' + dp] = ['C1', 'C16', 'C41c', 'T5dp' + dp]
    U['C79dp' + dp] = ['C52', 'C41c', 'T4dp' + dp]
AUTH = {'C54': ('282/282', '217/217', '536/534'), 'C65': ('282/282', '203/203', '536/534'),
        'C78': ('431/431', '327/327', '536/534'), 'C79': ('382/382', '286/286', '536/534'),
        'C47': ('380/384', '266/268', '477/468'), 'C56': ('212/216', '161/165', '477/462'),
        'C12': ('203/204', '153/155', '486/486'), 'U2': ('464/464', '345/345', '536/534')}
K = ('1min', '3min')


def preds(cid):
    if cid in U:
        out = {k: set() for k in K}
        for m in U[cid]:
            p = preds(m)
            for k in K:
                out[k] |= {tuple(x) for x in p[k]}
        return {k: sorted(v) for k, v in out.items()}
    return json.load(open(os.path.join(HERE, 'preds', cid + '.json')))


def inwin(k, P):
    d = S.load(k)
    last = d['evi'][-1]
    return {(t, kd) for t, kd in map(tuple, P) if d['in_window'][d['row'][t]] and d['row'][t] < last}


def a05(name, k):
    d = S.load(k)
    txt = open(os.path.join(A05, name + '.out')).read()
    z = json.loads(txt.split('@@JSON@@', 1)[1])[k]
    assert z['n'] == len(d['ts_utc'])
    return [(str(d['ts_utc'][int(a)]), {'over77': 'over77', 'under23': 'under23', 1: 'over77', -1: 'under23', '1': 'over77', '-1': 'under23'}.get(b, b)) for a, b in z['P']]


def ceiling(k):
    """per event: the earliest in-window row of its gap where ws60r is beyond the fence on the event's side
    (ws60r < 23 for an over77, > 77 for an under23); lead in minutes; None when no such row."""
    d = S.load(k)
    w = d['ws60r']
    start = int(np.flatnonzero(d['in_window'])[0])
    out = {}
    for j, e in enumerate(d['evi']):
        a = d['evi'][j - 1] if j else start
        seg = np.arange(a, e)
        m = (w[seg] < 23) if d['evk'][j] == 'over77' else (w[seg] > 77)
        out[j] = int((e - seg[m][0]) * S.STEP[k]) if m.any() else None
    return out


def base_kind(k, brows, irows):
    d = S.load(k)
    evi, evk = d['evi'], d['evk']
    B = []
    for t, kd in sorted(inwin(k, brows)):
        T = d['row'][t]
        B.append((T, kd, evk[int(np.searchsorted(evi, T, side='right'))] == kd))
    I = sorted((d['row'][t], kd) for t, kd in inwin(k, irows))
    tot = 0.0
    for kind in ('over77', 'under23'):
        br = [(T, o) for T, kd, o in B if kd == kind]
        ir = [T for T, kd in I if kd == kind]
        r, per = D.base_at_level(d, np.array([t for t, _ in br]), np.array([o for _, o in br]), np.array(ir))
        tot += len(ir) * r
    return round(tot / len(I), 4)


def row(c, R):
    a, b = R[c]['1min'], R[c]['3min']
    return a, b


if __name__ == '__main__':
    ids = ['C54', 'C78', 'U2', 'C65', 'C79', 'C47', 'C56', 'C12', 'C56+T3', 'C12+T3_15_30']
    R = {c: {k: S.score(k, preds(c)[k]) for k in K} for c in ids}
    print('## 1. fresh re-run, both tables\n')
    print('| id | 1min C/P | 3min C/P | events 1min / 3min | median lead 1min / 3min | lead17 1min / 3min | gaps w/ wrong 1min / 3min | days all right 1min / 3min | author: 1min C/P, 3min C/P, median lead | match |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for c in ids:
        a, b = row(c, R)
        got = ('%d/%d' % (a['C'], a['P']), '%d/%d' % (b['C'], b['P']), '%g/%g' % (a['lead'], b['lead']))
        au = AUTH.get(c)
        m = '-' if au is None else ('yes' if got == au and a['ev'] == 17 and b['ev'] == 17 else 'NO')
        print('| %s | %s | %s | %d / %d | %g / %g | %s / %s | %d / %d | %d/%d / %d/%d | %s | %s |' % (
            c, got[0], got[1], a['ev'], b['ev'], a['lead'], b['lead'], a['lead17'], b['lead17'], a['gap_wrong'],
            b['gap_wrong'], a['days_all_right'], a['days_with_pred'], b['days_all_right'], b['days_with_pred'],
            ', '.join(au) if au else 'new', m))
    print('\n## 2. turn parts: my build from agent10\'s code vs agent05\'s own round-3 builds (in-window rows before the last event)\n')
    print('| part | agent05 build | 1min mine / theirs / same | 3min mine / theirs / same |')
    print('|---|---|---|---|')
    for mine, theirs in (('T52', 'A10i52'), ('T4', 'A10i52L:ws3r,ws10r,ws15r,ws30r'), ('T5', 'A10i52L:ws3r,ws5r,ws10r,ws15r,ws30r'), ('T3', 'A10i52L:ws3r')):
        cells = []
        for k in K:
            try:
                A, B = inwin(k, preds(mine)[k]), inwin(k, a05(theirs, k))
                cells.append('%d / %d / %s' % (len(A), len(B), 'yes' if A == B else 'NO'))
            except FileNotFoundError:
                cells.append('no file')
        print('| %s | %s | %s | %s |' % (mine, theirs, cells[0], cells[1]))
    print('\n## 3. earliest-correct lead per event, minutes (1min / 3min); ceiling = first row of the gap with ws60r beyond the fence on the event\'s side\n')
    d = S.load('1min')
    cols = ['C54', 'C78', 'U2', 'C65', 'C79', 'C47']
    ce = {k: ceiling(k) for k in K}
    print('| # | event | kind | ' + ' | '.join(cols) + ' | ceiling |')
    print('|---|---|---|' + '---|' * (len(cols) + 1))
    for j, e in enumerate(d['ev']):
        print('| %d | %s | %s | %s | %s / %s |' % (j, d['ts_utc'][e['i']], e['kind'], ' | '.join(
            '%s / %s' % (R[c]['1min']['lead_by_event'][j], R[c]['3min']['lead_by_event'][j]) for c in cols),
            ce['1min'][j], ce['3min'][j]))
    print('\n## 4. dominance against the base id (events with a longer / shorter earliest-correct lead)\n')
    print('| id | base id | longer 1min / 3min | shorter 1min / 3min |')
    print('|---|---|---|---|')
    for c, bi in (('C78', 'C54'), ('U2', 'C54'), ('U2', 'C78'), ('C79', 'C65'), ('C56+T3', 'C56'), ('C12+T3_15_30', 'C12')):
        lo, sh = [], []
        for k in K:
            x, y = R[c][k]['lead_by_event'], R[bi][k]['lead_by_event']
            lo.append(sum(1 for j in x if (x[j] or 0) > (y[j] or 0)))
            sh.append(sum(1 for j in x if (x[j] or 0) < (y[j] or 0)))
        print('| %s | %s | %d / %d | %d / %d |' % (c, bi, lo[0], lo[1], sh[0], sh[1]))
    print('\n## 5. dp test (the turn rule\'s 10 points), U2 = C54 + T5 and C79 = C65 + T4\n')
    print('| dp | U2 1min C/P | U2 3min C/P | U2 events | U2 lead17 1min / 3min | C79 1min C/P | C79 3min C/P | C79 events | C79 lead17 1min / 3min |')
    print('|---|---|---|---|---|---|---|---|---|')
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        u = 'U2' if dp == '10' else 'U2dp' + dp
        v = 'C79' if dp == '10' else 'C79dp' + dp
        Ru = {k: S.score(k, preds(u)[k]) for k in K}
        Rv = {k: S.score(k, preds(v)[k]) for k in K}
        print('| %s | %d/%d | %d/%d | %d / %d | %s / %s | %d/%d | %d/%d | %d / %d | %s / %s |' % (
            dp, Ru['1min']['C'], Ru['1min']['P'], Ru['3min']['C'], Ru['3min']['P'], Ru['1min']['ev'], Ru['3min']['ev'],
            Ru['1min']['lead17'], Ru['3min']['lead17'], Rv['1min']['C'], Rv['1min']['P'], Rv['3min']['C'],
            Rv['3min']['P'], Rv['1min']['ev'], Rv['3min']['ev'], Rv['1min']['lead17'], Rv['3min']['lead17']))
    print('\n## 6. per day, correct / predictions\n')
    print('| id | table | ' + ' | '.join(S.DAYS) + ' |')
    print('|---|---|' + '---|' * len(S.DAYS))
    for c in ids:
        for k in K:
            pd = R[c][k]['per_day']
            print('| %s | %s | %s |' % (c, k, ' | '.join('%d/%d' % tuple(pd[x]) for x in S.DAYS)))
    print('\n## 7. base, per kind then at ws60r level, weighted by the id\'s calls of each kind\n')
    print('| id | base rows | 1min | 3min |')
    print('|---|---|---|---|')
    for c, b, txt in (('C65', 'B_C65', 'agent01 xback ws3r ws10r ws15r ws30r + agent09 stretch ws3r ws10r'),
                      ('C79', 'B_C79', 'C65 base rows + every turn-rule extremum of ws3r ws10r ws15r ws30r'),
                      ('U2', 'B_U2', 'C65 base rows + every turn-rule extremum of the five lines'),
                      ('C78', 'B_U2', 'the same as U2')):
        print('| %s | %s | %.4f | %.4f |' % (c, txt, base_kind('1min', preds(b)['1min'], preds(c)['1min']),
                                            base_kind('3min', preds(b)['3min'], preds(c)['3min'])))
    print('\n## 8. wrong calls (row, kind), 1min / 3min\n')
    for c in ('C47', 'C56', 'C12', 'C56+T3', 'C12+T3_15_30'):
        for k in K:
            d = S.load(k)
            wr = []
            for t, kd in sorted(inwin(k, preds(c)[k])):
                T = d['row'][t]
                j = int(np.searchsorted(d['evi'], T, side='right'))
                if d['evk'][j] != kd:
                    wr.append(t)
            print('- %s %s: %d wrong, %s .. %s' % (c, k, len(wr), wr[0] if wr else '-', wr[-1] if wr else '-'))
    json.dump(R, open('scores4.json', 'w'), indent=1, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
