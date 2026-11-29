"""round 2: build one candidate's predictions (row, kind) from its AUTHOR's own code, on one table, with the six lines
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
}

if __name__ == '__main__':
    P = sorted(set(BUILD[CID]()))
    ts = _full(TAB)['ts_utc']
    json.dump({'cid': CID, 'table': TAB, 'cut': CUT, 'n_rows': _ncut(TAB), 'ts0': str(ts[0]),
               'P': [[int(t), q, str(ts[t])] for t, q in P]}, open(OUT, 'w'))
