"""idea 44: ws3r alone under the idea 41 conditions (a two-line combo ws3r + ws30r). Base = ws3r extremums on the ws30r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
R = H.union(44, 'ws3r extremums alone under the idea 41 conditions (ws30r wait gate + oob alternation + near).', ['ws3r'],
        C2.TR41, C2.PK41, 'ws3r' + C2.TXT41,
        'yes if precision >= 85% on both tables, precision >= base (ws3r extremums on the ws30r side) + 10, days_held >= 5 on both, events_predicted >= 14 of 17 on both, AND median lead_first >= 230 min on both',
        __file__, lines=['ws3r', 'ws30r'], base_tr=C2.SIDE_TR, base_pk=C2.SIDE_PK,
        yes=lambda R: C2.lead_yes(R, 10, 5, 14, {'1min': 230, '3min': 230}) and all(R[w]['precision'] >= 85 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
