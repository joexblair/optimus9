"""idea 47 (50-crossed rules): all five lines + ws30r state + ws60r armed (idea 44 on all five source lines)."""
import h8, i44
N = 47
IDEA = 'the idea-44 rule (ws30r state + ws60r armed) on the extrema of all five source lines reaches more events than ws10r alone and keeps precision >= 0.85'
RULE = 'X50b on each of the five lines; ws30r state = lag_oob(ws30r, 77, 23); armed from ws60r as in idea 21'
COND = 'trough: lag_oob(ws30r)[t] == -1 and armed77[t]; peak: lag_oob(ws30r)[t] == +1 and armed23[t]; base = every X50b extremum of the five lines at ws60r level'
YES_IF = 'precision >= 0.85 on both tables AND events_predicted >= 13/17 on both AND held >= 6/7 on both'
judge = lambda r: all(r[tb][0]['precision'] >= 0.85 and r[tb][0]['events_predicted'] >= 13 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, lambda tb: i44.f(tb, h8.SRC), lambda tb: i44.b(tb, h8.SRC), judge, 'agent08/i47.py')
