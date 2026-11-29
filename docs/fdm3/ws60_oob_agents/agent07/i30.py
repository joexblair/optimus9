"""idea 30: multi-line depth. An extremum of any of the five lines predicts when at least 3 of the OTHER four lines'
last known extremum is the same kind and deep (trough <= 23 / peak >= 77). Base = every extremum of the five lines."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond2 as C2
def mk(kind):
    def f(w, d, j, e, ex):
        L = [L for L in C2.LS5 if H.ex_of(w, L) is ex][0]
        return C2.deep_count(w, e['known'], kind, [o for o in C2.LS5 if o != L]) >= 3
    return f
R = H.union(30, 'Multi-line depth: an extremum predicts when at least 3 of the other four lines last made the same kind of extremum and it was deep (trough <= 23 / peak >= 77).', C2.LS5,
        mk('trough'), mk('peak'),
        'a trough of any of ws3r / ws5r / ws10r / ws15r / ws30r known at T, with >= 3 of the other four lines having their last known extremum (rise rule, 10 points, 2 h lookback) at T = a trough <= 23 -> over77; mirror: a peak with >= 3 of the other four last known = a peak >= 77 -> under23; each lasts until the next ws60r-to-oob',
        'yes if precision >= base (every extremum of the five lines) + 10 points on both tables, days_held >= 5 on both, events_predicted >= 25% of events on both',
        __file__, lines=C2.LS5, yes=lambda R: H.std_yes(R, 10, 5, 0.25))
for w in H.TABLES:
    print(w, " | ".join(H.ev_table(w)))
