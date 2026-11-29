"""idea 12: idea 11 plus a ws60r 2 h rise gate (ws60r moved >= 20 toward the fence over the 2 h lookback)."""
import h8, numpy as np
N = 12
IDEA = 'idea 11 plus: a source trough also predicts over77 when ws60r rose >= 20 over the 2 h lookback (ws60r[t] - ws60r[t-2h] >= 20, ws60r < 77); a peak mirrors it (fell >= 20, ws60r > 23); both off while the deep gate points the other way'
RULE = 'X50b on each of the five lines; ws60r lo / hi since its last 50 cross (idea 11); ws60r 2 h change = ws60r[t] - ws60r[t - 2 h]'
COND = 'trough: lo<=8 or (not hi>=92 and (65<=ws60r<77 or (rise2h>=20 and ws60r<77))); peak: hi>=92 or (not lo<=8 and (23<ws60r<=35 or (fall2h>=20 and ws60r>23))); 20 read from a mid-zone diagnostic before this run'
YES_IF = 'precision >= base + 0.20 on both tables AND held >= 5/7 days on both AND alt_predicted >= 14/16 on both AND alt median lead >= 150 min on both'
def f(tb, srcs=h8.SRC, rise=20):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); L = g['L']; out = []
    for ln in srcs:
        for e in h8.X(tb, ln, 'x50b'):
            t = e['t']; dl = lo[t] <= 8; dh = hi[t] >= 92; ch = w[t] - w[max(0, t - L)]
            if e['kind'] == 'trough' and (dl or (not dh and (65 <= w[t] < 77 or (ch >= rise and w[t] < 77)))):
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and (dh or (not dl and (23 < w[t] <= 35 or (-ch >= rise and w[t] > 23)))):
                out.append((t, 'under23'))
    return out
b = lambda tb, srcs=h8.SRC: [p for ln in srcs for p in h8.P(h8.X(tb, ln, 'x50b'))]
judge = lambda r: h8.lift(r, 0.20, 5) and all(r[tb][0]['alt_predicted'] >= 14 and (r[tb][0]['alt_median_lead_min'] or 0) >= 150 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i12.py')
    for tb in ('1min', '3min'):
        print(tb, ' | '.join('%s %s %s' % (a[5:16], k[:2], c) for a, k, c in h8.alt_table(tb, f(tb))))
