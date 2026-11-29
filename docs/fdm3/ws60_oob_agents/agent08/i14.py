"""idea 14 (other lines only, no ws60r): an extremum made when all five source lines sit on the far side of 50."""
import h8, numpy as np
N = 14
IDEA = 'other lines only: a source trough (X50b) known while all five of ws3r ws5r ws10r ws15r ws30r are > 50 predicts over77; a peak known while all five are < 50 predicts under23'
RULE = 'X50b on each of the five lines'
COND = 'trough: min(ws3r, ws5r, ws10r, ws15r, ws30r)[t_known] > 50; peak: max(...)[t_known] < 50. ws60r is not read'
YES_IF = 'precision >= base + 0.15 on both tables AND held >= 5/7 days on both tables'
def f(tb):
    d = h8.get(tb)['d']; out = []
    M = np.vstack([d[o] for o in h8.SRC]); mn = M.min(0); mx = M.max(0)
    for ln in h8.SRC:
        for e in h8.X(tb, ln, 'x50b'):
            t = e['t']
            if e['kind'] == 'trough' and mn[t] > 50:
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and mx[t] < 50:
                out.append((t, 'under23'))
    return out
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.15, 5), 'agent08/i14.py')
