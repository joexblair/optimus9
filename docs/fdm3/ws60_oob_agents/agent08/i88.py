"""idea 88 (50-crossed rules): combo ws10r + ws30r + ws60r: idea 84 plus the ws60r armed condition."""
import h8, h8b, h8d
N = 88
IDEA = 'combo ws10r + ws30r + ws60r: the idea-84 rule (idea-55 ws30r state + direction read, ws10r extrema known at the cross of ws30r) plus the ws60r armed condition (a trough predicts over77 only while an over77 can still count: ws60r under 50, or not over 77 since its last cross over 50; a peak mirrored), as idea 75 did for idea 57'
RULE = 'XREF on ws10r vs ws30r; ws30r lag_oob(77, 23) + rel_depth (X50b) agree; ws60r armed (h8.armed)'
COND = 'trough: st55 == -1 and ws30r[t] > ws30r[loc] and a77[t]; peak: st55 == +1 and ws30r[t] < ws30r[loc] and a23[t]; base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.98 on both tables AND events_predicted >= 12/17 on both AND median lead >= idea-84 lead (465 / 426 min) on both AND held 7/7 on both'
def f(tb):
    a77, a23 = h8.armed(tb); s = h8d.st55(tb); w = h8.get(tb)['d']['ws30r']; r = h8d.reg_xref(tb, 'ws10r', 'ws30r')
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']] and a77[t]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']] and a23[t]), ['ws10r'], r)
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: r['1min'][0]['median_lead_min'] >= 465 and r['3min'][0]['median_lead_min'] >= 426 and all(r[tb][0]['precision'] >= 0.98 and r[tb][0]['events_predicted'] >= 12 and h8.held(*r[tb]) == 7 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i88.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
