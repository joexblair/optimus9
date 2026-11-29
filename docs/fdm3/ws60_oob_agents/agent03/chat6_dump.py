"""agent03 chat round 6: dump each member fresh from its AUTHOR's own code (read only), into agent03/chat6/auth_CID.json.
Same harness as chat4_dump.py (one subprocess per member, cwd agent03/, writes outside agent03/ and the scratchpad
refused). Members:
  C1 C16 C41c C52 C65 C47 C56 C59 C12 C13     as in round 4
  A10i52 T4 T3 TL5 T3q                          agent10 i52.gen / h10y.ex_rows(rule='turn') + h10x.beyond
                                                (T3 = ws3r, T4 = ws3r ws10r ws15r ws30r, TL5 = all five, T3q = ws3r ws15r ws30r)
  A01TL5 A01T3 A01T3q                           agent01 r4/get4.py my_turn(): agent01's own build of the turn rule text,
                                                from data.py D.load, no agent10 code (C80's / C81's / C82's added part)
python3 -B chat6_dump.py all | dp | CID"""
import json, os, subprocess, sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import chat3_dump as C3
import chat4_dump as C4

ME, ROOT = C3.ME, C3.ROOT
OUT = ME + '/chat6'

A01T = '''
# agent01's own rule-text build (get4.my_turn); only the function is used, get4.build() (which writes) is not called
import importlib.util, numpy as np
sys.path.insert(0, ROOT)
import data as D
sp = importlib.util.spec_from_file_location('a01get4', ROOT + '/agent01/r4/get4.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
LN = {'A01TL5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'A01T3': ('ws3r',), 'A01T3q': ('ws3r', 'ws15r', 'ws30r')}
for k in KS:
    d = D.load(k); d['_k'] = k
    P[k] = [(int(d['ts_ms'][int(t)]), kk) for t, kk in m.my_turn(d, LN[CID])]
'''
CASES = dict(C4.CASES)
for c in ('A01TL5', 'A01T3', 'A01T3q'):
    CASES[c] = ('agent01', A01T)
# round 6: the turn part on ws3r ws10r only (agent09's FAST form of C79: C65 + turn on the ws3r / ws5r / ws10r lines
# that C79 holds), from agent10's code, same as T4 with a smaller line set
CASES['T2f'] = ('agent10', C4.A10T.replace("'T3h': ('ws3r', 'ws30r')}", "'T3h': ('ws3r', 'ws30r'), 'T2f': ('ws3r', 'ws10r')}"))
assert "'T2f'" in CASES['T2f'][1]
DEFAULT = ['C1', 'C16', 'C41c', 'C52', 'C65', 'C47', 'C56', 'C59', 'C12', 'C13', 'A10i52', 'T4', 'T3', 'TL5', 'T3q',
           'A01TL5', 'A01T3', 'A01T3q', 'T2f']

if __name__ == '__main__':
    if sys.argv[1] in ('all', 'dp'):
        ids = DEFAULT if sys.argv[1] == 'all' else [c for c in CASES if 'dp' in c and c[:2] in ('T3', 'T4', 'T5', 'TL')]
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
