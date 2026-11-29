"""idea 58 (the seam jump as the known rule): ws15r extremums known by the seam rule (the first ws15r post-jump window
that moves away from the candidate) in place of the 10-point rise rule, under the idea 47 conditions (ws15r + ws30r).
Base = every ws15r extremum under the same seam rule."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2, cond3 as C3
ex = lambda w, L: C3.extrema_seam(w, L, 10)
R = C3.union_ex(58, 'ws15r extremums known by the seam rule (first post-jump window moving away from the candidate) predict as well as the rise rule (idea 55) and on more events.', ['ws15r'], ex,
        C2.TR47, C2.PK47, 'ws15r' + C2.TXT47,
        'yes if precision >= 92% on both tables, precision >= base (every ws15r seam-rule extremum) + 10, days_held >= 6 on both, events_predicted >= 10 of 17 on both, AND median lead_first >= 400 min on both',
        __file__, ['ws15r', 'ws30r'],
        lambda R: C2.lead_yes(R, 10, 6, 10, {'1min': 400, '3min': 400}) and all(R[w]['precision'] >= 92 for w in H.TABLES),
        C3.SEAM_EX_TXT.format(L='ws15r', tf=15))
C3.show()
for w in H.TABLES:
    a = C3.extrema_seam(w, 'ws15r'); b = H.ex_of(w, 'ws15r', 'rise', 10)
    import numpy as np
    print(w, 'ws15r extremums seam rule %d, rise rule %d; median known - at (min): seam %.0f rise %.0f' % (len(a), len(b), np.median([(e['known'] - e['at']) * H.STEP[w] for e in a]), np.median([(e['known'] - e['at']) * H.STEP[w] for e in b])))
