"""idea 16 (other lines only): idea 15 AND idea 14 - a shallow extremum made while all five source lines sit on the far side of 50."""
import h8, numpy as np
N = 16
IDEA = 'other lines only: a shallow source trough (2 h min >= 30) known while all five source lines are > 50 predicts over77; a shallow peak (2 h max <= 70) known while all five are < 50 predicts under23'
RULE = 'X50b on each of the five lines'
COND = 'trough: val >= 30 and min(five lines)[t] > 50; peak: val <= 70 and max(five lines)[t] < 50. ws60r is not read'
YES_IF = 'precision >= base + 0.20 on both tables AND held >= 5/7 days on both tables'
def f(tb, srcs=h8.SRC, th=30):
    d = h8.get(tb)['d']; M = np.vstack([d[o] for o in h8.SRC]); mn = M.min(0); mx = M.max(0); out = []
    for ln in srcs:
        for e in h8.X(tb, ln, 'x50b'):
            t = e['t']
            if e['kind'] == 'trough' and e['val'] >= th and mn[t] > 50:
                out.append((t, 'over77'))
            if e['kind'] == 'peak' and e['val'] <= 100 - th and mx[t] < 50:
                out.append((t, 'under23'))
    return out
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.20, 5), 'agent08/i16.py')
