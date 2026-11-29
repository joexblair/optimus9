"""idea 59 (50-crossed rules): other lines only: the idea-57 rule on the extrema of all five lines."""
import h8, h8b, h8c, i55
N = 59
IDEA = 'other lines only: the idea-57 rule (idea-55 ws30r state agreed, and ws30r moved the same way as the line from the extremum row to its known row) on the X50b extrema of all five lines lengthens the lead of ws10r alone (383.5 / 397.5 min) and keeps precision >= 0.90'
RULE = 'X50b on each of the five lines (loc = the row the extremum sits on, t = its 50 cross); ws30r states as in idea 55'
COND = 'trough: idea-55 state == -1 and ws30r[t] > ws30r[loc]; peak: state == +1 and ws30r[t] < ws30r[loc]; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND median lead >= 450 min on both AND held >= 6/7 on both'
def f(tb, srcs=h8.SRC):
    s = i55.st(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']]), list(srcs))
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, list(srcs))
judge = lambda r: all(r[tb][0]['precision'] >= 0.90 and r[tb][0]['events_predicted'] >= 12 and (r[tb][0]['median_lead_min'] or 0) >= 450 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i59.py')
