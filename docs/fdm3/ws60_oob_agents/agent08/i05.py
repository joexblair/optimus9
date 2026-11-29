"""idea 5: the ws60r-side condition of idea 4 applied to the extrema of all five lines (any line)."""
import h8
N = 5
IDEA = 'any extremum of ws3r, ws5r, ws10r, ws15r or ws30r (rule X50b) predicts when ws60r is on the far side of 50 from it: trough with ws60r >= 50 -> over77, peak with ws60r <= 50 -> under23'
RULE = 'X50b on each of the five lines'
COND = 'trough: ws60r[t_known] >= 50; peak: ws60r[t_known] <= 50; any of the five lines'
YES_IF = 'precision >= base + 0.10 on both tables AND held >= 5/7 days on both tables'
def f(tb):
    w = h8.get(tb)['d']['ws60r']
    return [p for ln in h8.SRC for p in h8.P([e for e in h8.X(tb, ln, 'x50b') if (e['kind'] == 'trough' and w[e['t']] >= 50) or (e['kind'] == 'peak' and w[e['t']] <= 50)])]
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.10, 5), 'agent08/i05.py')
