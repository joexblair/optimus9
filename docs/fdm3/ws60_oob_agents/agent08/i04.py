"""idea 4: ws30r X50b extremum on the same side of 50 as ws60r is NOT: trough while ws60r >= 50, peak while ws60r <= 50."""
import h8
N = 4
IDEA = 'a ws30r trough known while ws60r >= 50 predicts over77, a ws30r peak known while ws60r <= 50 predicts under23 (rule X50b)'
RULE = 'X50b (see i03)'
COND = 'trough: ws60r[t_known] >= 50; peak: ws60r[t_known] <= 50'
YES_IF = 'precision >= base + 0.10 on both tables AND held >= 5/7 days on both tables'
def f(tb):
    w = h8.get(tb)['d']['ws60r']
    return h8.P([e for e in h8.X(tb, 'ws30r', 'x50b') if (e['kind'] == 'trough' and w[e['t']] >= 50) or (e['kind'] == 'peak' and w[e['t']] <= 50)])
b = lambda tb: h8.P(h8.X(tb, 'ws30r', 'x50b'))
h8.do(N, IDEA, ['ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.10, 5), 'agent08/i04.py')
