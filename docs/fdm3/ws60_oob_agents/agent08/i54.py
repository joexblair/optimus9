"""idea 54 (50-crossed rules): other lines only, combo ws10r + ws30r: ws10r extrema under the idea-51 ws30r relative depth."""
import h8, h8c, i51
N = 54
SRCS = ['ws10r']
IDEA = 'other lines only, combo ws10r + ws30r, threshold-free: a ws10r X50b trough predicts over77 when ws30r last known trough is deeper below 50 than its last known peak is above 50 (idea-51 state); a ws10r peak predicts under23 when the ws30r peak is the further from 50'
RULE = 'X50b on ws10r; ws30r last trough / peak = X50b 2 h values, known at their 50 cross'
COND = 'trough: rel_depth(ws30r)[t] == -1; peak: rel_depth(ws30r)[t] == +1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-38 precision (0.806 / 0.811) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
judge = h8c.judge_vs({'1min': 0.806, '3min': 0.811}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, lambda tb: i51.f(tb, SRCS), lambda tb: i51.b(tb, SRCS), judge, 'agent08/i54.py')
