"""idea 66 (50-crossed rules): other lines only, x-axis positioning of one line: ws30r time below 50 vs time above 50."""
import h8, h8b, h8c
N = 66
IDEA = 'other lines only, combo ws10r + ws30r, x-axis positioning of ws30r alone (no depth): a ws10r X50b trough predicts over77 when ws30r last completed stretch below 50 lasted longer than its last completed stretch above 50; a ws10r peak predicts under23 when the stretch above 50 lasted longer'
RULE = 'X50b on ws10r; ws30r stretch = the rows between two of its 50 crosses, its duration known at the 50 cross that ends it'
COND = 'trough: stretch_dur(ws30r)[t] == -1; peak: == +1; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-54 precision (0.797 / 0.772, ws30r relative depth alone) on both tables AND events_predicted >= 12/17 on both AND held >= 6/7 on both'
f = lambda tb, srcs=('ws10r',), ref='ws30r': h8c.preds_by_state(tb, h8c.stretch_dur(tb, ref), srcs)
b = lambda tb, srcs=('ws10r',): h8b.all_src(tb, list(srcs))
judge = h8c.judge_vs({'1min': 0.797, '3min': 0.772}, 12, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i66.py')
