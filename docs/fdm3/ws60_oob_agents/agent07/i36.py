"""idea 36: ws15r alone under the idea 35 conditions. Base = ws15r extremums on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
R = H.union(36, 'ws15r extremums alone under the idea 35 conditions (a two-line combo ws15r + ws30r).', ['ws15r'],
        C2.TR35, C2.PK35, 'ws15r' + C2.TXT35,
        'yes if precision >= base (ws15r extremums on the ws30r side) + 10 points on both tables, precision >= 85% on both, days_held >= 5 on both, events_predicted >= 9 of 17 on both',
        __file__, lines=['ws15r', 'ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: H.std_yes(R, 10, 5, 9 / 17 - 1e-9) and all(R[w]['precision'] >= 85 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
