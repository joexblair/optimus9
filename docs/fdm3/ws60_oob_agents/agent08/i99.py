"""idea 99 (50-crossed rules): combo ws10r + ws30r + ws60r: the majority ws30r state on XREF ws10r extrema, plus armed."""
import h8, h8b, h8d
N = 99
IDEA = 'combo ws10r + ws30r + ws60r: the idea-97 rule (majority ws30r state + direction read + ws60r armed) on XREF ws10r extrema (full 2 h lookback, idea 84) instead of XREF-N: the 3min gap-5 troughs that broke idea 97 are not made'
RULE = 'XREF on ws10r vs ws30r (2 h min / max over [t - 2 h, t]); ws30r maj3 (lag_oob(77, 23), rel_depth (X50b), stretch_dur); ws60r armed (h8.armed)'
COND = 'trough: maj3 == -1 and ws30r[t] > ws30r[loc] and a77[t]; peak: maj3 == +1 and ws30r[t] < ws30r[loc] and a23[t]; base = every ws10r XREF(ws30r) extremum at ws60r level'
YES_IF = 'precision >= 0.95 on both tables AND events_predicted >= 14/17 on both AND median lead >= 426 min on both AND held >= 6/7 on both'
def f(tb):
    a77, a23 = h8.armed(tb); s = h8d.maj3(tb); w = h8.get(tb)['d']['ws30r']
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and s[t] == -1 and w[t] > w[e['loc']] and a77[t]) or (k == 'peak' and s[t] == 1 and w[t] < w[e['loc']] and a23[t]), ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.reg_xref(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.95 and r[tb][0]['events_predicted'] >= 14 and (r[tb][0]['median_lead_min'] or 0) >= 426 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r', 'ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i99.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
