"""Chat round 1: every wrong prediction of the named candidates, and their calls inside gap 2 (the O->O gap). Run: python3 r1_wrong.py C1 C11 ..."""
import sys
import r1_score as S
P = S.load_all()
for c in sys.argv[1:]:
    for k in ('1min', '3min'):
        t = S.table(k); s = S.score(k, P[c][k]); d = t['d']
        wr = [(d['ts_utc'][r], kind, t['ev'][j]['ts_utc'], t['ev'][j]['kind'], round(float(d['ws60r'][r]), 2)) for r, kind, j, ok in s['_rows'] if not ok]
        g2 = [(r, kind, ok) for r, kind, j, ok in s['_rows'] if j == 2]
        print('%s %s wrong %d: %s' % (c, k, len(wr), '; '.join('%s %s -> next %s %s (ws60r %s)' % w for w in wr)))
        print('    gap2 calls %d (over77 %d, under23 %d), first %s' % (len(g2), sum(1 for x in g2 if x[1] == 'over77'), sum(1 for x in g2 if x[1] == 'under23'),
              '-' if not g2 else '%s %s' % (d['ts_utc'][g2[0][0]], g2[0][1])))
