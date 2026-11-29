"""idea 27 (50-crossed rules): other lines only, ws30r alone: its own extremum read against its own last oob cross."""
import h8, h8b, i26
N = 27
SRCS = ['ws30r']
IDEA = 'other lines only, ws30r alone: a ws30r X50b trough predicts over77 when ws30r last crossed under 23 more recently than over 77; a ws30r peak predicts under23 when it last crossed over 77 (the idea-26 gate on ws30r own extrema only)'
RULE = 'X50b on ws30r'
COND = 'trough: lastoob(ws30r)[t] == -1; peak: lastoob(ws30r)[t] == +1; base = every ws30r X50b extremum at ws60r level. A diagnostic run before this entry showed 39/52 on both tables (stated so the yes_if is read with it)'
YES_IF = 'precision >= level base + 0.15 on both tables AND held >= 5/7 on both AND events_predicted >= 8/17 on both'
judge = lambda r: h8.lift(r, 0.15, 5) and all(r[tb][0]['events_predicted'] >= 8 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, SRCS, RULE, COND, YES_IF, lambda tb: i26.f(tb, SRCS), lambda tb: i26.b(tb, SRCS), judge, 'agent08/i27.py')
