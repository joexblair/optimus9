"""chat round 5 (agent02): fresh re-run of every id I vote on, from FRESH builds (chat5/preds, extract5.py: every member
from its author's own builder; turn parts from agent10's own h10y.ex_rows / h10x.beyond / i52.gen).
Scorer = chat1/score_all.score (a call lasts until the next 50-crossed ws60r-to-oob; lead = earliest correct call per
event; lead17 = mean over 17, a miss = 0; gap_wrong = gaps holding >= 1 wrong call). run17 = per event, the lead from
the first row of the unbroken run of correct calls that ends at the event (0 when the last call is wrong), mean over 17.
Sections:
 1. re-run table against the authors' numbers (ids C78 C79 C80 C47 C81 C82 C89 C56 C12, C54 C65 for reference)
 2. same (row, kind) set as the authors' / other agents' stored dumps (in-window rows before the last event)
 3. slot 1: C80 (C54 + T5) against C78 (C54 + T52) at every dp: the events where the leads differ
 4. paired event bootstrap (agent03's method: numpy default_rng(3), 20,000 draws of 17 event indices), lead17 and run17.
    BAR, set before the run: SETTLED when A > B in >= 95% of draws on both tables.
 5. per-event earliest-correct lead, 6. per day, base per kind at ws60r level, wrong calls
run: python3 -B score5.py > logs_score5.txt"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
sys.path.insert(0, ROOT)
import score_all as S  # noqa: E402
import data as D  # noqa: E402

K = ('1min', '3min')
U = {'C54': ['C1', 'C16', 'C41c'], 'C65': ['C52', 'C41c'],
     'C78': ['C1', 'C16', 'C41c', 'T52'], 'C79': ['C52', 'C41c', 'T4'], 'C80': ['C1', 'C16', 'C41c', 'T5'],
     'C81': ['C56', 'T3'], 'C82': ['C12', 'T3_15_30'], 'C89': ['C12', 'T3'],
     'B_C80': ['B_X5', 'B_C41', 'B_T5'], 'B_C78': ['B_X5', 'B_C41', 'B_T52'], 'B_C79': ['B_C52', 'B_C41', 'B_T4'],
     'B_C81': ['B_C56', 'B_T3'], 'B_C82': ['B_C12', 'B_T3_15_30'], 'B_C89': ['B_C12', 'B_T3'],
     'B_C47': ['B_T52']}
for dp in ('5', '7.5', '12.5', '15', '20'):
    U['C78dp' + dp] = ['C1', 'C16', 'C41c', 'T52dp' + dp]
    U['C80dp' + dp] = ['C1', 'C16', 'C41c', 'T5dp' + dp]
AUTH = {'C78': ('431/431', '327/327', '536/534'), 'C79': ('382/382', '286/286', '536/534'),
        'C80': ('464/464', '345/345', '536/534'), 'C47': ('380/384', '266/268', '477/468'),
        'C81': ('279/283', '221/225', '477/468'), 'C82': ('327/328', '251/253', '486/486'),
        'C89': ('270/271', '213/215', '486/486'), 'C56': ('212/216', '161/165', '477/462'),
        'C12': ('203/204', '153/155', '486/486'), 'C54': ('282/282', '217/217', '536/534'),
        'C65': ('282/282', '203/203', '536/534')}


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
    return {(t, kd) for t, kd in map(tuple, P) if t in d['row'] and d['in_window'][d['row'][t]] and d['row'][t] < last}


def ext(src, cid, k):
    """another agent's stored dump of cid, as (ts_utc, kind) pairs"""
    d = S.load(k)
    if src == 'a10':
        z = json.load(open('%s/agent10/xc/%s.json' % (ROOT, cid)))[k]
        assert z['n'] == len(d['ts_utc'])
        return [(str(d['ts_utc'][int(r)]), kd) for r, kd in zip(z['rows'], z['kinds'])]
    if src == 'a05':
        return [tuple(x) for x in json.load(open(ROOT + '/agent05/r4_new.json'))[cid][k]]
    if src == 'a01':
        return [tuple(x) for x in json.load(open('%s/agent01/r4/preds/%s.json' % (ROOT, cid)))[k]]
    if src == 'a02r4':
        return [tuple(x) for x in json.load(open('%s/agent02/chat4/preds/%s.json' % (ROOT, cid)))[k]]
    raise KeyError(src)


def runlead(k, P):
    """per event j: lead from the first row of the unbroken run of correct calls that ends at the event"""
    d = S.load(k)
    evi, evk = d['evi'], d['evk']
    byj = {}
    seen = set()
    for ts, kind in sorted((d['row'][t], kd) for t, kd in map(tuple, P) if t in d['row']):
        if (ts, kind) in seen or not d['in_window'][ts]:
            continue
        seen.add((ts, kind))
        j = int(np.searchsorted(evi, ts, side='right'))
        if j < len(evi):
            byj.setdefault(j, []).append((ts, evk[j] == kind))
    out = []
    for j in range(len(evi)):
        t0 = None
        for T, ok in byj.get(j, []):
            t0 = (T if t0 is None else t0) if ok else None
        out.append(0 if t0 is None else (evi[j] - t0) * S.STEP[k])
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


def lead_list(R, k):
    return [R[k]['lead_by_event'][j] or 0 for j in range(17)]


if __name__ == '__main__':
    ids = ['C78', 'C79', 'C80', 'C47', 'C81', 'C82', 'C89', 'C56', 'C12', 'C54', 'C65']
    R = {c: {k: S.score(k, preds(c)[k]) for k in K} for c in ids}
    RL = {c: {k: runlead(k, preds(c)[k]) for k in K} for c in ids}
    print('## 1. fresh re-run, both tables\n')
    print('| id | 1min C/P | 3min C/P | events 1min / 3min | median lead 1min / 3min | lead17 1min / 3min | run17 1min / 3min | gaps w/ wrong 1min / 3min | days all right 1min / 3min | author: 1min C/P, 3min C/P, median lead | match |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for c in ids:
        a, b = R[c]['1min'], R[c]['3min']
        got = ('%d/%d' % (a['C'], a['P']), '%d/%d' % (b['C'], b['P']), '%g/%g' % (a['lead'], b['lead']))
        au = AUTH[c]
        m = 'yes' if got == au and a['ev'] == 17 and b['ev'] == 17 else 'NO'
        r17 = [round(sum(RL[c][k]) / 17, 1) for k in K]
        print('| %s | %s | %s | %d / %d | %g / %g | %s / %s | %s / %s | %d / %d | %d/%d / %d/%d | %s | %s |' % (
            c, got[0], got[1], a['ev'], b['ev'], a['lead'], b['lead'], a['lead17'], b['lead17'], r17[0], r17[1],
            a['gap_wrong'], b['gap_wrong'], a['days_all_right'], a['days_with_pred'], b['days_all_right'],
            b['days_with_pred'], ', '.join(au), m))

    print('\n## 2. same (row, kind) set as the stored dumps (in-window rows before the last event)\n')
    print('| my build | their dump | 1min mine / theirs / same | 3min mine / theirs / same |')
    print('|---|---|---|---|')
    CMP = [('C78', 'a05', 'C78'), ('C78', 'a10', 'C78'), ('C79', 'a05', 'C79'), ('C79', 'a10', 'C79'),
           ('C80', 'a10', 'U2'), ('T5', 'a01', 'MYTL:ws3r,ws5r,ws10r,ws15r,ws30r'),
           ('C81', 'a05', 'NEW1'), ('C81', 'a10', 'C56T'), ('T3', 'a01', 'MYTL:ws3r'),
           ('C82', 'a10', 'C12T'), ('T3_15_30', 'a01', 'MYTL:ws3r,ws15r,ws30r'),
           ('C89', 'a05', 'NEW2'), ('C89', 'a10', 'C12T3'),
           ('C47', 'a10', 'C47'), ('C56', 'a10', 'C48c4'), ('C12', 'a10', 'C12'), ('C41c', 'a10', 'C41c')]
    for mine, src, theirs in CMP:
        cells = []
        for k in K:
            try:
                A, B = inwin(k, preds(mine)[k]), inwin(k, ext(src, theirs, k))
                cells.append('%d / %d / %s' % (len(A), len(B), 'yes' if A == B else 'NO (%d / %d only)' % (len(A - B), len(B - A))))
            except (FileNotFoundError, KeyError) as e:
                cells.append('no file (%s)' % e)
        name = {'a05': 'agent05 r4_new.json ', 'a10': 'agent10 xc/', 'a01': 'agent01 r4/preds/'}[src] + theirs
        print('| %s | %s | %s | %s |' % (mine, name, cells[0], cells[1]))
    print('\n- my round-5 parts against my round-4 parts (chat4/preds), file for file:')
    same, diff = 0, []
    for f in sorted(os.listdir('preds')):
        g = os.path.join(HERE, '..', 'chat4', 'preds', f)
        if os.path.exists(g):
            if json.load(open('preds/' + f)) == json.load(open(g)):
                same += 1
            else:
                diff.append(f)
    print('  %d files the same, different: %s' % (same, diff or 'none'))

    print('\n## 3. slot 1: C80 (C54 + turn on all five lines) against C78 (C54 + turn on ws3r ws5r ws10r), every dp\n')
    print('| dp | C78 1min / 3min C/P | C80 1min / 3min C/P | gaps w/ wrong C78 ; C80 | lead17 3min C78 / C80 | lead17 1min C78 / C80 | events C80 longer (table, event, C78 -> C80 min) | events C80 shorter |')
    print('|---|---|---|---|---|---|---|---|')
    d1 = S.load('1min')
    evts = [str(d1['ts_utc'][e]) for e in d1['evi']]
    for dp in ('5', '7.5', '10', '12.5', '15', '20'):
        a_ = 'C78' if dp == '10' else 'C78dp' + dp
        b_ = 'C80' if dp == '10' else 'C80dp' + dp
        Ra = {k: S.score(k, preds(a_)[k]) for k in K}
        Rb = {k: S.score(k, preds(b_)[k]) for k in K}
        lo, sh = [], []
        for k in K:
            x, y = lead_list(Rb, k), lead_list(Ra, k)
            for j in range(17):
                if x[j] > y[j]:
                    lo.append('%s #%d %g -> %g' % (k, j, y[j], x[j]))
                if x[j] < y[j]:
                    sh.append('%s #%d %g -> %g' % (k, j, y[j], x[j]))
        print('| %s | %d/%d, %d/%d | %d/%d, %d/%d | %d+%d ; %d+%d | %s / %s | %s / %s | %s | %s |' % (
            dp, Ra['1min']['C'], Ra['1min']['P'], Ra['3min']['C'], Ra['3min']['P'],
            Rb['1min']['C'], Rb['1min']['P'], Rb['3min']['C'], Rb['3min']['P'],
            Ra['1min']['gap_wrong'], Ra['3min']['gap_wrong'], Rb['1min']['gap_wrong'], Rb['3min']['gap_wrong'],
            Ra['3min']['lead17'], Rb['3min']['lead17'], Ra['1min']['lead17'], Rb['1min']['lead17'],
            '; '.join(lo) or 'none', '; '.join(sh) or 'none'))

    print('\n## 4. paired event bootstrap (default_rng(3), 20,000 draws of 17 events); SETTLED = A > B in >= 95% of draws on both tables\n')
    rng = np.random.default_rng(3)
    DR = rng.integers(0, 17, size=(20000, 17))
    PAIRS = [('C80', 'C78'), ('C78', 'C79'), ('C80', 'C79'), ('C79', 'C47'), ('C47', 'C81'), ('C81', 'C56'),
             ('C81', 'C82'), ('C82', 'C89'), ('C82', 'C12'), ('C89', 'C12'), ('C47', 'C56'), ('C78', 'C54'), ('C79', 'C65')]
    print('| A vs B | read | events A > B / = / < , 1min ; 3min | draws A > B 1min / 3min | verdict |')
    print('|---|---|---|---|---|')
    boot = {}
    for A, B in PAIRS:
        for nm, get in (('lead17', lambda c, k: np.array(lead_list(R[c], k), float)),
                        ('run17', lambda c, k: np.array(RL[c][k], float))):
            evs, gts = [], []
            for k in K:
                dif = get(A, k) - get(B, k)
                m = dif[DR].mean(axis=1)
                gts.append(float((m > 1e-9).mean()))
                evs.append('%d / %d / %d' % ((dif > 1e-9).sum(), (np.abs(dif) <= 1e-9).sum(), (dif < -1e-9).sum()))
            v = 'SETTLED' if min(gts) >= 0.95 else 'OPEN'
            boot['%s>%s:%s' % (A, B, nm)] = (evs, gts, v)
            print('| %s vs %s | %s | %s ; %s | %.3f / %.3f | %s |' % (A, B, nm, evs[0], evs[1], gts[0], gts[1], v))

    print('\n## 5. earliest-correct lead per event, minutes (1min / 3min)\n')
    cols = ['C78', 'C80', 'C79', 'C47', 'C56', 'C81', 'C12', 'C89', 'C82']
    print('| # | event (1min row) | kind | ' + ' | '.join(cols) + ' |')
    print('|---|---|---|' + '---|' * len(cols))
    for j, e in enumerate(d1['ev']):
        print('| %d | %s | %s | %s |' % (j, d1['ts_utc'][e['i']], e['kind'], ' | '.join(
            '%s / %s' % (R[c]['1min']['lead_by_event'][j], R[c]['3min']['lead_by_event'][j]) for c in cols)))

    print('\n## 6. per day, correct / predictions, and base per kind at ws60r level\n')
    print('| id | table | ' + ' | '.join(S.DAYS) + ' | base | base rows |')
    print('|---|---|' + '---|' * len(S.DAYS) + '---|---|')
    BT = {'C78': 'agent01 xback 5 lines + agent09 stretch ws3r ws10r + turn ws3r ws5r ws10r',
          'C80': 'agent01 xback 5 lines + agent09 stretch ws3r ws10r + turn 5 lines',
          'C79': 'agent01 xback ws3r ws10r ws15r ws30r + agent09 stretch + turn on those 4',
          'C47': 'every turn-rule extremum of ws3r ws5r ws10r',
          'C81': 'agent10 i95.trig + turn ws3r', 'C82': 'agent03 IDEAS[99] base + turn ws3r ws15r ws30r',
          'C89': 'agent03 IDEAS[99] base + turn ws3r', 'C56': 'agent10 i95.trig', 'C12': 'agent03 IDEAS[99] base'}
    for c in cols:
        for k in K:
            pd = R[c][k]['per_day']
            b = base_kind(k, preds('B_' + c)[k], preds(c)[k])
            print('| %s | %s | %s | %.4f | %s |' % (c, k, ' | '.join('%d/%d' % tuple(pd[x]) for x in S.DAYS), b, BT[c]))

    print('\n## 7. wrong calls (row, kind)\n')
    for c in ('C47', 'C81', 'C82', 'C89', 'C56', 'C12'):
        for k in K:
            d = S.load(k)
            wr = []
            for t, kd in sorted(inwin(k, preds(c)[k])):
                T = d['row'][t]
                j = int(np.searchsorted(d['evi'], T, side='right'))
                if d['evk'][j] != kd:
                    wr.append('%s %s (gap #%d)' % (t, kd, j))
            print('- %s %s: %d wrong: %s' % (c, k, len(wr), ', '.join(wr) or '-'))
    json.dump({'R': R, 'RL': RL, 'boot': boot}, open('scores5.json', 'w'), indent=1,
              default=lambda o: o.item() if hasattr(o, 'item') else str(o))
