"""idea 25: the idea 24 union (ws3r, ws5r, ws10r) with ws15r as the context line in place of ws30r. Base = the same union on an established ws15r side."""
import sys; sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
import helper as H, cond21 as C
Ls = ['ws3r', 'ws5r', 'ws10r']
K = 'ws15r'
etr = lambda w, d, j, e, ex: C.est_tr_t(w, e['known'], K)
epk = lambda w, d, j, e, ex: C.est_pk_t(w, e['known'], K)
ftr = lambda w, d, j, e, ex: etr(w, d, j, e, ex) and C.shal_tr_t(w, e['known'], K)
fpk = lambda w, d, j, e, ex: epk(w, d, j, e, ex) and C.shal_pk_t(w, e['known'], K)
H.union(25, 'The idea 24 conditions hold with ws15r as the context line (in place of ws30r) for ws3r / ws5r / ws10r extremums.', Ls,
        ftr, fpk, C.TXT.format(L='any of ws3r / ws5r / ws10r').replace('ws30r', 'ws15r'),
        'yes if precision >= base (the same three-line union on an established ws15r side) + 10 points on both tables, days_held >= 5 on both (a perfect day holds), events_predicted >= 20% of events on both',
        __file__, lines=Ls + [K], base_tr=etr, base_pk=epk, yes=lambda R: H.std_yes(R, 10, 5, 0.20))
