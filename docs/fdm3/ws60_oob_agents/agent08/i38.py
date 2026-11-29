"""idea 38 (50-crossed rules): other lines only, combo ws10r + ws30r: ws10r extrema under the idea-35 ws30r state."""
import h8, i35
N = 38
SRCS = ['ws10r']
IDEA = 'other lines only, combo ws10r + ws30r: a ws10r X50b trough predicts over77 when ws30r last crossed back over 50 after going under 23 in that stretch (idea-35 state); a ws10r peak predicts under23 when ws30r last crossed back under 50 after going over 77'
RULE = 'X50b on ws10r; ws30r state = lag_oob(ws30r, 77, 23) read over the stretch since its last 50 cross'
COND = 'trough: lag_oob(ws30r)[t] == -1; peak: == +1; base = every ws10r X50b extremum at ws60r level. A per-line breakdown of idea 35, run before this entry, showed 50/62 (1min) and 43/53 (3min), 12/17 events (stated so the yes_if is read with it)'
YES_IF = 'precision >= level base + 0.25 on both tables AND held >= 6/7 on both AND events_predicted >= 12/17 on both'
judge = lambda r: h8.lift(r, 0.25, 6) and all(r[tb][0]['events_predicted'] >= 12 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, lambda tb: i35.f(tb, SRCS), lambda tb: i35.b(tb, SRCS), judge, 'agent08/i38.py')
