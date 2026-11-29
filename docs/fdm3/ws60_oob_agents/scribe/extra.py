"""scribe extras: C80 (C54 + turn on all five fence lines) against C78; the event bootstrap on the vote's adjacent pairs
(20,000 draws with replacement over the 17 events, seed 3, sum of earliest-correct leads, a miss = 0); the C41c call at
2026-09-28 18:48:00 (ws60r value, armed or not) and the 2026-09-29 08:00:00 lead without it."""
import json
import numpy as np
import mine as M

L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
C = dict(M.CANDS)
C['C80'] = lambda d: M.m_C1(d) | M.m_C16(d) | M.m_C41c(d) | M.m_turn(d, L5)
out = {}
res = {}
for k in ('1min', '3min'):
    d = M.get(k)
    res[k] = {c: M.score(d, {p for p in f(d) if d['in_window'][p[0]]}) for c, f in C.items()}
    S = res[k]['C80']
    print('C80', k, '%d/%d ev %d median %g lead17 %.1f' % (S['C'], S['P'], S['ev'], S['median_lead'], S['lead17']))
    diff = [(d['ts_utc'][d['ev_i'][j]], res[k]['C78']['first'].get(j, 0), S['first'].get(j, 0)) for j in range(17)
            if res[k]['C78']['first'].get(j, 0) != S['first'].get(j, 0)]
    print('  C78 vs C80 events that differ:', diff)
    out['C80|' + k] = {'C': S['C'], 'P': S['P'], 'ev': S['ev'], 'median': S['median_lead'], 'lead17': round(S['lead17'], 1), 'diff': diff}
idx = np.random.default_rng(3).integers(0, 17, size=(20000, 17))
print('| step | events A > B / = / A < B, 1m ; 3m | draws A > B 1m / 3m |')
for A, B in (('C80', 'C78'), ('C78', 'C79'), ('C79', 'C47'), ('C47', 'C81'), ('C81', 'C82')):
    cells, dr = [], []
    for k in ('1min', '3min'):
        la = np.array([res[k][A]['first'].get(j, 0.0) for j in range(17)])
        lb = np.array([res[k][B]['first'].get(j, 0.0) for j in range(17)])
        cells.append('%d / %d / %d' % ((la > lb).sum(), (la == lb).sum(), (la < lb).sum()))
        dr.append(float((la[idx].sum(1) > lb[idx].sum(1)).mean()))
    print('| %s > %s | %s ; %s | %.4f / %.4f |' % (A, B, cells[0], cells[1], dr[0], dr[1]))
    out['boot|%s>%s' % (A, B)] = [cells, dr]
# the C41c call at 2026-09-28 18:48:00
for k in ('1min', '3min'):
    d = M.get(k)
    c41 = sorted(p for p in M.m_C41c(d) if d['in_window'][p[0]])
    hit = [p for p in c41 if d['ts_utc'][p[0]] == '2026-09-28 18:48:00']
    for r, q in hit:
        print(k, 'C41c call', d['ts_utc'][r], q, 'ws60r %.2f' % d['ws60r'][r], 'armed', M.armed(d, r, q), 'ws30r %.2f' % d['ws30r'][r])
    j = int(np.flatnonzero(d['ts_utc'][d['ev_i']] == '2026-09-29 08:00:00')[0])
    for cid in ('C78', 'C79'):
        P = {p for p in C[cid](d) if d['in_window'][p[0]]} - set(hit)
        S = M.score(d, P)
        print(k, cid, 'without that call: 2026-09-29 08:00:00 lead', S['first'].get(j), 'lead17 %.1f' % S['lead17'],
              'C/P %d/%d' % (S['C'], S['P']))
        out['no1848|%s|%s' % (cid, k)] = [S['first'].get(j), round(S['lead17'], 1), S['C'], S['P'], [(d['ts_utc'][r], q, round(float(d['ws60r'][r]), 2)) for r, q in hit]]
json.dump(out, open('extra.json', 'w'), indent=1, default=str)
