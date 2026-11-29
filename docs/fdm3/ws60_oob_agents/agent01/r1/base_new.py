"""round 1: base at ws60r level, per day and days held for the refined candidates (h2.score; no ledger write).
Base = every xback extremum of the five lines ws3r, ws5r, ws10r, ws15r, ws30r (the trigger lines of NEW_A), at ws60r
level per kind (h2.base_level -> D.base_at_level)."""
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r1')
import h, h2, h3
import new as N
L5 = N.L5
base5 = lambda d: sum((h.allext(d, L) for L in L5), [])
base5w = lambda d: sum((h.allext(d, L, 'lb2h') for L in L5), [])
B4 = lambda d: sum((h.allext(d, L) for L in ('ws3r', 'ws10r', 'ws15r', 'ws30r')), [])
for cid, b in (('NEW1', base5), ('NEW2', B4)):
    print('==', cid)
    r = h2.score(N.NEW[cid], b, show_days=True)
    h3.by_kind(r)
