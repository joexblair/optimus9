"""chat round 5 (agent02, copy of chat4/extract4.py writing to chat5/preds; a10t also builds T52 dp variants from h10y.ex_rows on ws3r ws5r ws10r): pull a candidate's predictions from its AUTHOR'S OWN code, both tables.
- The working directory stays agent02/chat2 (the DB read's log handler writes to ./logs: in round 1 my extract chdir'd
  into agent03/ and appended its "MySQL connected / disconnected" lines to agent03/logs/info.log at 02:03-02:04; fixed).
- open() is guarded: any write outside agent02/ raises. Bytecode writing is off. No author run / ledger path is called.
Dumps agent02/chat2/preds/<CID>.json = {"1min": [[ts_utc, kind], ...], "3min": [...]}.
run: python3 extract2.py <GROUP>  (one process per group: the agents' helper module names collide)
  a01: C1 (agent01 idea95.py), C51 / C52 (agent01 r1/new.py NEW1 / NEW2), C63 / C64 (agent10 xc_variants.py V3 / V4),
       C52nj (C52 without the seam jump: agent01's fence_on(4 lines) + band99, armed)
  a03: C11 (agent03 ideas2 48), C12 (ideas4 99), C14 (ideas4 89), C53 (C11 + agent03 chat1_seam.filt(intent))
  a04: C16 (agent04 ideas2 i33)
  a09: C41 (agent09 idea100.f), C41c (agent04 chat1/c41_causal.f_c), C41core (idea89.mk(idea80.mk(35)), no seam blocks)
  a10: C47 (agent10 i58), C48 (i95), C56 (agent04 chat1/c48_causal.gen_c), C59 (agent08 c48_causal.py gen_c, its
       source exec'd alone: the script's top level writes into agent08/)"""
import ast
import numpy as np
import builtins
import io
import json
import os
import runpy
import sys

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
ME = ROOT + '/agent02/'
OUT = ME + 'chat5/preds'
_open = builtins.open


def _guard(file, mode='r', *a, **kw):
    if isinstance(file, (str, bytes, os.PathLike)) and any(c in mode for c in 'wax+'):
        p = os.path.abspath(os.fsdecode(file))
        if not p.startswith(ME):
            raise PermissionError('agent02 guard: refused write to ' + p)
    return _open(file, mode, *a, **kw)


builtins.open = _guard
io.open = _guard
sys.dont_write_bytecode = True
os.chdir(ME + 'chat5')


def kind_of(k):
    if isinstance(k, str):
        return {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}[k]
    return 'over77' if int(k) == 1 else 'under23'


def norm(d, P):
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):
        P = list(zip(P[0].tolist(), P[1].tolist()))
    return sorted({(str(d['ts_utc'][int(p[0])]), kind_of(p[1])) for p in P})


def dump(cid, res):
    json.dump({k: [list(x) for x in v] for k, v in res.items()}, _open('%s/%s.json' % (OUT, cid), 'w'))
    print(cid, {k: len(v) for k, v in res.items()}, file=sys.__stdout__)


def path(agent):
    sys.path.insert(0, ROOT + '/' + agent)
    if ROOT not in sys.path:
        sys.path.insert(1, ROOT)


class Done(Exception):
    pass


def g_a01():
    path('agent01')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h, h2  # noqa: E401
    cap = {}

    def fake(*a, **kw):
        cap['pred'] = a[7] if len(a) > 7 and callable(a[7]) else (a[8] if len(a) > 8 and callable(a[8]) else kw.get('pred_fn'))
        raise Done
    h.run = fake; h2.run = fake
    try:
        runpy.run_path(ROOT + '/agent01/idea95.py', run_name='__main__')
    except Done:
        pass
    sys.path.insert(0, ROOT + '/agent01/r1')
    new = runpy.run_path(ROOT + '/agent01/r1/new.py', run_name='agent02_r4')
    xc = runpy.run_path(ROOT + '/agent10/xc_variants.py', run_name='agent02_r4')
    sys.stdout = so
    import h5
    c52nj = lambda d: h5.arm_filter(d, new['fence_on'](d, ('ws3r', 'ws10r', 'ws15r', 'ws30r')) + new['band99'](d))
    F = {'C1': cap['pred'], 'C51': new['NEW']['NEW1'], 'C52': new['NEW']['NEW2'], 'C63': xc['V']['V3'], 'C64': xc['V']['V4'],
         'C52nj': c52nj}
    for cid, f in F.items():
        res = {}
        for k in ('1min', '3min'):
            d = h2.load(k)
            res[k] = norm(d, f(d))
        dump(cid, res)


def g_a03():
    path('agent03')
    so = sys.stdout; sys.stdout = io.StringIO()
    import importlib
    import numpy as np
    import h3 as H
    import chat1_seam as Q
    sys.stdout = so
    F = {'C11': ('ideas2', 48), 'C12': ('ideas4', 99), 'C14': ('ideas4', 89), 'C13': ('ideas4', 90)}
    got = {}
    for cid, (mod, n) in F.items():
        M = importlib.import_module(mod)
        res = {}
        for k in ('1min', '3min'):
            d = H.get(k)
            P = M.IDEAS[n][1](d)[0]
            res[k] = norm(d, P)
            got[(cid, k)] = [(int(p[0]), kind_of(p[1])) for p in P]
        dump(cid, res)
    res = {}
    for k in ('1min', '3min'):
        d = H.get(k)
        res[k] = norm(d, Q.filt(d, sorted(set(got[('C11', k)])), Q.intent(d)))
    dump('C53', res)


def g_a04():
    path('agent04')
    import importlib
    import a04lib as A
    M = importlib.import_module('ideas2')
    spec = M.i33()
    res = {}
    for k in ('1min', '3min'):
        d, _ = A.load2(k)
        res[k] = norm(d, [(p[0], p[1]) for p in spec['make'](d, k)[0]])
    dump('C16', res)


def g_a09():
    path('agent09')
    sys.path.insert(0, ROOT + '/agent04/chat1')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h9, idea100, idea80, idea89
    c41c = runpy.run_path(ROOT + '/agent04/chat1/c41_causal.py', run_name='agent02_r4')
    sys.stdout = so
    for cid, f in (('C41', idea100.f), ('C41c', c41c['f_c']), ('C41core', idea89.mk(idea80.mk(35)))):
        res = {}
        for k in ('1min', '3min'):
            d = h9.load(k)
            res[k] = norm(d, f(d))
        dump(cid, res)


def g_a10():
    path('agent10')
    sys.path.insert(0, ROOT + '/agent04/chat1')
    so = sys.stdout; sys.stdout = io.StringIO()
    import importlib
    import numpy as np
    import data as D
    import h10 as H, h10x as X, h10y as Y, i95
    c56 = runpy.run_path(ROOT + '/agent04/chat1/c48_causal.py', run_name='agent02_r4')
    src = _open(ROOT + '/agent08/c48_causal.py').read()
    fn = [n for n in ast.parse(src).body if isinstance(n, ast.FunctionDef) and n.name == 'gen_c'][0]
    ns = {'np': np, 'D': D, 'H': H, 'X': X, 'Y': Y, 'i95': i95}
    exec(compile(ast.Module(body=[fn], type_ignores=[]), 'agent08/c48_causal.py::gen_c', 'exec'), ns)
    sys.stdout = so
    F = {'C47': importlib.import_module('i58').gen, 'C46': importlib.import_module('i48').gen, 'C49': importlib.import_module('i29').gen, 'C48': i95.gen, 'C56': c56['gen_c'], 'C59': ns['gen_c']}
    for cid, f in F.items():
        res = {}
        for k in ('1min', '3min'):
            d = H.load(k)
            res[k] = norm(d, f(d))
        dump(cid, res)


def g_b01():
    """base rows of C52: every agent01 xback extremum of ws3r, ws10r, ws15r, ws30r (agent01 r1/base_new.py B4)"""
    path('agent01')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h, h2  # noqa: E401
    sys.stdout = so
    res = {}
    for k in ('1min', '3min'):
        d = h2.load(k)
        res[k] = norm(d, sum((h.allext(d, L) for L in ('ws3r', 'ws10r', 'ws15r', 'ws30r')), []))
    dump('B_C52', res)


def g_b03():
    """base rows of C11 / C53: agent03 IDEAS[48]'s own base (every R1 extremum of the five lines)"""
    path('agent03')
    so = sys.stdout; sys.stdout = io.StringIO()
    import importlib
    import h3 as H
    M = importlib.import_module('ideas2')
    sys.stdout = so
    res = {}
    for k in ('1min', '3min'):
        d = H.get(k)
        res[k] = norm(d, M.IDEAS[48][1](d)[1])
    dump('B_C53', res)


def g_b09():
    """base rows of C41 / C41c: agent09 idea68.b (every ws3r and ws10r stretch trough / peak)"""
    path('agent09')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h9, idea68
    sys.stdout = so
    res = {}
    for k in ('1min', '3min'):
        d = h9.load(k)
        res[k] = norm(d, idea68.b(d))
    dump('B_C41', res)


TURN = {  # agent10 turn rule (h10.extrema rule='turn'), fence filter h10x.beyond (trough ws60r < 23, peak ws60r > 77)
    'T52': None,                                              # agent10 i52.gen itself (ws3r ws5r ws10r, dp 10)
    'T5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'),
    'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
    'T3': ('ws3r',),
    'T3_15_30': ('ws3r', 'ws15r', 'ws30r'),
    'T3_30': ('ws3r', 'ws30r'),
    'T5_30': ('ws5r', 'ws30r'),
    'T35_10_30': ('ws3r', 'ws5r', 'ws10r', 'ws30r'),
}


def g_a10t():
    """turn-rule fence parts from agent10's own code: T52 = i52.gen; the others = h10y.ex_rows(lines, rule='turn', dp)
    filtered by h10x.beyond (agent05's C79 recipe). Also dp variants of T5 / T4: T5dp<dp>, T4dp<dp>."""
    path('agent10')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, h10x as X, h10y as Y, i52
    sys.stdout = so
    jobs = dict(TURN)
    for dp in (5.0, 7.5, 12.5, 15.0, 20.0):
        jobs['T5dp%g' % dp] = (TURN['T5'], dp)
        jobs['T4dp%g' % dp] = (TURN['T4'], dp)
        jobs['T3dp%g' % dp] = (TURN['T3'], dp)
        jobs['T3_15_30dp%g' % dp] = (TURN['T3_15_30'], dp)
        jobs['T52dp%g' % dp] = (('ws3r', 'ws5r', 'ws10r'), dp)
    for cid, spec in jobs.items():
        res = {}
        for k in ('1min', '3min'):
            d = H.load(k)
            if spec is None:
                i, kk = i52.gen(d)
                i2, kk2, r, v, l = Y.ex_rows(d, X.FAST, rule='turn')
                m = X.beyond(d, i2, kk2)
                assert sorted(zip(i.tolist(), kk.tolist())) == sorted(zip(i2[m].tolist(), kk2[m].tolist()))
                assert tuple(X.FAST) == ('ws3r', 'ws5r', 'ws10r'), X.FAST
            else:
                lines, dp = (spec, 10.0) if isinstance(spec[0], str) else spec
                i, kk, r, v, l = Y.ex_rows(d, tuple(lines), rule='turn', dp=dp)
                m = X.beyond(d, i, kk)
                i, kk = i[m], kk[m]
            res[k] = norm(d, list(zip(i.tolist(), kk.tolist())))
        dump(cid, res)


def g_b10t():
    """base rows of the turn parts: every turn-rule (dp 10) extremum of the five lines, no condition (agent10 ex_rows)"""
    path('agent10')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, h10y as Y
    sys.stdout = so
    for cid, lines in (('B_T5', TURN['T5']), ('B_T4', TURN['T4']), ('B_T52', ('ws3r', 'ws5r', 'ws10r'))):
        res = {}
        for k in ('1min', '3min'):
            d = H.load(k)
            i, kk, r, v, l = Y.ex_rows(d, tuple(lines), rule='turn')
            res[k] = norm(d, list(zip(i.tolist(), kk.tolist())))
        dump(cid, res)


def g_b2():
    """base rows for the slot 4 / 5 ids and the six-line union: B_C56 = agent10 i95.trig (every ws3r cross-rule
    extremum); B_T3 / B_T3_15_30 = every turn-rule extremum of those lines; B_X5 = every agent01 xback extremum of the
    five lines (agent01 h.allext)"""
    path('agent10')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, h10y as Y, i95
    sys.stdout = so
    for cid, f in (('B_C56', lambda d: i95.trig(d)),
                   ('B_T3', lambda d: Y.ex_rows(d, TURN['T3'], rule='turn')[:2]),
                   ('B_T3_15_30', lambda d: Y.ex_rows(d, TURN['T3_15_30'], rule='turn')[:2])):
        res = {}
        for k in ('1min', '3min'):
            d = H.load(k)
            i, kk = f(d)
            res[k] = norm(d, list(zip(np.asarray(i).tolist(), np.asarray(kk).tolist())))
        dump(cid, res)


def g_b3():
    """B_C12 = agent03 ideas4 IDEAS[99]'s own base rows"""
    path('agent03')
    so = sys.stdout; sys.stdout = io.StringIO()
    import importlib
    import h3 as H
    M = importlib.import_module('ideas4')
    sys.stdout = so
    res = {}
    for k in ('1min', '3min'):
        d = H.get(k)
        res[k] = norm(d, M.IDEAS[99][1](d)[1])
    dump('B_C12', res)


def g_b01x():
    path('agent01')
    so = sys.stdout; sys.stdout = io.StringIO()
    import h, h2  # noqa: E401
    sys.stdout = so
    res = {}
    for k in ('1min', '3min'):
        d = h2.load(k)
        res[k] = norm(d, sum((h.allext(d, L) for L in ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')), []))
    dump('B_X5', res)


if __name__ == '__main__':
    globals()['g_' + sys.argv[1]]()
