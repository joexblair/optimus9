"""idea 76 (50-crossed rules): other lines only: a vote of the last deep extremum of ws10r, ws15r and ws30r."""
import numpy as np
import h8, h8b, h8c, h8d
N = 76
IDEA = 'other lines only, the depth of multiple lines: the state is the majority vote of last_deep on ws10r, ws15r and ws30r (each line: +1 when its last known X50b extremum beyond the fence was a peak > 77, -1 when it was a trough < 23); a ws10r X50b trough predicts over77 when the vote is -1 and ws30r rose from the trough row to the known row (idea-57 read); a peak mirrors it'
RULE = 'X50b on ws10r, ws15r, ws30r (2 h lookback, known at the 50 cross); last_deep fence 77 / 23'
COND = 'vote = sign(last_deep(ws10r) + last_deep(ws15r) + last_deep(ws30r)); trough: vote == -1 and ws30r[t] > ws30r[loc]; peak: vote == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
def vote(tb):
    s = sum(h8b.last_deep(tb, ln) for ln in ('ws10r', 'ws15r', 'ws30r'))
    return np.sign(s).astype(int)
f = lambda tb: h8d.dir_preds(tb, vote(tb))
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 13, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i76.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
