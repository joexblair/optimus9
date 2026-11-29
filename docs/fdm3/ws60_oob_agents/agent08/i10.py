"""idea 10: idea 9 with the band gate switched off while the deep gate points the other way."""
import h8
N = 10
IDEA = 'idea 9, but a band-gate prediction is not made while ws60r 2 h lookback extremum is deep on the other side (band peak needs ws60r 2 h min > 8; band trough needs ws60r 2 h max < 92)'
RULE = 'X50b on each of the five lines; ws60r 2 h min / max over [t_known - 2 h, t_known]'
COND = 'trough: (ws60r 2 h min <= 8) or (65 <= ws60r < 77 and ws60r 2 h max < 92); peak: (ws60r 2 h max >= 92) or (23 < ws60r <= 35 and ws60r 2 h min > 8)'
YES_IF = 'precision >= base + 0.20 on both tables AND held >= 5/7 days on both AND alt_predicted >= 12/16 on both AND alt median lead >= 150 min on both'
def f(tb):
    g = h8.get(tb); w = g['d']['ws60r']; L = g['L']; out = []
    for ln in h8.SRC:
        for e in h8.X(tb, ln, 'x50b'):
            t = e['t']; seg = w[max(0, t - L):t + 1]; mn, mx = seg.min(), seg.max()
            if e['kind'] == 'trough' and (mn <= 8 or (65 <= w[t] < 77 and mx < 92)):
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and (mx >= 92 or (23 < w[t] <= 35 and mn > 8)):
                out.append((t, 'under23'))
    return out
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
judge = lambda r: h8.lift(r, 0.20, 5) and all(r[tb][0]['alt_predicted'] >= 12 and (r[tb][0]['alt_median_lead_min'] or 0) >= 150 for tb in r)
h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i10.py')
