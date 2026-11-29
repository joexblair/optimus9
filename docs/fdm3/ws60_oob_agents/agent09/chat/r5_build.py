"""round 5 (copy of r4_build.py + T3 = turn on ws3r, T3q = turn on ws3r ws15r ws30r, dp variants of T5 / T3 / T3q; r4 doc: copy of r3_build.py + agent10 turn-rule fence builders: T52 = agent10 i52.gen, T4 / T5 = the same rule on
ws3r ws10r ws15r ws30r / on all five lines, as agent05 r2_build.a10_turn): build one candidate's predictions (row, kind) from its AUTHOR's own code, on one table, with the six lines
CUT at a given row (the truncation test of house rule 2: a prediction made at row T may use only rows at or before T).

python3 -B r2_build.py <cid> <table> <cut_ts|full> <out.json>
  cut_ts = 'YYYY-MM-DD HH:MM:SS': every array of the table is sliced to the rows at or before cut_ts BEFORE any author
  code sees it. 'full' = no cut.
How the cut reaches each author's loader (read only; nothing is written outside agent09/ and the out file):
  data.load      -> replaced: the same rows read from agent09/cache_<table>.npz (written from data.load), then sliced
  numpy.load     -> wrapped: an author's cache_<table>.npz is read as it is, then every array of the table's length is
                    sliced (agent01 h, agent09 h9, agent10 h10)
  agent04 a04lib.load -> replaced: (data.load(k), data.events(d)) on the sliced rows (its pickle is not read)
One process per call, so no author memo holds rows from another cut. Bytecode writing is off.
"""
import io
import json
import os
import runpy
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
A9 = ROOT + '/agent09'
sys.path.insert(0, ROOT)
import numpy as np  # noqa: E402

CID, TAB, CUT, OUT = sys.argv[1:5]
OUT = os.path.abspath(OUT)
_np_load = np.load
_FULL = {}


def _full(k):
    if k not in _FULL:
        z = _np_load(A9 + '/cache_%s.npz' % k)
        _FULL[k] = {n: z[n] for n in z.files}
    return _FULL[k]


def _ncut(k):
    ts = _full(k)['ts_utc']
    return len(ts) if CUT == 'full' else int(np.searchsorted(ts, CUT, side='right'))


def _slice(z, k):
    N = len(_full(k)['ts_utc']); c = _ncut(k)
    out = {}
    for n in z:
        v = z[n]
        out[n] = v[:c].copy() if isinstance(v, np.ndarray) and v.ndim >= 1 and len(v) == N else v
    return out


class _Z(dict):
    @property
    def files(self):
        return list(self.keys())

    def close(self):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _load_wrap(p, *a, **kw):
    b = os.path.basename(str(p))
    for k in ('1min', '3min'):
        if b == 'cache_%s.npz' % k:
            z = _np_load(p, *a, **kw)
            return _Z(_slice({n: z[n] for n in z.files}, k))
    return _np_load(p, *a, **kw)


np.load = _load_wrap
_o = sys.stdout; sys.stdout = io.StringIO()
import data as D  # noqa: E402
sys.stdout = _o
D.load = lambda k: _slice(_full(k), k)


def norm(q):
    if isinstance(q, str):
        return {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}[q]
    return 'over77' if int(q) == 1 else 'under23'


class Caught(Exception):
    pass


def into(folder):
    here = os.path.join(ROOT, folder)
    os.chdir(here)
    sys.path.insert(0, here)
    return here


def a01_idea(fname):
    here = into('agent01')
    import h2
    cap = {}

    def catch(*a, **kw):
        cap['pred'] = a[7] if len(a) > 7 else kw['pred_fn']
        raise Caught()
    h2.run = catch
    try:
        runpy.run_path(os.path.join(here, fname), run_name='not_main')
    except Caught:
        pass
    d = h2.load(TAB)
    return [(int(t), norm(q)) for t, q in cap['pred'](d)]


def a01_new(name):
    here = into('agent01')
    g = runpy.run_path(here + '/r1/new.py', run_name='not_main')
    import h2
    d = h2.load(TAB)
    return [(int(t), norm(q)) for t, q in g['NEW'][name](d)]


def a03(modname, n):
    into('agent03')
    import importlib
    import h3
    mod = importlib.import_module(modname)
    d = h3.get(TAB)
    return [(int(p[0]), norm(p[1])) for p in mod.IDEAS[n][1](d)[0]]


def a03_new1():
    into('agent03')
    import importlib
    import h3
    import chat1_seam as Q
    mod = importlib.import_module('ideas2')
    d = h3.get(TAB)
    P = [(int(p[0]), norm(p[1])) for p in mod.IDEAS[48][1](d)[0]]
    return Q.filt(d, sorted(set(P)), Q.intent(d))


def a04_idea(modname, n):
    into('agent04')
    import importlib
    import a04lib as A
    A.load = lambda k: (D.load(k), D.events(D.load(k)))
    mod = importlib.import_module(modname)
    d, ev = A.load2(TAB)
    return [(int(p[0]), norm(p[1])) for p in getattr(mod, 'i%d' % n)()['make'](d, TAB)[0]]


def a04_c41c():
    sys.path.insert(0, A9)
    _o = sys.stdout; sys.stdout = io.StringIO()
    sys.path.insert(0, ROOT + '/agent04/chat1')
    import c41_causal as Q
    import h9
    sys.stdout = _o
    d = h9.load(TAB)
    return [(int(p[0]), norm(p[1])) for p in Q.f_c(d)]


def a04_c48c():
    here = into('agent10')
    sys.path.insert(0, ROOT + '/agent04/chat1')
    _o = sys.stdout; sys.stdout = io.StringIO()
    import c48_causal as Q
    import h10
    sys.stdout = _o
    os.chdir(here)
    d = h10.load(TAB)
    i, k = Q.gen_c(d)
    return [(int(a), norm(b)) for a, b in zip(i.tolist(), k.tolist())]


def a10(modname):
    into('agent10')
    import importlib
    import h10
    mod = importlib.import_module(modname)
    d = h10.load(TAB)
    i, k = mod.gen(d)
    return [(int(a), norm(b)) for a, b in zip(list(i), list(k))]


def a09_c41():
    sys.path.insert(0, A9)
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h9
    import idea100
    sys.stdout = _o
    d = h9.load(TAB)
    return [(int(p[0]), norm(p[1])) for p in idea100.f(d)]


def a07(fname):
    here = into('agent07')
    import helper as H
    cap = {}

    def catch(*a, **kw):
        cap['pred'] = a[7]
        raise Caught()
    H.run = catch
    try:
        runpy.run_path(os.path.join(here, fname), run_name='not_main')
    except Caught:
        pass
    return [(int(t), norm(q)) for t, q in cap['pred'](TAB)]


def a08_c59():
    """C59: agent08 c48_causal.gen_c, taken from its source text with ast (the file writes capt/ at import)."""
    import ast
    here = into('agent10')
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, h10x as X, h10y as Y, i95
    sys.stdout = _o
    p = ROOT + '/agent08/c48_causal.py'
    tree = ast.parse(open(p).read())
    fn = [x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == 'gen_c'][0]
    ns = {'np': np, 'D': D, 'H': H, 'X': X, 'Y': Y, 'i95': i95}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), p, 'exec'), ns)
    os.chdir(here)
    d = H.load(TAB)
    r = ns['gen_c'](d)
    if isinstance(r, tuple) and len(r) == 2 and hasattr(r[0], 'dtype'):
        r = list(zip(r[0].tolist(), r[1].tolist()))
    return [(int(p[0]), norm(p[1])) for p in r]


def a01_c65():
    """C65: agent01 r2/new2.py NEW['NEW1'] as its author runs it (C52 from r1/new.py, C41c from agent01's
    r2/preds/C41c.json, written by agent01's get2.py C41c). Full table only (it reads a stored file by ts)."""
    here = into('agent01')
    sys.path.insert(0, here + '/r1'); sys.path.insert(0, here + '/r2')
    os.chdir(here + '/r2')
    _o = sys.stdout; sys.stdout = io.StringIO()
    g = runpy.run_path(here + '/r2/new2.py', run_name='not_main')
    import score2 as S
    d = S.dget(TAB); d['k'] = TAB
    sys.stdout = _o
    return [(int(t), norm(q)) for t, q in g['NEW']['NEW1'](d)]


def a10_turn(lines, dp=10.0):
    """agent10 turn rule (h10y.ex_rows rule='turn', dp) filtered by h10x.beyond (trough while ws60r < 23, peak while
    ws60r > 77), on the named lines. lines = agent10 FAST is i52.gen itself."""
    into('agent10')
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10
    import h10x as X
    import h10y as Y
    sys.stdout = _o
    d = h10.load(TAB)
    i, k, r, v, l = Y.ex_rows(d, tuple(lines), rule='turn', dp=dp)
    m = X.beyond(d, i, k)
    return [(int(a), norm(b)) for a, b in zip(i[m].tolist(), k[m].tolist())]


BUILD = {
    'C1': lambda: a01_idea('idea95.py'),
    'C51': lambda: a01_new('NEW1'),
    'C52': lambda: a01_new('NEW2'),
    'C11': lambda: a03('ideas2', 48),
    'C12': lambda: a03('ideas4', 99),
    'C13': lambda: a03('ideas4', 90),
    'C53': a03_new1,
    'C16': lambda: a04_idea('ideas2', 33),
    'C41c': a04_c41c,
    'C48c': a04_c48c,
    'C46': lambda: a10('i48'),
    'C47': lambda: a10('i58'),
    'C48': lambda: a10('i95'),
    'C41': a09_c41,
    'C32': lambda: a07('i95.py'),
    'C59': a08_c59,
    'C65': a01_c65,
    'T52': lambda: a10('i52'),
    'T52b': lambda: a10_turn(('ws3r', 'ws5r', 'ws10r')),
    'T4': lambda: a10_turn(('ws3r', 'ws10r', 'ws15r', 'ws30r')),
    'T5': lambda: a10_turn(('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')),
}

BUILD['T3'] = lambda: a10_turn(('ws3r',))
BUILD['T3q'] = lambda: a10_turn(('ws3r', 'ws15r', 'ws30r'))
BUILD['T2f'] = lambda: a10_turn(('ws3r', 'ws10r'))
for _dp in ('5', '7.5', '12.5', '15', '20'):
    BUILD['T5dp' + _dp] = (lambda v: (lambda: a10_turn(('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), float(v))))(_dp)
    BUILD['T3dp' + _dp] = (lambda v: (lambda: a10_turn(('ws3r',), float(v))))(_dp)
    BUILD['T3qdp' + _dp] = (lambda v: (lambda: a10_turn(('ws3r', 'ws15r', 'ws30r'), float(v))))(_dp)
    BUILD['T2fdp' + _dp] = (lambda v: (lambda: a10_turn(('ws3r', 'ws10r'), float(v))))(_dp)
for _dp in ('5', '7.5', '12.5', '15', '20'):
    BUILD['T52dp' + _dp] = (lambda v: (lambda: a10_turn(('ws3r', 'ws5r', 'ws10r'), float(v))))(_dp)
    BUILD['T4dp' + _dp] = (lambda v: (lambda: a10_turn(('ws3r', 'ws10r', 'ws15r', 'ws30r'), float(v))))(_dp)

if CID.startswith('TL:'):
    BUILD[CID] = lambda: a10_turn(tuple(CID[3:].split(',')))
if __name__ == '__main__':
    P = sorted(set(BUILD[CID]()))
    ts = _full(TAB)['ts_utc']
    json.dump({'cid': CID, 'table': TAB, 'cut': CUT, 'n_rows': _ncut(TAB), 'ts0': str(ts[0]),
               'P': [[int(t), q, str(ts[t])] for t, q in P]}, open(OUT, 'w'))
