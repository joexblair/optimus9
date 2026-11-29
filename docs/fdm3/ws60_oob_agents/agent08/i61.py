"""idea 61 (50-crossed rules): other lines only: ws10r extrema, ws30r lag_oob state only (idea 38) + the idea-57 ws30r direction."""
import h8, h8b, h8c, i60
N = 61
IDEA = 'other lines only, combo ws10r + ws30r: the idea-38 rule (ws30r lag_oob state alone: 0.806 / 0.811, 12/17 events) plus the idea-57 positioning read (ws30r moved the same way as ws10r from the extremum row to its known row) reaches precision >= 0.90 with 12/17 events'
RULE = 'X50b on ws10r; ws30r lag_oob(77, 23)'
COND = 'trough: lag_oob(ws30r)[t] == -1 and ws30r[t] > ws30r[loc]; peak: lag_oob(ws30r)[t] == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
f = lambda tb: i60.f(tb, ('ws10r',), lambda t: h8b.lag_oob(t, 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.90, '3min': 0.90}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i61.py')
