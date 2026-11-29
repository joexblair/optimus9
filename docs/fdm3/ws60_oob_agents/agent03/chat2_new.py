"""agent03 chat round 2: causal unions and the per-event table.
C41 (agent09 entry 100) reads two seam-step thresholds as the median over the WHOLE window (rows after T). C57, C58,
C60, C61 and C62 carry it. Their causal forms use C41c (agent04's running median over seam rows at or before k):
  X60 = C51 | C41c   (C60 made causal; all six lines)
  X61 = C52 | C41c   (C61 made causal; ws3r ws10r ws15r ws30r ws60r)
  X62 = C32 | C41c   (C58 / C62 made causal; ws3r ws10r ws15r ws30r, no ws60r read)
  X53 = C53 | C41c   (agent03's C53 with C41c's calls; all six lines)
  X54 = C53 | C54    (C53 | C1 | C16 | C41c; all six lines)
python3 chat2_new.py  -> prints each, then the per-event earliest-correct and run leads (chat2/per_event.md)"""
import json, sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import chat2_score as S2

U = {'X60': ['C51', 'C41c'], 'X61': ['C52', 'C41c'], 'X62': ['C32', 'C41c'], 'X53': ['C53', 'C41c'],
     'X54': ['C53', 'C54']}
TR = {'X60': S2.L5, 'X61': S2.L4, 'X62': ['ws3r', 'ws10r', 'ws15r'], 'X53': S2.L5, 'X54': S2.L5}
for nm, mem in U.items():
    S2.EXTRA[nm] = ((lambda mem: lambda d, ro: sorted(set(x for m in mem for x in ro(m))))(mem), TR[nm])

if __name__ == '__main__':
    ids = sys.argv[1:] or ['C1', 'C11', 'C47', 'C56', 'C12', 'C13', 'C51', 'C52', 'C53', 'C54', 'C55', 'C60', 'C61',
                           'X60', 'X61', 'X53', 'X54', 'C58', 'X62', 'C41', 'C41c']
    res = {}
    for c in ids:
        o = S2.score(c); res[c] = o
        print(S2.fmt(c, o))
    d = H.get('1min')
    ev = [(d['ts_utc'][r], k) for r, k in zip(d['ev_row'], d['ev_kind'])]
    lines = ['| # | event (1min row) | kind | gap 1m / 3m | ' + ' | '.join(ids) + ' |',
             '|---|---|---|---|' + '---|' * len(ids)]
    for j in range(17):
        g = '%.0f / %.0f' % (res[ids[0]]['1min']['gaps'][j], res[ids[0]]['3min']['gaps'][j])
        cells = []
        for c in ids:
            a, b = res[c]['1min'], res[c]['3min']
            f = lambda x: ('%.0f' % x['first'][j]) if j in x['first'] else '-'
            w = lambda x: ('w' if j in x['wrong'] else '')
            cells.append('%s%s / %s%s' % (f(a), w(a), f(b), w(b)))
        lines.append('| %d | %s | %s | %s | %s |' % (j, ev[j][0], ev[j][1], g, ' | '.join(cells)))
    open(S2.DIR + '/per_event.md', 'w').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    json.dump({c: {k: {kk: v for kk, v in res[c][k].items() if kk in ('C', 'P', 'ev', 'clean', 'wrongep', 'lead', 'mean17', 'run17', 'base', 'held', 'per_day', 'first', 'runlead', 'wrong', 'order')} for k in res[c]} for c in res},
              open(S2.DIR + '/new_scored.json', 'w'), default=float)
