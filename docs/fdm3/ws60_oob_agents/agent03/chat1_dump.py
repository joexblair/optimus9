"""agent03 chat round 1: dump each candidate's predictions from its AUTHOR's own code (read only; nothing is written in
the author's folder). One subprocess per candidate, so the authors' same-named helper modules (h3, h2 ...) never mix.
python3 chat1_dump.py CID   -> agent03/chat1/auth_CID.json  {table: [[ts_ms, kind], ...]}"""
import json, os, sys, io

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent03/chat1'
K = ('1min', '3min')

A01 = '''
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
def i39(d):
    return [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and d['ws60r'][t] < 23) or (k == 'under23' and d['ws60r'][t] > 77)]
def i54(d):
    w = d['ws60r']
    oob = [(t, k) for t, k in h.allext(d, 'ws3r') if (k == 'over77' and w[t] < 23) or (k == 'under23' and w[t] > 77)]
    return oob + h3.opp_last(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r']))
F = {'C1': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj)),
     'C2': i54,
     'C3': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'])),
     'C4': i39,
     'C5': lambda d: h5.arm_filter(d, h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj))}
for k in KS:
    d = h2.load(k); P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in F[CID](d)]
'''
A02 = '''
import h2, ideas3, ideas4
N = {'C6': (ideas4, 97), 'C7': (ideas4, 98), 'C8': (ideas3, 61), 'C9': (ideas3, 65), 'C10': (ideas4, 100)}[CID]
mk = N[0].IDEAS[N[1]]()['make']
for k in KS:
    d = h2.load(k); pr, b = mk(d); P[k] = [(int(d['ts_ms'][x[0]]), x[1]) for x in pr]
'''
A03 = '''
import h3 as H, ideas2, ideas4
N = {'C11': (ideas2, 48), 'C12': (ideas4, 99), 'C13': (ideas4, 90), 'C14': (ideas4, 89), 'C15': (ideas4, 83)}[CID]
meta, build = N[0].IDEAS[N[1]]
for k in KS:
    d = H.get(k); pr, b = build(d); P[k] = [(int(d['ts_ms'][x[0]]), x[1]) for x in pr]
'''
A04 = '''
import a04lib as A, ideas2 as I2, ideas3 as I3
f = {'C16': I2.i33, 'C17': I2.i37, 'C18': I3.i75, 'C19': I3.i73, 'C20': I3.i72}[CID]
mk = f()['make']
for k in KS:
    d, ev = A.load2(k); pr, b = mk(d, k); P[k] = [(int(d['ts_ms'][x[0]]), x[1]) for x in pr]
'''
A08 = '''
import h8, i23, i46, i50, i78
f = {'C36': lambda tb: i23.f(tb, ['ws3r']), 'C38': lambda tb: i23.f(tb), 'C39': lambda tb: i23.f(tb, ['ws5r'])}[CID]
for k in KS:
    g = h8.get(k); P[k] = [(int(g['d']['ts_ms'][t]), s) for t, s in f(k)]
'''
A10 = '''
import importlib, numpy as np, h10 as H
m = importlib.import_module({'C46': 'i48', 'C47': 'i58', 'C48': 'i95', 'C49': 'i29', 'C50': 'i65'}[CID])
for k in KS:
    d = H.load(k); i, kk = m.gen(d)
    P[k] = [(int(d['ts_ms'][a]), 'over77' if b == 1 else 'under23') for a, b in zip(np.asarray(i, int), np.asarray(kk, int))]
'''
CASES = {}
for c in ('C1', 'C2', 'C3', 'C4', 'C5'): CASES[c] = ('agent01', A01)
for c in ('C6', 'C7', 'C8', 'C9', 'C10'): CASES[c] = ('agent02', A02)
for c in ('C11', 'C12', 'C13', 'C14', 'C15'): CASES[c] = ('agent03', A03)
for c in ('C16', 'C17', 'C18', 'C19', 'C20'): CASES[c] = ('agent04', A04)
for c in ('C36', 'C38', 'C39'): CASES[c] = ('agent08', A08)
for c in ('C46', 'C47', 'C48', 'C49', 'C50'): CASES[c] = ('agent10', A10)

if __name__ == '__main__':
    cid = sys.argv[1]
    folder, code = CASES[cid]
    here = ROOT + '/' + folder
    sys.path.insert(0, here); sys.path.insert(1, ROOT)
    os.chdir(here)
    sys.dont_write_bytecode = True          # nothing written in the author's folder
    g = {'CID': cid, 'KS': K, 'P': {}}
    _o = sys.stdout; sys.stdout = io.StringIO()
    try:
        exec(code, g)
    finally:
        sys.stdout = _o
    json.dump(g['P'], open('%s/auth_%s.json' % (OUT, cid), 'w'))
    print(cid, {k: len(v) for k, v in g['P'].items()})
