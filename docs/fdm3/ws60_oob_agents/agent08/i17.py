"""idea 17 (other lines only): the depth of ws30r's LAST extremum (deep trough <= 5 / high peak >= 95) gates every source extremum of the same kind."""
import h8, numpy as np
N = 17
IDEA = "other lines only: a source trough predicts over77 when ws30r's last known extremum is a trough with value <= 5; a source peak predicts under23 when ws30r's last known extremum is a peak with value >= 95"
RULE = "X50b on each of the five lines; ws30r's last extremum = the latest X50b ws30r extremum with t_known <= t"
COND = 'trough: last ws30r extremum is a trough, val <= 5; peak: last ws30r extremum is a peak, val >= 95. ws60r is not read'
YES_IF = 'precision >= base + 0.15 on both tables AND held >= 5/7 days on both tables'
def f(tb, ref='ws30r', th=5):
    R = h8.X(tb, ref, 'x50b'); Rt = np.array([e['t'] for e in R]); out = []
    for ln in h8.SRC:
        for e in h8.X(tb, ln, 'x50b'):
            j = np.searchsorted(Rt, e['t'], side='right') - 1
            if j < 0:
                continue
            r = R[j]
            if e['kind'] == 'trough' and r['kind'] == 'trough' and r['val'] <= th:
                out.append((e['t'], 'over77'))
            if e['kind'] == 'peak' and r['kind'] == 'peak' and r['val'] >= 100 - th:
                out.append((e['t'], 'under23'))
    return out
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.15, 5), 'agent08/i17.py')
