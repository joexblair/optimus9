"""idea 93 (50-crossed rules): other lines only: idea 84 with the X50 reading of a new extremum (XREF-N)."""
import h8, h8b, h8d
N = 93
IDEA = 'other lines only, combo ws10r + ws30r: the idea-84 rule with the other reading of "a new extremum for each peak and trough" (the 2 h lookback starts no earlier than the previous extremum row, as X50 did for idea 73)'
RULE = 'XREF-N on ws10r vs ws30r: known at the first cross of ws30r or of 50 after the 50 cross; min / max over [max(t - 2 h, previous extremum row), t]'
COND = 'trough: st55 == -1 and ws30r[t] > ws30r[loc]; peak: st55 == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF-N extremum at ws60r level'
YES_IF = 'precision >= 0.92 on both tables AND events_predicted >= 12/17 on both AND median lead > idea-84 lead (465 / 426 min) on both'
f = lambda tb: h8d.dir_preds(tb, h8d.st55(tb), rule=h8d.ext_xref_new(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.ext_xref_new(tb, 'ws10r', 'ws30r'))
judge = lambda r: r['1min'][0]['median_lead_min'] > 465 and r['3min'][0]['median_lead_min'] > 426 and all(r[tb][0]['precision'] >= 0.92 and r[tb][0]['events_predicted'] >= 12 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i93.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
