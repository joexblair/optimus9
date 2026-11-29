"""idea 53 (50-crossed rules): other lines only. ws30r relative depth read over whole stretches between 50 crosses."""
import h8, h8b, h8c
N = 53
IDEA = 'other lines only, threshold-free: idea 51 with the ws30r depth read over the whole stretch between its 50 crosses (as idea 35 did for idea 31): any X50b trough of the five lines predicts over77 when the latest ws30r stretch below 50 went deeper than the stretch above 50 before or after it went high; a peak mirrors it'
RULE = 'X50b on each of the five lines; ws30r stretch = the rows between two of its 50 crosses, its min / max known at the 50 cross that ends it'
COND = 'trough: stretch_rel(ws30r)[t] == -1; peak: stretch_rel(ws30r)[t] == +1; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= idea-35 precision (0.729 / 0.729) on both tables AND events_predicted >= 11/17 on both AND held >= 6/7 on both'
f = lambda tb, srcs=h8.SRC, ref='ws30r': h8c.preds_by_state(tb, h8c.stretch_rel(tb, ref), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = h8c.judge_vs({'1min': 0.729, '3min': 0.729}, 11, 6)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, b, judge, 'agent08/i53.py')
