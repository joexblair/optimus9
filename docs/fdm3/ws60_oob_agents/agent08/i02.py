"""idea 2: ws30r trough depth <= 20 / peak height >= 80 (rule X50)."""
import h8
N = 2
IDEA = 'a deep ws30r extremum (trough <= 20, peak >= 80, rule X50) predicts the next ws60r-to-oob better than every ws30r extremum'
RULE = 'X50 (see h8.ext_x50): known at the 50 cross that ends the search, value = 2 h lookback min / max'
COND = 'trough val <= 20 -> over77; peak val >= 80 -> under23'
YES_IF = 'precision >= base + 0.10 on both tables AND held >= 5/7 days on both tables'
f = lambda tb: h8.P([e for e in h8.X(tb, 'ws30r') if (e['kind'] == 'trough' and e['val'] <= 20) or (e['kind'] == 'peak' and e['val'] >= 80)])
b = lambda tb: h8.P(h8.X(tb, 'ws30r'))
h8.do(N, IDEA, ['ws30r'], RULE, COND, YES_IF, f, b, lambda r: h8.lift(r, 0.10, 5), 'agent08/i02.py')
