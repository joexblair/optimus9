"""idea 87 (50-crossed rules): combo ws10r + ws30r + ws60r: idea 84 with the ws30r state read at ws30r's cross of ws60r."""
import h8, h8b, h8d
N = 87
IDEA = 'combo ws10r + ws30r + ws60r, positioning against the next slower line at both levels: the idea-84 rule (ws10r extremum known at its cross of ws30r) with the ws30r state also read against its own slower line: each ws30r trough is known at its first cross back over ws60r (or 50, if first), and the state is -1 when that trough was < 23 and it is deeper below 50 than the last such ws30r peak is above 50 (the idea-55 agreement on these extrema); peak mirrored'
RULE = 'XREF on ws10r vs ws30r and on ws30r vs ws60r (first cross of the slower line or of 50 after the 50 cross; 2 h min / max)'
COND = 'state = lag_rule(ws30r, XREF vs ws60r) where it agrees with rel_depth on the same extrema; trough of ws10r: state == -1 and ws30r[t] > ws30r[loc]; peak: state == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND median lead > idea-84 lead (465 / 426 min) on both'
def f(tb):
    r10 = h8d.reg_xref(tb, 'ws10r', 'ws30r'); r30 = h8d.reg_xref(tb, 'ws30r', 'ws60r')
    return h8d.dir_preds(tb, h8d.st_rule(tb, 'ws30r', r30), rule=r10)
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: r['1min'][0]['median_lead_min'] > 465 and r['3min'][0]['median_lead_min'] > 426 and all(r[tb][0]['precision'] >= 0.90 and r[tb][0]['events_predicted'] >= 12 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i87.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
