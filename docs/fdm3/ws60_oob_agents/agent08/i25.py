"""idea 25 (50-crossed rules): ws30r alone under the threshold-free idea-23 structure."""
import h8, i23
N = 25
SRCS = ['ws30r']
IDEA = 'ws30r extrema alone (X50b) under the idea-23 structure (trough while ws60r < 50 and ws60r already under 23 since its last cross under 50; peak mirrored) keep the all-five-lines precision, events and lead'
RULE = 'X50b on ws30r'
COND = 'idea-23 structure on ws30r extrema only; base = all ws30r X50b extrema, at ws60r level'
YES_IF = 'precision >= level base + 0.30 on both tables AND held >= 6/7 on both AND events_predicted >= 14/17 on both AND median lead >= 300 min on both'
judge = lambda r: h8.lift(r, 0.30, 6) and all(r[tb][0]['events_predicted'] >= 14 and (r[tb][0]['median_lead_min'] or 0) >= 300 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, SRCS + ['ws60r'], RULE, COND, YES_IF, lambda tb: i23.f(tb, SRCS), lambda tb: i23.b(tb, SRCS), judge, 'agent08/i25.py')
