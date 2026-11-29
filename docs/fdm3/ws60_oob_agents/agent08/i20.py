"""idea 20: idea 12 with the ws60r 2 h change gate loosened from 20 to 15 (seeking lead)."""
import h8, i12
N = 20
IDEA = 'loosening the idea-12 ws60r 2 h change gate from >= 20 to >= 15 lengthens the lead and keeps precision (all five lines)'
RULE = 'X50b on each of the five lines'
COND = 'idea-12 gate with rise2h >= 15 (fall2h >= 15 for peaks); base = all X50b extrema of the five lines'
YES_IF = 'precision >= 0.85 on both tables AND held >= 5/7 on both AND alt_predicted >= 15/16 on both AND alt median lead >= 230 min on both (idea 12 gave 224 / 225)'
judge = lambda r: all(r[tb][0]['precision'] >= 0.85 and h8.held(*r[tb]) >= 5 and r[tb][0]['alt_predicted'] >= 15 and (r[tb][0]['alt_median_lead_min'] or 0) >= 230 for tb in r)
h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, lambda tb: i12.f(tb, h8.SRC, 15), lambda tb: i12.b(tb), judge, 'agent08/i20.py')
