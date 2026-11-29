"""round 5 (copy of r4_trunc_jobs.py, reads r5_full/): the cut points for the truncation test, per candidate and table.
  E = the earliest correct call of each event (the call that sets the lead), from the full build
  G = a 12 h grid, 2026-09-28 06:00:00 .. 2026-10-04 18:00:00 (14 cuts)
  S = 10 more prediction rows, evenly spaced through the candidate's in-window calls
Writes r2_jobs_trunc.json and r2_cuts.json."""
import json, sys
sys.dont_write_bytecode = True
import numpy as np
R = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
C = sys.argv[1:] or ['C1', 'C51', 'C52', 'C11', 'C12', 'C13', 'C53', 'C16', 'C41c', 'C48c', 'C46', 'C47', 'C48', 'C41']
G = ['2026-%s %s:00:00' % (d, h) for d in ('09-28', '09-29', '09-30', '10-01', '10-02', '10-03', '10-04') for h in ('06', '18')]
jobs, cuts = [], {}
for k in ('1min', '3min'):
    z = np.load(R + '/agent09/cache_%s.npz' % k); ts = z['ts_utc'].astype(str); w = z['ws60r']; iw = ts >= '2026-09-28 00:00:00'
    sys.path.insert(0, R); import io; _o = sys.stdout; sys.stdout = io.StringIO(); import data as D; sys.stdout = _o
    d = {n: z[n] for n in z.files}; ev = D.events(d); ei = np.array([e['i'] for e in ev]); ek = [e['kind'] for e in ev]
    for c in C:
        P = json.load(open('r5_full/%s_%s_full.json' % (c, k)))['P']
        first = {}
        for t, q, s in P:
            if not iw[t]:
                continue
            j = int(np.searchsorted(ei, t, side='right'))
            if j < len(ei) and ek[j] == q and j not in first:
                first[j] = s
        inw = [s for t, q, s in P if iw[t]]
        S = [inw[int(i)] for i in np.linspace(0, len(inw) - 1, 10)] if inw else []
        cs = sorted(set(first.values()) | set(G) | set(S))
        cuts[c + '|' + k] = {'E': sorted(first.values()), 'G': G, 'S': S}
        jobs += [[c, k, s] for s in cs]
old = json.load(open('r5_cuts.json')) if False else {}; old.update(cuts)
json.dump(jobs, open('r5_jobs_trunc.json', 'w')); json.dump(old, open('r5_cuts.json', 'w'))
print('jobs', len(jobs))
