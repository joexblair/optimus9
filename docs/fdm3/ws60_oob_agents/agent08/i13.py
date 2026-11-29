"""idea 13: does the source extremum add anything over the idea-12 ws60r gate read on every row?"""
import h8, numpy as np, i12
N = 13
IDEA = 'the idea-12 gate fires only on source-line extremum rows; the same gate read on EVERY row (no extremum) is the comparison: the extremum is useful if it lifts precision'
RULE = 'X50b on each of the five lines (idea 12) against no extremum'
COND = 'idea 12; base here = every in-window row where the idea-12 ws60r gate holds, trough side -> over77, peak side -> under23'
YES_IF = 'idea-12 precision >= every-row-gate precision + 0.03 on both tables'
def every_row(tb):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); L = g['L']; out = []
    for t in range(g['w0'], len(w)):
        dl = lo[t] <= 8; dh = hi[t] >= 92; ch = w[t] - w[max(0, t - L)]
        tr = dl or (not dh and (65 <= w[t] < 77 or (ch >= 20 and w[t] < 77)))
        pk = dh or (not dl and (23 < w[t] <= 35 or (-ch >= 20 and w[t] > 23)))
        if tr and not pk:
            out.append((t, 'over77'))
        elif pk and not tr:
            out.append((t, 'under23'))
    return out
judge = lambda r: all(r[tb][0]['precision'] >= r[tb][1]['precision'] + 0.03 for tb in r)
h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, i12.f, every_row, judge, 'agent08/i13.py')
