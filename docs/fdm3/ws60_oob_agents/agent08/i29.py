"""idea 29 (50-crossed rules): the source extremum read against ws60r's last counted ws60r-to-oob (its own alternation)."""
import h8, h8b
N = 29
IDEA = 'any X50b trough of the five source lines predicts over77 when the last counted ws60r-to-oob (50-crossed rule, known at its own row) was an under23; a peak predicts under23 when it was an over77. No threshold other than 77 / 23 / 50'
RULE = 'X50b on each of the five lines'
COND = 'trough: last_event[t] == -1; peak: last_event[t] == +1 (last_event = kind of the last counted ws60r-to-oob at or before row t, counted from the first table row 2026-09-27 22:00:00)'
YES_IF = 'precision >= level base + 0.30 on both tables AND events_predicted >= 15/17 on both AND median lead >= 550 min on both (idea 23 gave 536 / 534; the gap ceiling median is 574 / 574.5)'
def f(tb, srcs=h8.SRC):
    le = h8b.last_event(tb)
    return h8b.src_preds(tb, lambda t, k, e, ln: (k == 'trough' and le[t] == -1) or (k == 'peak' and le[t] == 1), srcs)
b = lambda tb, srcs=h8.SRC: h8b.all_src(tb, srcs)
judge = lambda r: h8.lift(r, 0.30, 0) and all(r[tb][0]['events_predicted'] >= 15 and (r[tb][0]['median_lead_min'] or 0) >= 550 for tb in r)
if __name__ == '__main__':
    h8.do(N, IDEA, list(h8.SRC) + ['ws60r'], RULE, COND, YES_IF, f, b, judge, 'agent08/i29.py')
