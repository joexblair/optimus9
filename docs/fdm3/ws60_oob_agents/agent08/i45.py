"""idea 45 (50-crossed rules): ws10r alone under the threshold-free idea-23 structure (ws10r + ws60r)."""
import h8, i23
N = 45
SRCS = ['ws10r']
IDEA = 'ws10r extrema alone (X50b) under the idea-23 structure (trough while ws60r < 50 and ws60r already under 23 since its last cross under 50; peak mirrored) beat the idea-44 combo (ws10r + ws30r state + armed) on precision and lead with as many events'
RULE = 'X50b on ws10r'
COND = 'idea-23 structure on ws10r extrema only; base = every ws10r X50b extremum at ws60r level'
YES_IF = 'precision >= idea-44 precision (0.906 / 0.891) on both tables AND events_predicted >= 12/17 on both AND median lead >= 484.5 min on both'
judge = lambda r: r['1min'][0]['precision'] >= 0.906 and r['3min'][0]['precision'] >= 0.891 and all(r[tb][0]['events_predicted'] >= 12 and (r[tb][0]['median_lead_min'] or 0) >= 484.5 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, SRCS + ['ws60r'], RULE, COND, YES_IF, lambda tb: i23.f(tb, SRCS), lambda tb: i23.b(tb, SRCS), judge, 'agent08/i45.py')
