"""idea 62 (50-crossed rules): other lines only: idea 57 with the direction read from ws15r instead of ws30r."""
import h8, h8b, h8c, i55
N = 62
IDEA = 'other lines only, combo ws10r + ws15r + ws30r: the idea-57 rule with the positioning read taken from ws15r (ws15r higher at the ws10r trough known row than at its trough row; lower for a peak) instead of ws30r, under the idea-55 ws30r state'
RULE = 'X50b on ws10r; ws30r states as in idea 55'
COND = 'trough: idea-55 state == -1 and ws15r[t] > ws15r[loc]; peak: state == +1 and ws15r[t] < ws15r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-57 precision (0.944 / 0.933) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
def f(tb, ref='ws15r', srcs=('ws10r',)):
    s = i55.st(tb); w = h8.get(tb)['d'][ref]
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']]), list(srcs))
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.944, '3min': 0.933}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i62.py')
