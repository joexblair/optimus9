"""idea 84 (50-crossed rules): other lines only: idea 57 with the ws10r extremum known when ws10r crosses ws30r."""
import h8, h8b, h8d
N = 84
IDEA = 'other lines only, combo ws10r + ws30r, positioning of the lines with respect to each other: the idea-57 rule (idea-55 ws30r state + ws30r direction read) with each ws10r trough known at the first row ws10r crosses back over ws30r (or back over 50, if that comes first) after its cross under 50; a peak mirrored. It knows the extremum earlier than the 50 cross and lengthens the lead'
RULE = 'XREF on ws10r with ref ws30r: after a cross under 50, the trough is known at the first cross over ws30r or over 50; value = 2 h min, loc = its row; one per 50 cross; peak mirrored'
COND = 'trough: st55 == -1 and ws30r[t] > ws30r[loc]; peak: st55 == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 12/17 on both AND median lead > idea-57 lead (383.5 / 397.5 min) on both'
def X(tb):
    h8.get(tb).setdefault('xc', {})[('ws10r', 'xr30', None)] = h8d.ext_xref(tb, 'ws10r', 'ws30r')
    return 'xr30'
f = lambda tb: h8d.dir_preds(tb, h8d.st55(tb), rule=X(tb))
b = lambda tb: h8b.all_src(tb, ['ws10r'], X(tb))
judge = lambda r: r['1min'][0]['median_lead_min'] > 383.5 and r['3min'][0]['median_lead_min'] > 397.5 and all(r[tb][0]['precision'] >= 0.90 and r[tb][0]['events_predicted'] >= 12 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i84.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
