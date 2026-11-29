"""round 1: rebuild agent01's round-1 NEW1 / NEW2 from its helpers (read only, bytecode off) into my preds folder as
A01NEW1.json / A01NEW2.json. NEW1 = armed( fence part on ws3r ws5r ws10r ws15r ws30r + C1's band part ); NEW2 = the same
with the fence part on ws3r ws10r ws15r ws30r. Taken from agent01/r1/new.py's NEW table."""
import json, os, sys, runpy
sys.dont_write_bytecode = True
A1 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01'
os.chdir(A1); sys.path.insert(0, A1); sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
g = runpy.run_path(A1 + '/r1/new.py', run_name='not_main')
import h2
for cid, src in (('A01NEW1', 'NEW1'), ('A01NEW2', 'NEW2')):
    r = {}
    for k in ('1min', '3min'):
        d = h2.load(k); P = sorted(set((int(t), q) for t, q in g['NEW'][src](d)))
        r[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': P, 'author': {x: v for x, v in h2.evaluate(d, P).items() if x in ('events_predicted', 'predictions', 'correct', 'median_lead_min')}}
    json.dump(r, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09/chat/preds/%s.json' % cid, 'w'))
    print(cid, {k: v['author'] for k, v in r.items()})
