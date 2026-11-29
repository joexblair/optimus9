"""round 4 (agent05): dump the calls of C78, C79 and the round-4 NEW1 / NEW2 as (ts_utc, kind), in the window, both tables,
for row-by-row checks.  python3 -B r4_new.py -> r4_new.json
NEW1 = C56 (agent04 chat1/c48_causal.gen_c) OR the turn-rule fence part on ws3r (agent10 h10y.ex_rows(d, ('ws3r',),
rule='turn') filtered by h10x.beyond); NEW2 = C12 (agent03 ideas4 99) OR the same turn part. Builds: bash r4_run.sh.
"""
import json
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import r4_score as Q  # noqa: E402
import h5n  # noqa: E402

SETS = {'C78': ('C1', 'C16', 'C41c', 'A10i52'), 'C79': ('A01NEW2', 'C41c', 'A10i52L:ws3r,ws10r,ws15r,ws30r'),
        'NEW1': ('C48c4', 'A10i52L:ws3r'), 'NEW2': ('C12', 'A10i52L:ws3r')}
out = {}
for w in ('1min', '3min'):
    d = h5n.load(w)
    for k, mem in SETS.items():
        P = sorted(set(p for m in mem for p in Q.load(Q.S + '/r4preds', m, w)))
        out.setdefault(k, {})[w] = [[str(d['ts_utc'][i]), kd] for i, kd in P if i >= d['w0']]
        print(k, w, len(out[k][w]), 'rows in the window')
json.dump(out, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05/r4_new.json', 'w'))
