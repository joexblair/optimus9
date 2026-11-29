"""idea 40: idea 35 keeps only extremums that are not deep themselves (trough > 23 / peak < 77).
Base = idea 35's predictions."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
tr = lambda w, d, j, e, ex: C2.TR35(w, d, j, e, ex) and e['val'] > 23
pk = lambda w, d, j, e, ex: C2.PK35(w, d, j, e, ex) and e['val'] < 77
R = H.union(40, 'Idea 35 extremums that are shallow themselves (trough > 23 / peak < 77) predict better than idea 35 as a whole.', C2.LS4,
        tr, pk, C2.TXT4 + C2.TXT35 + '; AND the extremum value itself > 23 (trough) / < 77 (peak)',
        'yes if precision >= base (idea 35 predictions) + 5 points on both tables, days_held >= 5 on both, events_predicted >= 14 of 17 on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.TR35, base_pk=C2.PK35,
        yes=lambda R: H.std_yes(R, 5, 5, 14 / 17 - 1e-9))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
