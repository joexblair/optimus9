"""idea 60 (50-crossed rules): other lines only: ws10r extrema, ws30r relative depth state only (idea 54) + the idea-57 ws30r direction."""
import h8, h8b, h8c
N = 60
IDEA = 'other lines only, combo ws10r + ws30r: the idea-54 rule (ws30r relative depth state alone, 13/17 / 12/17 events) plus the idea-57 positioning read (ws30r moved the same way as ws10r from the extremum row to its known row) keeps 12+ events with precision >= 0.90'
RULE = 'X50b on ws10r; ws30r rel_depth (X50b 2 h values)'
COND = 'trough: rel_depth(ws30r)[t] == -1 and ws30r[t] > ws30r[loc]; peak: rel_depth(ws30r)[t] == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level. A per-line breakdown of idea 59, run before this entry, gave ws10r 34/36, the other lines 0.79 to 0.84'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
def f(tb, srcs=('ws10r',), state=None):
    s = h8c.rel_depth(tb, 'ws30r') if state is None else state(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']]), list(srcs))
b = lambda tb, srcs=('ws10r',): h8b.all_src(tb, list(srcs))
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i60.py')
