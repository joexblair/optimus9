"""idea 15 (other lines only): a SHALLOW extremum - the 2 h lookback trough stays >= 30 (peak <= 70)."""
import h8, numpy as np
N = 15
IDEA = 'other lines only: a source trough (X50b) whose 2 h lookback min is >= 30 predicts over77; a peak whose 2 h lookback max is <= 70 predicts under23'
RULE = 'X50b on each of the five lines; val = the 2 h lookback min / max'
COND = 'trough val >= 30; peak val <= 70. ws60r is not read'
YES_IF = 'precision >= base + 0.10 on both tables AND held >= 5/7 days on both tables'
def f(tb, srcs=h8.SRC, th=30):
    return [p for ln in srcs for p in h8.P([e for e in h8.X(tb, ln, 'x50b') if (e['kind'] == 'trough' and e['val'] >= th) or (e['kind'] == 'peak' and e['val'] <= 100 - th)])]
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.10, 5), 'agent08/i15.py')
