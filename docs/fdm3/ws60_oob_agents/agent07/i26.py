"""idea 26: idea 24 + ws30r still within 10 points of its running extreme since its last cross of 50.
Base = idea 24's own predictions (the condition removed)."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
Ls = ['ws3r', 'ws5r', 'ws10r', 'ws15r']
tr = lambda w, d, j, e, ex: C.full_tr(w, d, j, e, ex) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C.full_pk(w, d, j, e, ex) and C2.near_pk(w, e['known'])
R = H.union(26, 'Idea 24 keeps only the predictions where ws30r is still within 10 points of its running extreme since its last cross of 50 (max for a trough, min for a peak).', Ls,
        tr, pk, C.TXT.format(L='any of ws3r / ws5r / ws10r / ws15r') + '; AND ws30r[T] within 10 points of its running max (trough) / min (peak) since its last cross over / under 50',
        'yes if precision >= base (idea 24 predictions) + 5 points on both tables, days_held >= 5 on both (a perfect day holds), events_predicted >= 11 of 17 on both',
        __file__, lines=Ls + ['ws30r'], base_tr=C.full_tr, base_pk=C.full_pk,
        yes=lambda R: H.std_yes(R, 5, 5, 11 / 17 - 1e-9))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
