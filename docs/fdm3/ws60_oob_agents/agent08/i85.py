"""idea 85 (50-crossed rules): other lines only: the idea-68 majority ws30r state on the XREF ws10r extrema (idea-84 reading)."""
import h8, h8b, h8c, h8d, i84
N = 85
IDEA = 'other lines only, combo ws10r + ws30r: the idea-68 rule (majority of the three ws30r states + the direction read) on ws10r extrema known at the cross over / under ws30r (XREF, idea 84) keeps the idea-68 events (14 / 13) with a longer lead'
RULE = 'XREF on ws10r with ref ws30r (first cross over ws30r or 50 after a cross under 50; 2 h min); ws30r states lag_oob(77, 23), rel_depth (X50b values), stretch_dur'
COND = 'trough: maj3 == -1 and ws30r[t] > ws30r[loc]; peak: maj3 == +1 and ws30r[t] < ws30r[loc]; base = every ws10r XREF extremum at ws60r level'
YES_IF = 'precision >= 0.88 on both tables AND events_predicted >= 13/17 on both AND median lead >= 400 min on both AND held >= 6/7 on both'
f = lambda tb: h8d.dir_preds(tb, h8d.maj3(tb), rule=i84.X(tb))
b = lambda tb: h8b.all_src(tb, ['ws10r'], i84.X(tb))
judge = lambda r: all(r[tb][0]['precision'] >= 0.88 and r[tb][0]['events_predicted'] >= 13 and (r[tb][0]['median_lead_min'] or 0) >= 400 and h8.held(*r[tb]) >= 6 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, ['ws10r', 'ws30r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i85.py')
    for tb in ('1min', '3min'): h8d.evtab(tb, f(tb))
