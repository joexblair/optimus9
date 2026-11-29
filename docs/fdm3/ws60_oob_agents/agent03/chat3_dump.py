"""agent03 chat round 3: dump each candidate's predictions from its AUTHOR's own code (read only).
One subprocess per candidate (the authors' helper module names collide). The working directory stays agent03/ (so the
db read's ./logs lands here, not in an author's folder), bytecode writing is off, and builtins.open / io.open /
os.makedirs refuse any write outside agent03/ and the scratchpad.
python3 chat2_dump.py CID   -> agent03/chat3/auth_CID.json  {table: [[ts_ms, kind], ...]}
Unions (C54, C55, C57, C58, C60, C61, C62) are built in chat2_score.py from the members dumped here."""
import builtins, io, json, os, subprocess, sys

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
ME = ROOT + '/agent03'
OUT = ME + '/chat3'
SCR = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad'
K = ('1min', '3min')

GUARD = r'''
import builtins, io, os, sys
_ok = (%r, %r)
def _chk(p, mode):
    if any(c in str(mode) for c in 'wax+'):
        a = os.path.abspath(str(p))
        if not a.startswith(_ok):
            raise PermissionError('write refused: ' + a)
_bo, _io = builtins.open, io.open
def _open(f, mode='r', *a, **k):
    if isinstance(f, (str, bytes, os.PathLike)):
        _chk(f, mode)
    return _bo(f, mode, *a, **k)
builtins.open = _open; io.open = _open
_mk = os.makedirs
def _makedirs(p, *a, **k):
    _chk(p, 'w'); return _mk(p, *a, **k)
os.makedirs = _makedirs
sys.dont_write_bytecode = True
''' % (ME, SCR)

A01 = '''
import h, h2, h3, h5
def fj(d, e, T):
    s = h5.last_step(d, 'ws60r', 60)[T]
    return (e['kind'] == 'trough' and s > 0) or (e['kind'] == 'peak' and s < 0)
F = {'C1': lambda d: h5.arm_filter(d, h5.fence(d) + h2.conf(d, 'ws3r', ['ws30r', 'ws15r', 'ws10r'], filt=fj))}
for k in KS:
    d = h2.load(k); P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in F[CID](d)]
'''
A01N = '''
import importlib.util, h2
sp = importlib.util.spec_from_file_location('a01new', ROOT + '/agent01/r1/new.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
f = m.NEW[{'C51': 'NEW1', 'C52': 'NEW2'}[CID]]
for k in KS:
    d = h2.load(k); P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in f(d)]
'''
A10V = '''
import importlib.util, h2
sp = importlib.util.spec_from_file_location('xcv', ROOT + '/agent10/xc_variants.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
f = m.V[{'C63': 'V3', 'C64': 'V4'}[CID]]
for k in KS:
    d = h2.load(k); P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in f(d)]
'''
A03 = '''
import h3 as H, ideas2, ideas4
N = {'C11': (ideas2, 48), 'C12': (ideas4, 99), 'C13': (ideas4, 90)}[CID]
meta, build = N[0].IDEAS[N[1]]
for k in KS:
    d = H.get(k); pr, b = build(d); P[k] = [(int(d['ts_ms'][x[0]]), x[1]) for x in pr]
'''
A04 = '''
import a04lib as A, ideas2 as I2
mk = I2.i33()['make']
for k in KS:
    d, ev = A.load2(k); pr, b = mk(d, k); P[k] = [(int(d['ts_ms'][x[0]]), x[1]) for x in pr]
'''
A04C41C = '''
sys.path.insert(0, ROOT + '/agent04/chat1')
import importlib.util, h9
sp = importlib.util.spec_from_file_location('c41c', ROOT + '/agent04/chat1/c41_causal.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
for k in KS:
    d = h9.load(k); P[k] = [(int(d['ts_ms'][int(x[0])]), x[1]) for x in m.f_c(d)]
'''
A04C48C = '''
sys.path.insert(0, ROOT + '/agent04/chat1')
import importlib.util, h10 as H
sp = importlib.util.spec_from_file_location('c48c', ROOT + '/agent04/chat1/c48_causal.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
for k in KS:
    d = H.load(k); i, kk = m.gen_c(d)
    P[k] = [(int(d['ts_ms'][int(a)]), 'over77' if int(b) == 1 else 'under23') for a, b in zip(i, kk)]
'''
A08C48C = '''
# agent08/c48_causal.py runs at module level and writes its own capt/ file, so only its gen_c() def is executed here,
# taken from the file's text, with agent10's modules (as the file's own cap.into('agent10') does)
import ast, numpy as np, h10 as H, h10x as X, h10y as Y, i95
import data as D
src = open(ROOT + '/agent08/c48_causal.py').read()
tree = ast.parse(src)
fn = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'gen_c'][0]
g = {'np': np, 'D': D, 'X': X, 'Y': Y, 'i95': i95}
exec(compile(ast.Module(body=[fn], type_ignores=[]), 'agent08/c48_causal.py', 'exec'), g)
for k in KS:
    d = H.load(k); i, kk = g['gen_c'](d)
    P[k] = [(int(d['ts_ms'][int(a)]), 'over77' if int(b) == 1 else 'under23') for a, b in zip(i, kk)]
'''
A09 = '''
import common; common.go = lambda *a, **k: None
import h9, idea100
for k in KS:
    d = h9.load(k); P[k] = [(int(d['ts_ms'][int(x[0])]), x[1]) for x in idea100.f(d)]
'''
A07 = '''
os.environ['AG7_PROBE'] = '1'
import runpy, contextlib
import helper as H7
with contextlib.redirect_stdout(io.StringIO()):
    try:
        runpy.run_path(ROOT + '/agent07/i95.py', run_name='__main__')
    except SystemExit:
        pass
for k in KS:
    d = H7.get(k)[0]; P[k] = [(int(d['ts_ms'][int(x[0])]), x[1]) for x in H7.LAST[k]]
'''
A10 = '''
import importlib, numpy as np, h10 as H
m = importlib.import_module({'C47': 'i58', 'C48': 'i95'}[CID])
for k in KS:
    d = H.load(k); i, kk = m.gen(d)
    P[k] = [(int(d['ts_ms'][a]), 'over77' if b == 1 else 'under23') for a, b in zip(np.asarray(i, int), np.asarray(kk, int))]
'''
A01R2 = '''
# C65 = agent01's round-2 NEW1, run from agent01/r2/new2.py NEW['NEW1'] (C52 from r1/new.py OR agent01's own C41c capture)
import importlib.util, contextlib
for p in (ROOT + '/agent01/r2', ROOT + '/agent01/r1'):
    sys.path.append(p)
with contextlib.redirect_stdout(io.StringIO()):
    sp = importlib.util.spec_from_file_location('a01new2', ROOT + '/agent01/r2/new2.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
import h2
for k in KS:
    d = h2.load(k); d['k'] = k; P[k] = [(int(d['ts_ms'][t]), kk) for t, kk in m.NEW['NEW1'](d)]
'''
CASES = {'C65': ('agent01', A01R2), 'C1': ('agent01', A01), 'C51': ('agent01', A01N), 'C52': ('agent01', A01N),
         'C63': ('agent01', A10V), 'C64': ('agent01', A10V),
         'C11': ('agent03', A03), 'C12': ('agent03', A03), 'C13': ('agent03', A03),
         'C16': ('agent04', A04), 'C41c': ('agent09', A04C41C), 'C56': ('agent10', A04C48C), 'C59': ('agent10', A08C48C),
         'C41': ('agent09', A09), 'C32': ('agent07', A07), 'C47': ('agent10', A10), 'C48': ('agent10', A10)}

if __name__ == '__main__':
    if sys.argv[1] == 'all':
        for c in CASES:
            r = subprocess.run([sys.executable, '-B', __file__, c], cwd=ME, capture_output=True, text=True)
            print(r.stdout.strip() or ('FAIL ' + c + ' ' + r.stderr[-800:]))
        raise SystemExit
    cid = sys.argv[1]
    folder, code = CASES[cid]
    here = ROOT + '/' + folder
    sys.path.insert(0, here); sys.path.insert(1, ROOT)
    os.chdir(ME)
    g = {'CID': cid, 'KS': K, 'P': {}, 'ROOT': ROOT, 'sys': sys, 'os': os, 'io': io}
    exec(GUARD, g)
    _o = sys.stdout; sys.stdout = io.StringIO()
    try:
        exec(code, g)
    finally:
        sys.stdout = _o
    os.makedirs(OUT, exist_ok=True)
    json.dump(g['P'], open('%s/auth_%s.json' % (OUT, cid), 'w'))
    print(cid, {k: len(v) for k, v in g['P'].items()})
