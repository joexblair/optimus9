"""idea 3: ws30r extrema by rule X50b (full 2 h lookback, duplicates skipped) against rule X50."""
import h8
N = 3
IDEA = 'ws30r extrema found with the full 2 h lookback (rule X50b, a repeat of the previous extremum row makes nothing) predict the next ws60r-to-oob better than rule X50'
RULE = 'X50b: known at the 50 cross that ends the search; value = min / max over the full 2 h lookback; a min / max on the previous trough / peak row is not a new extremum'
COND = 'none (the rule is the idea); base = rule X50 extrema of ws30r'
YES_IF = 'precision >= base + 0.05 on both tables AND held >= 4/7 days on both tables'
f = lambda tb: h8.P(h8.X(tb, 'ws30r', 'x50b'))
b = lambda tb: h8.P(h8.X(tb, 'ws30r', 'x50'))
h8.do(N, IDEA, ['ws30r'], RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.05, 4), 'agent08/i03.py')
