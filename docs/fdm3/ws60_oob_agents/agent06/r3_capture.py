"""Chat round 3: fresh captures, from the AUTHORS' OWN CODE, of every member of the five ids I vote for.

  a01   C1  = agent01 idea95.py (its h2.run is stubbed so only the prediction function is kept)
        C52 = agent01 r1/new.py NEW['NEW2']
        C65 = agent01 r2/new2.py NEW['NEW1'] (= C52 OR agent01's own C41c dump, agent01/r2/preds/C41c.json)
  a03   C12 = agent03 ideas4.IDEAS[99]
  a04r  C16 = agent04 ideas2.i33
  a04c  C41c = agent04 chat1/c41_causal.f_c ; C56 = agent04 chat1/c48_causal.gen_c
  a10   C47 = agent10 i58.gen
The working directory is agent06/r3 (the database log lines land in agent06/r3/logs). Bytecode writing is off, no
author main / run / ledger function is called, and every open() for writing outside agent06/ raises.
Output: agent06/r3/preds_<group>.json = {cid: {'1min': [[ts_utc, kind], ...], '3min': [...]}}
Run: python3 -B r3_capture.py a01 | a03 | a04r | a04c | a10
"""
import builtins
import contextlib
import importlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
ME = ROOT + '/agent06'
OUT = ME + '/r3'
T = ('1min', '3min')
_open = builtins.open


def guarded_open(file, mode='r', *a, **k):
    if isinstance(file, (str, bytes, os.PathLike)) and any(c in mode for c in 'wax+'):
        p = os.path.realpath(os.fsdecode(file))
        if not p.startswith(ME + '/'):
            raise PermissionError('agent06 write guard: %s' % p)
    return _open(file, mode, *a, **k)


builtins.open = guarded_open
io.open = guarded_open


class Cap(Exception):
    pass


def kind_of(k):
    if k in ('over77', 'under23'):
        return k
    if k in ('trough', 'peak'):
        return 'over77' if k == 'trough' else 'under23'
    return {1: 'over77', -1: 'under23'}[int(k)]


def to_ts(d, P):
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):
        P = list(zip(P[0].tolist(), P[1].tolist()))
    return sorted({(str(d['ts_utc'][int(p[0])]), kind_of(p[1])) for p in P})


def quiet(f, *a):
    with contextlib.redirect_stdout(io.StringIO()):
        return f(*a)


def g_a01():
    A1 = ROOT + '/agent01'
    for p in (A1 + '/r2', A1, A1 + '/r1', ROOT):
        sys.path.append(p)
    with contextlib.redirect_stdout(io.StringIO()):
        import h2
        import h3
        import new as N
        import new2 as N2
        import score2 as S
    cap = {}

    def fake(n, idea, lines, ext, cond, yes_if, script, pred_fn, base_fn, *a, **k):
        cap['pred'] = pred_fn
        raise Cap
    h2.run = fake
    h2.diag = lambda *a, **k: None
    h3.by_kind = lambda *a, **k: None
    src = _open(A1 + '/idea95.py').read()
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(src, A1 + '/idea95.py', 'exec'), {'__name__': 'capt', '__file__': A1 + '/idea95.py'})
    except Cap:
        pass
    c1 = cap.pop('pred')
    res = {'C1': {}, 'C52': {}, 'C65': {}}
    for k in T:
        d = quiet(h2.load, k)
        res['C1'][k] = to_ts(d, quiet(c1, d))
        res['C52'][k] = to_ts(d, quiet(N.NEW['NEW2'], d))
        dd = quiet(S.dget, k)
        dd['k'] = k
        res['C65'][k] = to_ts(dd, quiet(N2.NEW['NEW1'], dd))
    return res


def g_a03():
    sys.path.insert(0, ROOT + '/agent03'); sys.path.insert(1, ROOT)
    with contextlib.redirect_stdout(io.StringIO()):
        import h3
        import ideas4
    meta, build = ideas4.IDEAS[99]
    res = {'C12': {}}
    for k in T:
        d = quiet(h3.get, k)
        res['C12'][k] = to_ts(d, quiet(build, d)[0])
    return res


def g_a04r():
    sys.path.insert(0, ROOT + '/agent04'); sys.path.insert(1, ROOT)
    with contextlib.redirect_stdout(io.StringIO()):
        import a04lib as AL
        import ideas2 as I2
    mk = I2.i33()['make']
    res = {'C16': {}}
    for k in T:
        d = quiet(AL.load2, k)[0]
        res['C16'][k] = to_ts(d, [(p[0], p[1]) for p in quiet(mk, d, k)[0]])
    return res


def g_a04c():
    sys.path.insert(0, ROOT + '/agent04/chat1')
    with contextlib.redirect_stdout(io.StringIO()):
        import c41_causal as A
        import c48_causal as B
    res = {'C41c': {}, 'C56': {}}
    for k in T:
        d = quiet(A.h9.load, k)
        res['C41c'][k] = to_ts(d, quiet(A.f_c, d))
        d = quiet(B.H.load, k)
        res['C56'][k] = to_ts(d, quiet(B.gen_c, d))
    return res


def g_a10():
    sys.path.insert(0, ROOT + '/agent10'); sys.path.insert(1, ROOT)
    with contextlib.redirect_stdout(io.StringIO()):
        import h10
        mod = importlib.import_module('i58')
    res = {'C47': {}}
    for k in T:
        d = quiet(h10.load, k)
        pi, pk = quiet(mod.gen, d)
        res['C47'][k] = to_ts(d, zip(pi, pk))
    return res


if __name__ == '__main__':
    grp = sys.argv[1]
    os.makedirs(OUT, exist_ok=True)
    os.chdir(OUT)
    r = {'a01': g_a01, 'a03': g_a03, 'a04r': g_a04r, 'a04c': g_a04c, 'a10': g_a10}[grp]()
    with _open(OUT + '/preds_%s.json' % grp, 'w') as f:
        json.dump(r, f)
    print(grp, {c: {k: len(v[k]) for k in T} for c, v in r.items()})
