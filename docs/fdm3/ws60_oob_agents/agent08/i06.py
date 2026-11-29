"""idea 6: any-line extremum while ws60r sits in the 12-point band just inside the oob it will cross."""
import h8
N = 6
IDEA = 'any X50b extremum of the five lines predicts when ws60r is within 12 points inside the oob fence: trough with 65 <= ws60r < 77 -> over77, peak with 23 < ws60r <= 35 -> under23'
RULE = 'X50b on each of the five lines'
COND = 'trough: 65 <= ws60r[t_known] < 77; peak: 23 < ws60r[t_known] <= 35 (band read from the idea-5 diagnostic before this run)'
YES_IF = 'precision >= base + 0.15 on both tables AND held >= 5/7 days on both tables'
def f(tb):
    w = h8.get(tb)['d']['ws60r']
    return [p for ln in h8.SRC for p in h8.P([e for e in h8.X(tb, ln, 'x50b') if (e['kind'] == 'trough' and 65 <= w[e['t']] < 77) or (e['kind'] == 'peak' and 23 < w[e['t']] <= 35)])]
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.15, 5), 'agent08/i06.py')
