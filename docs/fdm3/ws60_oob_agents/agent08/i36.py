"""idea 36 (50-crossed rules): other lines only. Idea 35 with the ws30r fence at 70 / 30."""
import h8, i35
N = 36
IDEA = 'other lines only: idea 35 with the ws30r state fence at 70 / 30 (it flips at a ws30r 50 cross after the stretch went over 70 / under 30) reaches more events than idea 35 and keeps its precision within 0.02'
RULE = 'X50b on each of the five lines; ws30r state = lag_oob(ws30r, 70, 30), read over the stretch since its last 50 cross'
COND = 'trough: lag_oob(ws30r, 70, 30)[t] == -1; peak: == +1'
YES_IF = 'events_predicted >= 12/17 on both tables AND precision >= 0.709 (idea 35 minus 0.02) on both AND held >= 6/7 on both'
f = lambda tb: i35.f(tb, hi=70.0, lo=30.0)
judge = lambda r: all(r[tb][0]['events_predicted'] >= 12 and r[tb][0]['precision'] >= 0.709 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC), RULE, COND, YES_IF, f, i35.b, judge, 'agent08/i36.py')
