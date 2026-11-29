"""idea 39 (x-axis positioning): idea 35 keeps only extremums where ws30r set a new running extreme AFTER the
extremum's own row (ws30r kept extending while the line made its trough / peak). Base = idea 35's predictions."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
after = lambda w, e: C2.run_ext_at(w)[e['known']] > e['at']
tr = lambda w, d, j, e, ex: C2.TR35(w, d, j, e, ex) and after(w, e)
pk = lambda w, d, j, e, ex: C2.PK35(w, d, j, e, ex) and after(w, e)
R = H.union(39, 'x-axis positioning: idea 35 extremums predict better when ws30r set its running extreme after the extremum row (ws30r kept rising through the line trough / falling through its peak).', C2.LS4,
        tr, pk, C2.TXT4 + C2.TXT35 + '; AND the row where ws30r set its running max (trough) / min (peak) since its 50 cross is later than the extremum row',
        'yes if precision >= base (idea 35 predictions) + 5 points on both tables, days_held >= 5 on both, events_predicted >= 14 of 17 on both',
        __file__, lines=C2.LS4 + ['ws30r'], base_tr=C2.TR35, base_pk=C2.PK35,
        yes=lambda R: H.std_yes(R, 5, 5, 14 / 17 - 1e-9))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
