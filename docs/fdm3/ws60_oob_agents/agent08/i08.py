"""idea 8 (idea 7 widened): any-line extremum while ws60r's own 2 h lookback extremum is deep (min <= 15 for a trough, max >= 85 for a peak)."""
import h8
import numpy as np
N = 8
IDEA = 'any X50b extremum of the five lines predicts when ws60r went deep in the 2 h lookback: trough with min(ws60r[t-2h..t]) <= 15 -> over77, peak with max(ws60r[t-2h..t]) >= 85 -> under23'
RULE = 'X50b on each of the five lines; ws60r depth = min / max of ws60r over [t_known - 2 h, t_known]'
COND = 'trough: ws60r 2 h min <= 15; peak: ws60r 2 h max >= 85 (15 / 85: idea 7 widened to reach the days it missed)'
YES_IF = 'precision >= base + 0.15 on both tables AND held >= 5/7 days on both tables AND alt_predicted >= 9/16 on both tables AND alt median lead >= 120 min on both tables'
def f(tb):
    g = h8.get(tb); w = g['d']['ws60r']; L = g['L']
    out = []
    for ln in h8.SRC:
        for e in h8.X(tb, ln, 'x50b'):
            seg = w[max(0, e['t'] - L):e['t'] + 1]
            if (e['kind'] == 'trough' and seg.min() <= 15) or (e['kind'] == 'peak' and seg.max() >= 85):
                out.append((e['t'], h8.side_of(e['kind'])))
    return out
b = lambda tb: [p for ln in h8.SRC for p in h8.P(h8.X(tb, ln, 'x50b'))]
judge = lambda r: h8.lift(r, 0.15, 5) and all(r[tb][0]['alt_predicted'] >= 9 and r[tb][0]['alt_median_lead_min'] is not None and r[tb][0]['alt_median_lead_min'] >= 120 for tb in r)
h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i08.py')
