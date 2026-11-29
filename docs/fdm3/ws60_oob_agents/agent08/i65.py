"""idea 65 (50-crossed rules): ws10r extrema under the idea-23 ws60r structure (idea 45) plus the idea-57 ws30r direction read."""
import h8, h8b, h8c
N = 65
IDEA = 'combo ws10r + ws30r + ws60r: the idea-45 rule (ws10r X50b extrema under the idea-23 ws60r structure: 45/48, 42/39, 14/17 events) plus the idea-57 positioning read (ws30r higher at the ws10r trough known row than at the trough row; lower for a peak) removes the wrong predictions and keeps the events and lead'
RULE = 'X50b on ws10r; ws60r structure as in idea 23'
COND = 'trough: ws60r[t] < 50 and lo[t] < 23 and ws30r[t] > ws30r[loc]; peak: ws60r[t] > 50 and hi[t] > 77 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.97 on both tables AND events_predicted >= 14/17 on both AND median lead >= 500 min on both AND held >= 6/7 on both'
def f(tb, srcs=('ws10r',)):
    g = h8.get(tb); w = g['d']['ws60r']; lo, hi = h8.seg_ext(tb); v = g['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and w[t] < 50 and lo[t] < 23 and v[t] > v[e['loc']]) or (k == 'peak' and w[t] > 50 and hi[t] > 77 and v[t] < v[e['loc']]), list(srcs))
b = lambda tb, srcs=('ws10r',): h8b.all_src(tb, list(srcs))
judge = lambda r: all(r[tb][0]['precision'] >= 0.97 and r[tb][0]['events_predicted'] >= 14 and (r[tb][0]['median_lead_min'] or 0) >= 500 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i65.py')
