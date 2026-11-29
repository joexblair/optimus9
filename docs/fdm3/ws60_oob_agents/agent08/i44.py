"""idea 44 (50-crossed rules): combo ws10r + ws30r + ws60r: idea 38 plus the HIS 1129 armed condition read from ws60r."""
import h8, h8b
N = 44
IDEA = 'combo ws10r + ws30r + ws60r: the idea-38 rule plus the armed condition (a trough predicts over77 only while an over77 can still count: ws60r under 50, or ws60r not over 77 since its last cross over 50; a peak mirrors it) raises the idea-38 precision without losing events'
RULE = 'X50b on ws10r; ws30r state = lag_oob(ws30r, 77, 23) as in idea 35; armed from ws60r as in idea 21 (h8.armed)'
COND = 'trough: lag_oob(ws30r)[t] == -1 and armed77[t]; peak: lag_oob(ws30r)[t] == +1 and armed23[t]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-38 precision + 0.05 (0.856 / 0.861) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
def f(tb, srcs=('ws10r',)):
    s = h8b.lag_oob(tb, 'ws30r'); a77, a23 = h8.armed(tb)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and a77[t]) or (k == 'peak' and s[t] == 1 and a23[t]), list(srcs))
b = lambda tb, srcs=('ws10r',): h8b.all_src(tb, list(srcs))
judge = lambda r: r['1min'][0]['precision'] >= 0.856 and r['3min'][0]['precision'] >= 0.861 and all(r[tb][0]['events_predicted'] >= 12 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i44.py')
