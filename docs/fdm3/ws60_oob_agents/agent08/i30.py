"""idea 30 (50-crossed rules): the idea-23 structure on extrema known EARLIER, rule RET(10)."""
import h8
N = 30
R = 10
IDEA = 'the idea-23 structure (trough while ws60r < 50 and lo < 23; peak while ws60r > 50 and hi > 77) on the five source lines with the extremum known at a 10-point retrace instead of at the 50 cross lengthens the lead past idea 23 and keeps its precision'
RULE = 'RET(10): after the line crosses under 50 it looks for a trough; the trough is KNOWN at the first row t where x[t] >= m + 10, m = min of the line over the 2 h lookback [t-L, t] (starting no earlier than the previous extremum row); one trough per cross under 50, then a peak search after the next cross over 50 (mirrored)'
COND = 'trough: ws60r[t] < 50 and lo[t] < 23; peak: ws60r[t] > 50 and hi[t] > 77; base = every RET(10) extremum of the five lines at ws60r level'
YES_IF = 'precision >= level base + 0.30 on both tables AND events_predicted >= 15/17 on both AND median lead >= 550 min on both'
def f(tb, srcs=h8.SRC, rule='ret', R=R):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); out = []
    for ln in srcs:
        for e in h8.X(tb, ln, rule, R):
            t = e['t']
            if e['kind'] == 'trough' and w[t] < 50 and lo[t] < 23:
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and w[t] > 50 and hi[t] > 77:
                out.append((t, 'under23'))
    return out
b = lambda tb, srcs=h8.SRC: [p for ln in srcs for p in h8.P(h8.X(tb, ln, 'ret', R))]
judge = lambda r: h8.lift(r, 0.30, 0) and all(r[tb][0]['events_predicted'] >= 15 and (r[tb][0]['median_lead_min'] or 0) >= 550 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i30.py')
