"""idea 67 (50-crossed rules): other lines only: the idea-66 ws30r duration state plus the idea-57 ws30r direction read."""
import h8, h8b, h8c, i60
N = 67
IDEA = 'other lines only, combo ws10r + ws30r, x-axis positioning twice: the idea-66 rule (ws30r stretch durations) plus the idea-57 read (ws30r higher at the ws10r trough known row than at the trough row; lower for a peak) keeps 12+ events with precision >= 0.85'
RULE = 'X50b on ws10r; ws30r stretch_dur'
COND = 'trough: stretch_dur(ws30r)[t] == -1 and ws30r[t] > ws30r[loc]; peak: == +1 and ws30r[t] < ws30r[loc]; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.85 on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
f = lambda tb: i60.f(tb, ('ws10r',), lambda t: h8c.stretch_dur(t, 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'])
judge = h8c.judge_vs({'1min': 0.85, '3min': 0.85}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i67.py')
