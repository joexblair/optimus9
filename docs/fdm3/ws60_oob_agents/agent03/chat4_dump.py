"""agent03 chat round 4: dump each candidate's member predictions from its AUTHOR's own code (read only).
Same harness as chat3_dump.py (one subprocess per member, cwd agent03/, writes outside agent03/ and the scratchpad
refused), output to agent03/chat4/auth_CID.json  {table: [[ts_ms, kind], ...]}.
New members this round (agent05's C78 / C79 parts, both from agent10's own code):
  A10i52        agent10 i52.gen(d): turn rule (dp 10) on ws3r ws5r ws10r, kept while ws60r is beyond 23 / 77
  T4            agent10 h10y.ex_rows(d, (ws3r, ws10r, ws15r, ws30r), rule='turn') filtered by h10x.beyond
  T3            the same on ws3r alone (for the C56 / C12 test)
  TL5 / T3q / T3h  the same on all five lines / ws3r ws15r ws30r / ws3r ws30r (turn part on every fast line of the set)
  T4dpX / T3dpX the same at dp X (knob test)
python3 -B chat4_dump.py all | CID"""
import json, os, subprocess, sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import chat3_dump as C3

ME, ROOT = C3.ME, C3.ROOT
OUT = ME + '/chat4'

A10T = '''
import numpy as np, h10 as H, h10x as X, h10y as Y, i52
LN = {'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r'), 'T3': ('ws3r',), 'T5': ('ws3r', 'ws5r', 'ws10r'),
      'TL5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'T3q': ('ws3r', 'ws15r', 'ws30r'), 'T3h': ('ws3r', 'ws30r')}
for k in KS:
    d = H.load(k)
    if CID == 'A10i52':
        i, kk = i52.gen(d)
    else:
        base, dp = (CID.split('dp') + ['10'])[:2]
        i, kk, r, v, l = Y.ex_rows(d, LN[base], rule='turn', dp=float(dp))
        m = X.beyond(d, i, kk); i, kk = i[m], kk[m]
    P[k] = [(int(d['ts_ms'][a]), 'over77' if b == 1 else 'under23') for a, b in zip(np.asarray(i, int), np.asarray(kk, int))]
'''
CASES = dict(C3.CASES)
CASES['A10i52'] = ('agent10', A10T)
for b in ('T4', 'T3', 'T5', 'TL5', 'T3q', 'T3h'):
    CASES[b] = ('agent10', A10T)
    for dp in ('5', '7.5', '12.5', '15', '20'):
        CASES[b + 'dp' + dp] = ('agent10', A10T)
DEFAULT = ['C1', 'C16', 'C41c', 'C52', 'C65', 'C47', 'C56', 'C59', 'C12', 'C13', 'A10i52', 'T4', 'T3', 'T5', 'TL5', 'T3q', 'T3h']

if __name__ == '__main__':
    if sys.argv[1] in ('all', 'dp'):
        ids = DEFAULT if sys.argv[1] == 'all' else [c for c in CASES if 'dp' in c]
        for c in ids:
            r = subprocess.run([sys.executable, '-B', __file__, c], cwd=ME, capture_output=True, text=True)
            print(r.stdout.strip() or ('FAIL ' + c + ' ' + r.stderr[-800:]))
        raise SystemExit
    cid = sys.argv[1]
    folder, code = CASES[cid]
    here = ROOT + '/' + folder
    sys.path.insert(0, here); sys.path.insert(1, ROOT)
    os.chdir(ME)
    import io
    g = {'CID': cid, 'KS': C3.K, 'P': {}, 'ROOT': ROOT, 'sys': sys, 'os': os, 'io': io}
    exec(C3.GUARD, g)
    _o = sys.stdout; sys.stdout = io.StringIO()
    try:
        exec(code, g)
    finally:
        sys.stdout = _o
    os.makedirs(OUT, exist_ok=True)
    json.dump(g['P'], open('%s/auth_%s.json' % (OUT, cid), 'w'))
    print(cid, {k: len(v) for k, v in g['P'].items()})
