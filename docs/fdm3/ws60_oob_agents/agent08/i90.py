"""idea 90 (50-crossed rules): other lines only: the idea-84 rule with ws5r extrema read against ws30r."""
import h8, h8b, h8d
N = 90
IDEA = 'other lines only, combo ws5r + ws30r: the idea-84 rule (idea-55 ws30r state + direction read, extremum known at the cross of ws30r) with ws5r as the predicting line instead of ws10r'
RULE = 'XREF on ws5r vs ws30r (after a cross under 50 the trough is known at the first cross over ws30r or over 50; 2 h min; peak mirrored)'
COND = 'trough: st55 == -1 and ws30r[t] > ws30r[loc]; peak: st55 == +1 and ws30r[t] < ws30r[loc]; base = every ws5r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND median lead >= 400 min on both'
f = lambda tb: h8d.dir_preds(tb, h8d.st55(tb), srcs=('ws5r',), rule=h8d.reg_xref(tb, 'ws5r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws5r'], h8d.reg_xref(tb, 'ws5r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.90 and r[tb][0]['events_predicted'] >= 12 and (r[tb][0]['median_lead_min'] or 0) >= 400 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws5r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i90.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
