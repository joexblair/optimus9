"""idea 86 (50-crossed rules): other lines only: idea 84 with the ws10r extremum known at its cross of ws15r."""
import h8, h8b, h8d
N = 86
IDEA = 'other lines only, combo ws10r + ws15r + ws30r: the idea-84 rule with the ws10r extremum known at its first cross back over / under ws15r (or 50, if first) instead of ws30r: the faster reference knows the extremum earlier and lengthens the lead again'
RULE = 'XREF on ws10r with ref ws15r (after a cross under 50 the trough is known at the first cross over ws15r or over 50; 2 h min; peak mirrored)'
COND = 'trough: st55(ws30r) == -1 and ws30r[t] > ws30r[loc]; peak: st55 == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF(ws15r) extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND median lead > idea-84 lead (465 / 426 min) on both'
def X(tb):
    h8.get(tb).setdefault('xc', {})[('ws10r', 'xr15', None)] = h8d.ext_xref(tb, 'ws10r', 'ws15r')
    return 'xr15'
f = lambda tb: h8d.dir_preds(tb, h8d.st55(tb), rule=X(tb))
b = lambda tb: h8b.all_src(tb, ['ws10r'], X(tb))
judge = lambda r: r['1min'][0]['median_lead_min'] > 465 and r['3min'][0]['median_lead_min'] > 426 and all(r[tb][0]['precision'] >= 0.90 and r[tb][0]['events_predicted'] >= 12 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws15r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i86.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
