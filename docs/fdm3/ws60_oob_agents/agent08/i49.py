"""idea 49 (50-crossed rules): ws15r alone under the threshold-free idea-23 structure (ws15r + ws60r)."""
import h8, i23
N = 49
SRCS = ['ws15r']
IDEA = 'ws15r extrema alone (X50b) under the idea-23 structure (trough while ws60r < 50 and ws60r already under 23 since its last cross under 50; peak mirrored) match ws10r alone (idea 45: 0.938 / 0.929, 14/17 events, lead 527.5 / 526.5 min) on precision, events and lead'
RULE = 'X50b on ws15r'
COND = 'idea-23 structure on ws15r extrema only; base = every ws15r X50b extremum at ws60r level'
YES_IF = 'precision >= 0.92 on both tables AND events_predicted >= 14/17 on both AND median lead >= 527.5 min on both'
judge = lambda r: all(r[tb][0]['precision'] >= 0.92 and r[tb][0]['events_predicted'] >= 14 and (r[tb][0]['median_lead_min'] or 0) >= 527.5 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, SRCS + ['ws60r'], RULE, COND, YES_IF, lambda tb: i23.f(tb, SRCS), lambda tb: i23.b(tb, SRCS), judge, 'agent08/i49.py')
