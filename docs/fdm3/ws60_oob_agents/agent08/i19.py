"""idea 19: the idea-12 gate on ws30r extrema only (the fastest source line)."""
import h8, i12, sys
N = 19
SRCS = ['ws3r']
IDEA = 'ws3r extrema alone (X50b) under the idea-12 ws60r gate keep the precision, the alt coverage and the lead of all five lines'
RULE = 'X50b on ws3r'
COND = 'idea-12 gate (ws60r lo<=8 / hi>=92 deep gate, 65-77 / 23-35 band, 2 h change >= 20), on ws3r extrema only; base = all ws3r X50b extrema'
YES_IF = 'precision >= 0.85 on both tables AND held >= 5/7 on both AND alt_predicted >= 12/16 on both AND alt median lead >= 150 min on both'
judge = lambda r: all(r[tb][0]['precision'] >= 0.85 and h8.held(*r[tb]) >= 5 and r[tb][0]['alt_predicted'] >= 12 and (r[tb][0]['alt_median_lead_min'] or 0) >= 150 for tb in r)
h8.do(N, IDEA, SRCS + ['ws60r'], RULE, COND, YES_IF, lambda tb: i12.f(tb, SRCS), lambda tb: i12.b(tb, SRCS), judge, 'agent08/i19.py')
