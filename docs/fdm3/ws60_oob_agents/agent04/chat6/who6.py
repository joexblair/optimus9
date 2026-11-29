"""Chat round 6 (agent04): which call gives C80 and C79 their 480-min lead on the 3min event 2026-10-04 16:03:00 under23
(C78: 468). Rebuilds the turn part from agent10's own code (h10y.ex_rows rule='turn', dp 10, + h10x.beyond) with the
line of each row, and lists every call of C78 / C80 / C79 in the gap after 2026-10-04 08:00:00 up to 08:30:00 with its source.
Run: python3 -B who6.py"""
import io, json, os, sys
sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(ROOT, 'agent10'), ROOT]
_o = sys.stdout; sys.stdout = io.StringIO()
import h10 as H, h10x as X, h10y as Y
sys.stdout = _o
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')
for k in ('3min', '1min'):
    _o = sys.stdout; sys.stdout = io.StringIO(); d = H.load(k); sys.stdout = _o
    ts = d['ts_utc']
    i, kk, r, v, l = Y.ex_rows(d, L5, rule='turn')
    m = X.beyond(d, i, kk)
    lo, hi = '2026-10-04 08:00:00', '2026-10-04 08:30:00'
    print('| table | known row | kind | line | extremum row | extremum value | ws60r at the known row | in T5 (beyond) | line in T3 (C78) | line in T4 (C79) |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for a, b, c, e, f, mm in zip(i.tolist(), kk.tolist(), r.tolist(), v.tolist(), l.tolist(), m.tolist()):
        if lo <= ts[a] <= hi:
            ln = f if isinstance(f, str) else L5[int(f)] if isinstance(f, int) else str(f)
            print('| %s | %s | %s | %s | %s | %.2f | %.2f | %s | %s | %s |' % (k, ts[a], b, ln, ts[int(c)], e, d['ws60r'][a],
                  mm, ln in ('ws3r', 'ws5r', 'ws10r'), ln in ('ws3r', 'ws10r', 'ws15r', 'ws30r')))
    for cid in ('C78', 'C80', 'C79'):
        P = json.load(open(os.path.join(HERE, 'preds', cid + '.json')))[k]
        s = [t for t, kd, _ in P if lo <= t <= hi and kd == 'under23']
        print('%s %s under23 calls %s .. %s: %s' % (k, cid, lo, hi, s[:6]))
    print()
