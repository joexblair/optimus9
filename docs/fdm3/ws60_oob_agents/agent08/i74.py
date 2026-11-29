"""idea 74 (50-crossed rules): other lines only: the idea-68 majority ws30r state + direction read on ws10r X50 extrema."""
import h8, h8b, h8c, i68
N = 74
IDEA = 'other lines only, combo ws10r + ws30r: the idea-68 rule (majority of the three ws30r states + the ws30r direction read) on ws10r X50 extrema (idea-73 reading) gives 13+ events with the longer X50 lead'
RULE = 'X50 on ws10r; ws30r states lag_oob(77, 23), rel_depth (X50b values), stretch_dur (majority)'
COND = 'trough: majority == -1 and ws30r[t] > ws30r[loc]; peak: majority == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50 extremum at ws60r level'
YES_IF = 'precision >= 0.88 on both tables AND events_predicted >= 13/17 on both AND median lead >= 400 min on both AND held >= 6/7 on both'
def f(tb):
    s = i68.maj(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']]), ['ws10r'], 'x50')
b = lambda tb: h8b.all_src(tb, ['ws10r'], 'x50')
judge = lambda r: all(r[tb][0]['precision'] >= 0.88 and r[tb][0]['events_predicted'] >= 13 and (r[tb][0]['median_lead_min'] or 0) >= 400 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i74.py')
