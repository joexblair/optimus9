"""round 4 (agent10): add T3 (ws3r turn-rule fence part, dp 10) to every candidate whose line set holds ws3r and ws60r
in the two slots NEW1 / NEW2 take, so the per-slot pick is made after the same addition, not before it.
python3 -B r4/r4_sweep.py -> r4/sweep_r4.md"""
import json, sys
sys.dont_write_bytecode = True
MY = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10'
sys.path.insert(0, MY)
import xc_dump  # noqa  (write guard)
import h10 as H
import r4_tests as T
SLOTS = {'ws3r ws60r': ['C4', 'C9', 'C14', 'C36', 'C48c4'],
         'ws3r ws15r ws30r ws60r': ['C6', 'C7', 'C8', 'C10', 'C12'],
         'ws3r ws30r ws60r': ['C13', 'C18']}
o = ['| slot | id | +T3 | events 1m / 3m | wrong gaps 1m ; 3m | lead17 1m / 3m |', '|---|---|---|---|---|---|']
for slot, ids in SLOTS.items():
    for cid in ids:
        for add in (False, True):
            r = {}
            for w in ('1min', '3min'):
                d = H.load(w)
                P = T.load_dump(cid, w) | (T.t3(d) if add else set())
                r[w] = T.sc(d, P)
            o.append('| %s | %s | %s | %d / %d | %s ; %s | %.1f / %.1f |' % (
                slot, 'C56' if cid == 'C48c4' else cid, 'yes' if add else 'no', r['1min']['evp'], r['3min']['evp'],
                r['1min']['wrong_events'], r['3min']['wrong_events'], r['1min']['lead17_mean'], r['3min']['lead17_mean']))
txt = '\n'.join(o); print(txt); open(MY + '/r4/sweep_r4.md', 'w').write(txt + '\n')
