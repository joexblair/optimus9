"""idea 28: ws3r alone under the idea 26 conditions. Base = ws3r extremums on an established ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C, cond2 as C2
tr = lambda w, d, j, e, ex: C.full_tr(w, d, j, e, ex) and C2.near_tr(w, e['known'])
pk = lambda w, d, j, e, ex: C.full_pk(w, d, j, e, ex) and C2.near_pk(w, e['known'])
R = H.union(28, 'ws3r extremums alone under the idea 26 conditions (established ws30r side, shallow last far-side ws30r extremum, ws30r within 10 points of its running extreme).', ['ws3r'],
        tr, pk, C.TXT.format(L='ws3r') + '; AND ws30r[T] within 10 points of its running max (trough) / min (peak) since its last cross over / under 50',
        'yes if precision >= base (ws3r extremums on an established ws30r side) + 10 points on both tables, days_held >= 5 on both, events_predicted >= 9 of 17 on both',
        __file__, lines=['ws3r', 'ws30r'], base_tr=C.est_tr, base_pk=C.est_pk,
        yes=lambda R: H.std_yes(R, 10, 5, 9 / 17 - 1e-9))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
