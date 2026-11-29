"""round 2: NEW1 = every prediction of C52 (agent01 r1 NEW2) OR of C41c (C41, agent09 idea 100, with agent04's causal
running-median seam-step thresholds). It is C61 (agent09) with C41 replaced by C41c. Both parts pass the cut-table
causal check (causal_cut.py: 0 of 15 cuts differ, both tables). Lines ws3r ws10r ws15r ws30r ws60r (C1's set).
Also: the per-event earliest-correct lead (min) of the candidates I vote on, and a uniform base for each.

Uniform base (mine, the same for every candidate, so the bases compare): every extremum of the candidate's trigger
lines with no condition. Extremum = at each cross back over 50 (prev <= 50 < row) the trough is the line's min over
the 2 h lookback [T-2h, T], known at T; at each cross back under 50 the peak is the max over [T-2h, T]; a trough /
peak on the same row as the previous one of its kind is skipped (agent04's Rule A). A trough calls over77, a peak
under23; scored like the candidates; taken at ws60r level with D.base_at_level, weighted by the candidate's own rows.
A day holds when its precision is above that base. Read only. python3 new2.py"""
import sys, json
import numpy as np
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r2')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r1')
import score2 as S2
import score1 as S
D = S.D
S2.SETS['NEW1'] = ['A01NEW2', 'C41c']
S2.SETS['U54_53'] = ['C1', 'C16', 'C41c', 'A03NEW1']
TRIG = {'C54': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'C53': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'),
        'C51': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'NEW1': ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
        'C55': ('ws3r', 'ws10r'), 'C52': ('ws3r', 'ws10r', 'ws15r', 'ws30r'), 'C1': ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
        'C47': ('ws3r', 'ws5r', 'ws10r'), 'C56': ('ws3r',), 'C12': ('ws3r',), 'C13': ('ws3r',), 'C14': ('ws3r',)}


def rule_a(d, L, LB):
    x = d[L]; out = []; last = {'over77': None, 'under23': None}
    for T in range(1, len(x)):
        if x[T - 1] <= 50 < x[T]:
            a = max(0, T - LB); r = a + int(np.argmin(x[a:T + 1])); kd = 'over77'
        elif x[T - 1] >= 50 > x[T]:
            a = max(0, T - LB); r = a + int(np.argmax(x[a:T + 1])); kd = 'under23'
        else:
            continue
        if last[kd] == r:
            continue
        last[kd] = r; out.append((T, kd))
    return out


def base(k, cid, P):
    d, ev, idx, evi, evk = S.get(k)
    LB = 120 // S.STEP[k]
    B = sorted(set(p for L in TRIG[cid] for p in rule_a(d, L, LB)))
    rows, ok = [], []
    for i, kd in B:
        if not d['in_window'][i]:
            continue
        j = int(np.searchsorted(evi, i, side='right'))
        if j >= len(evi):
            continue
        rows.append(i); ok.append(evk[j] == kd)
    prow = [i for i, kd in P if d['in_window'][i] and np.searchsorted(evi, i, side='right') < len(evi)]
    rate, per = D.base_at_level(d, rows, ok, prow)
    return rate, per


if __name__ == '__main__':
    ids = sys.argv[1:] or ['C54', 'NEW1', 'C55', 'C53', 'C51', 'C52', 'C1', 'C47', 'C56', 'C12', 'C13', 'C14']
    res = {}
    print('| id | table | C/P | events | median lead | lead17 | run17 | gaps with a wrong | uniform base at level | above50 / below50 base | per day C/P | days held |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for cid in ids:
        res[cid] = {}
        for k in ('1min', '3min'):
            P = S2.preds(cid, k); r = S2.extra(k, P)
            rate, per = base(k, cid, P) if cid in TRIG else (float('nan'), {1: (0, 0), 0: (0, 0)})
            held = sum(1 for dd, (c, p) in r['per_day'].items() if p and c / p > rate)
            pdd = ' '.join('%d/%d' % tuple(r['per_day'][dd]) for dd in S.DAYS)
            print('| %s | %s | %d/%d | %d/17 | %s | %s | %s | %d | %.3f | %d/%d, %d/%d | %s | %d/7 |' % (
                cid, k, r['C'], r['P'], r['ev'], r['lead_first'], r['lead17'], r['run17'], r['dirty'], rate,
                per[1][0], per[1][1], per[0][0], per[0][1], pdd, held))
            res[cid][k] = {'r': r, 'base': rate, 'held': held}
    # per event earliest-correct lead
    for k in ('1min', '3min'):
        d, ev, idx, evi, evk = S.get(k)
        print('\n%s per event, earliest correct lead (min); w = gap holds a wrong prediction' % k)
        print('| # | event | kind | gap | ' + ' | '.join(ids) + ' |')
        print('|---|---|---|---|' + '---|' * len(ids))
        for j, e in enumerate(ev):
            gap = (evi[j] - (evi[j - 1] if j else int(np.flatnonzero(d['in_window'])[0]))) * S.STEP[k]
            cells = []
            for cid in ids:
                r = res[cid][k]['r']; v = r['per_event_lead_first'].get(j)
                L = [p for p in S2.preds(cid, k) if d['in_window'][p[0]] and int(np.searchsorted(evi, p[0], side='right')) == j]
                wr = any(kd != evk[j] for _, kd in L)
                cells.append(('-' if v is None else '%d' % v) + (' w' if wr else ''))
            print('| %d | %s | %s | %d | %s |' % (j, e['ts_utc'], e['kind'], gap, ' | '.join(cells)))
    json.dump({c: {k: {'base': v[k]['base'], 'held': v[k]['held'], 'C': v[k]['r']['C'], 'P': v[k]['r']['P'],
                       'ev': v[k]['r']['ev'], 'lead': v[k]['r']['lead_first'], 'lead17': v[k]['r']['lead17'],
                       'run17': v[k]['r']['run17'], 'wgaps': v[k]['r']['dirty'], 'per_day': v[k]['r']['per_day']}
                   for k in v} for c, v in res.items()},
              open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r2/new2.json', 'w'), default=float, indent=0)
