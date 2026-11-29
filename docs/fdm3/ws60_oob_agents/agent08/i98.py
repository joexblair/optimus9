"""idea 98 (50-crossed rules): combo ws10r + ws30r + ws60r: the idea-95 rule without the ws30r state (armed + direction read only)."""
import h8, h8b, h8d
N = 98
IDEA = 'combo ws10r + ws30r + ws60r: the idea-95 rule with the ws30r state removed: a ws10r XREF-N trough predicts over77 when ws30r rose from the trough row to the known row and over77 is armed; a peak mirrors it. It tests whether the ws60r armed condition does the work of the ws30r state'
RULE = 'XREF-N on ws10r vs ws30r; ws60r armed (h8.armed)'
COND = 'trough: ws30r[t] > ws30r[loc] and a77[t]; peak: ws30r[t] < ws30r[loc] and a23[t]; base = every ws10r XREF-N extremum at ws60r level'
YES_IF = 'precision >= 0.95 on both tables AND events_predicted >= 14/17 on both AND median lead >= 426 min on both'
def f(tb):
    a77, a23 = h8.armed(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and w[t] > w[e['loc']] and a77[t]) or (k == 'peak' and w[t] < w[e['loc']] and a23[t]), ['ws10r'], h8d.ext_xref_new(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.ext_xref_new(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.95 and r[tb][0]['events_predicted'] >= 14 and (r[tb][0]['median_lead_min'] or 0) >= 426 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i98.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
