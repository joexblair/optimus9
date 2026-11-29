"""round 1: NEW2 / NEW3 - agent09's own ws30r seam-step block (idea 87's mk, M = median |ws30r 30-min seam step|)
applied to C42 (agent09 idea 68, ws3r ws10r ws30r) and to C44 (agent09 idea 47, ws10r ws30r): the block on the line
sets that have no ws15r. Built from agent09's code, read only; writes agent07/r1/preds/NEW2.json, NEW3.json."""
import sys, os, io, json, contextlib
sys.dont_write_bytecode = True
A9 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'
sys.path.insert(0, A9); sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
os.chdir(A9)
with contextlib.redirect_stdout(io.StringIO()):
    import common
    common.go = lambda *a, **k: None          # no ledger / pending write
    import h9, idea68, idea87, idea47
OUT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r1/preds/'
for name, f in (('NEW2', idea87.mk(idea68.f)), ('NEW3', idea87.mk(idea47.f))):
    out = {}
    for k in ('1min', '3min'):
        d = h9.load(k)
        out[k] = [[str(d['ts_utc'][int(t)]), kd] for t, kd in f(d)]
    json.dump(out, open(OUT + name + '.json', 'w'))
    print(name, {k: len(v) for k, v in out.items()}, 'M30', {k: round(idea87.med_step(h9.load(k)), 2) for k in ('1min', '3min')})
