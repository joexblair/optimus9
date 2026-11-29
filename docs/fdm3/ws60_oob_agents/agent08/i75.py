"""idea 75 (50-crossed rules): combo ws10r + ws30r + ws60r: idea 57 plus the ws60r armed condition (idea 21 / 44)."""
import h8, h8b, h8c, i55
N = 75
IDEA = 'combo ws10r + ws30r + ws60r: the idea-57 rule (idea-55 ws30r state + ws30r direction read on ws10r X50b extrema) plus the ws60r armed condition (a trough predicts over77 only while an over77 can still count: ws60r under 50, or not over 77 since its last cross over 50; a peak mirrored) removes the 2 wrong predictions of idea 57 (10-01 and 10-04 on 1min)'
RULE = 'X50b on ws10r; ws30r states as in idea 55; ws60r armed read causally (h8.armed)'
COND = 'trough: idea-55 state == -1 and ws30r[t] > ws30r[loc] and a77[t]; peak: state == +1 and ws30r[t] < ws30r[loc] and a23[t]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.97 on both tables AND events_predicted >= 13/17 on both AND held 7/7 on both'
def f(tb):
    s = i55.st(tb); w = h8.get(tb)['d']['ws30r']; a77, a23 = h8.armed(tb)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']] and a77[t]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']] and a23[t]), ['ws10r'])
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = lambda r: all(r[tb][0]['precision'] >= 0.97 and r[tb][0]['events_predicted'] >= 13 and h8.held(*r[tb]) >= 7 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i75.py')
