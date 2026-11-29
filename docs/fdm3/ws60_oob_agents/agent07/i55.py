"""idea 55: ws15r alone under the idea 47 conditions (near side OR far side), a two-line combo ws15r + ws30r.
Base = every ws15r extremum."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
R = H.union(55, 'ws15r extremums alone under the idea 47 conditions (near side idea 41 OR far side idea 46).', ["ws15r"],
        C2.TR47, C2.PK47, "ws15r" + C2.TXT47,
        'yes if precision >= 88.5% on both tables, precision >= base (every ws15r extremum) + 10, days_held >= 6 on both, events_predicted >= 9 of 17 on both, AND median lead_first >= 250 min on both',
        __file__, lines=["ws15r", "ws30r"],
        yes=lambda R: C2.lead_yes(R, 10, 6, 9, {"1min": 250, "3min": 250}) and all(R[w]['precision'] >= 88.5 for w in H.TABLES))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
