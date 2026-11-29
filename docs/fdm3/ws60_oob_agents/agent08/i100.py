"""idea 100 (50-crossed rules): other lines only: the majority ws30r state + direction read on XREF-N ws10r extrema (idea 97 without ws60r)."""
import h8, h8b, h8c, h8d
N = 100
IDEA = 'other lines only, combo ws10r + ws30r: the idea-97 rule without the ws60r armed condition (majority ws30r state + direction read on ws10r XREF-N extrema) beats idea 74 (the same state on X50 ws10r extrema: 0.875 / 0.873, 14/13 events, lead 411 / 450)'
RULE = 'XREF-N on ws10r vs ws30r; ws30r maj3 (lag_oob(77, 23), rel_depth (X50b), stretch_dur)'
COND = 'trough: maj3 == -1 and ws30r[t] > ws30r[loc]; peak: maj3 == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF-N extremum at ws60r level'
YES_IF = 'precision >= 0.90 on both tables AND events_predicted >= 13/17 on both AND median lead >= 426 min on both AND held >= 6/7 on both'
f = lambda tb: h8d.dir_preds(tb, h8d.maj3(tb), rule=h8d.ext_xref_new(tb, 'ws10r', 'ws30r'))
b = lambda tb: h8b.all_src(tb, ['ws10r'], h8d.ext_xref_new(tb, 'ws10r', 'ws30r'))
judge = lambda r: all(r[tb][0]['precision'] >= 0.90 and r[tb][0]['events_predicted'] >= 13 and (r[tb][0]['median_lead_min'] or 0) >= 426 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i100.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
