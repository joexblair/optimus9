"""idea 24 (50-crossed rules): ws3r alone under the idea-21 gate (gate + armed)."""
import h8, i21
N = 24
SRCS = ['ws3r']
IDEA = 'ws3r extrema alone (X50b) under the idea-21 ws60r gate (gate + armed) keep the all-five-lines precision, events and lead'
RULE = 'X50b on ws3r'
COND = 'idea-21 gate on ws3r extrema only; base = all ws3r X50b extrema, at ws60r level'
YES_IF = 'precision >= 0.95 on both tables AND held >= 6/7 on both AND events_predicted >= 16/17 on both AND median lead >= 230 min on both'
judge = lambda r: all(r[tb][0]['precision'] >= 0.95 and h8.held(*r[tb]) >= 6 and r[tb][0]['events_predicted'] >= 16 and (r[tb][0]['median_lead_min'] or 0) >= 230 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, SRCS + ['ws60r'], RULE, COND, YES_IF, lambda tb: i21.f(tb, SRCS), lambda tb: i21.b(tb, SRCS), judge, 'agent08/i24.py')
