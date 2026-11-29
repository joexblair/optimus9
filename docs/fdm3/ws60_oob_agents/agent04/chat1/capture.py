"""Chat round 1 (agent04): capture one candidate's predictions from its AUTHOR'S OWN generator, both tables, without
running the author's ledger writer. Each author's run/go/do function is patched to capture pred_fn and stop.
Output: agent04/chat1/preds/<CID>.json = {'1min': [[ts_utc, kind, h_ts|None], ...], '3min': [...]}.
Run: python3 capture.py C1   (one process per candidate: the agents' helper module names collide)"""
import io
import json
import os
import runpy
import sys

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = os.path.join(ROOT, 'agent04', 'chat1', 'preds')

# CID -> (agent folder, how, arg)
CANDS = {
    'C1': ('agent01', 'a01', 'idea95.py'), 'C2': ('agent01', 'a01', 'idea54.py'), 'C3': ('agent01', 'a01', 'idea99.py'),
    'C4': ('agent01', 'a01', 'idea39.py'), 'C5': ('agent01', 'a01', 'idea96.py'),
    'C6': ('agent02', 'a02', ('ideas4', 97)), 'C7': ('agent02', 'a02', ('ideas4', 98)),
    'C8': ('agent02', 'a02', ('ideas3', 61)), 'C9': ('agent02', 'a02', ('ideas3', 65)),
    'C10': ('agent02', 'a02', ('ideas4', 100)),
    'C11': ('agent03', 'a03', ('ideas2', 48)), 'C12': ('agent03', 'a03', ('ideas4', 99)),
    'C13': ('agent03', 'a03', ('ideas4', 90)), 'C14': ('agent03', 'a03', ('ideas4', 89)),
    'C15': ('agent03', 'a03', ('ideas4', 83)),
    'C16': ('agent04', 'a04', ('ideas2', 33)), 'C17': ('agent04', 'a04', ('ideas2', 37)),
    'C18': ('agent04', 'a04', ('ideas3', 75)), 'C19': ('agent04', 'a04', ('ideas3', 73)),
    'C20': ('agent04', 'a04', ('ideas3', 72)),
    'C21': ('agent05', 'a05', ('ideas4', 99)), 'C22': ('agent05', 'a05', ('ideas4', 84)),
    'C23': ('agent05', 'a05', ('ideas4', 96)), 'C24': ('agent05', 'a05', ('ideas3', 73)),
    'C25': ('agent05', 'a05', ('ideas3', 74)),
    'C26': ('agent06', 'a06', ('ideas2', 26)), 'C27': ('agent06', 'a06', ('ideas3', 70)),
    'C28': ('agent06', 'a06', ('ideas4', 84)), 'C29': ('agent06', 'a06', ('ideas2', 34)),
    'C30': ('agent06', 'a06', ('ideas2', 31)),
    'C31': ('agent07', 'a07', 'i90.py'), 'C32': ('agent07', 'a07', 'i95.py'), 'C33': ('agent07', 'a07', 'i93.py'),
    'C34': ('agent07', 'a07', 'i55.py'), 'C35': ('agent07', 'a07', 'i46.py'),
    'C36': ('agent08', 'a08', 'i48.py'), 'C37': ('agent08', 'a08', 'i46.py'), 'C38': ('agent08', 'a08', 'i23.py'),
    'C39': ('agent08', 'a08', 'i50.py'), 'C40': ('agent08', 'a08', 'i78.py'),
    'C41': ('agent09', 'a09', 'idea100.py'), 'C42': ('agent09', 'a09', 'idea68.py'), 'C43': ('agent09', 'a09', 'idea85.py'),
    'C44': ('agent09', 'a09', 'idea47.py'), 'C45': ('agent09', 'a09', 'idea49.py'),
    'C46': ('agent10', 'a10', 'i48.py'), 'C47': ('agent10', 'a10', 'i58.py'), 'C48': ('agent10', 'a10', 'i95.py'),
    'C49': ('agent10', 'a10', 'i29.py'), 'C50': ('agent10', 'a10', 'i65.py'),
}


class Done(Exception):
    pass


def kind_of(k):
    if isinstance(k, str):
        if k in ('over77', 'trough', 'o', 'over'):
            return 'over77'
        if k in ('under23', 'peak', 'u', 'under'):
            return 'under23'
        raise ValueError('kind %r' % k)
    k = int(k)
    return {1: 'over77', -1: 'under23'}[k]


def norm(d, P):
    ts = d['ts_utc']
    out = []
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):       # agent10: (rows, kinds) arrays
        P = list(zip(P[0].tolist(), P[1].tolist()))
    for p in P:
        if isinstance(p, dict):
            raise ValueError('dict pred')
        r = int(p[0]); k = kind_of(p[1])
        h = p[2] if len(p) > 2 else None
        out.append([str(ts[r]), k, None if h is None else str(ts[int(h)])])
    return out


def dump(cid, got):
    json.dump(got, open(os.path.join(OUT, cid + '.json'), 'w'))
    print(cid, {k: len(v) for k, v in got.items()}, file=sys.__stdout__)


def main(cid):
    ag, how, arg = CANDS[cid]
    here = os.path.join(ROOT, ag)
    os.chdir(here)
    sys.path.insert(0, ROOT)
    sys.path.insert(0, here)
    sys.argv = ['x']
    got = {}
    sys.stdout = io.StringIO()
    try:
        if how == 'a01':
            import h2
            def run(n, idea, lines, er, cond, yes_if, script, pred_fn, base_fn, *a, **kw):
                for k in ('1min', '3min'):
                    d = h2.load(k); got[k] = norm(d, pred_fn(d)); got['b' + k] = norm(d, base_fn(d))
                raise Done
            h2.run = run
            try:
                runpy.run_path(os.path.join(here, arg), run_name='__main__')
            except Done:
                pass
        elif how == 'a02':
            import h2, importlib
            mod, n = arg
            M = importlib.import_module(mod)
            spec = M.IDEAS[n]()
            for k in ('1min', '3min'):
                d = h2.load(k); P, B = spec['make'](d); got[k] = norm(d, P); got['b' + k] = norm(d, B)
        elif how == 'a03':
            import h3 as H, importlib
            mod, n = arg
            M = importlib.import_module(mod)
            meta, fn = M.IDEAS[n]
            for k in ('1min', '3min'):
                d = H.get(k); P, B = fn(d); got[k] = norm(d, P); got['b' + k] = norm(d, B)
        elif how == 'a04':
            import a04lib as A, importlib
            mod, n = arg
            M = importlib.import_module(mod)
            spec = getattr(M, 'i%d' % n)()
            for k in ('1min', '3min'):
                d, ev = A.load2(k); P, B = spec['make'](d, k); got[k] = norm(d, [(p[0], p[1]) for p in P]); got['b' + k] = norm(d, [(p[0], p[1]) for p in B])
        elif how == 'a05':
            import h5n, importlib
            mod, n = arg
            M = importlib.import_module(mod)
            I = M.IDEAS[n]
            for k in ('1min', '3min'):
                d = h5n.load(k); got[k] = norm(d, I['preds'](d)); got['b' + k] = norm(d, I['base'](d))
        elif how == 'a06':
            import h6b, importlib
            mod, n = arg
            M = importlib.import_module(mod)
            meta, f, yes = M.I[n]()
            for k in ('1min', '3min'):
                d = h6b.load(k); P, B = f(d); got[k] = norm(d, P); got['b' + k] = norm(d, B)
        elif how == 'a07':
            import helper as HH
            def run(n, idea, lines, er, cond, yes_if, script, pred_fn, base_fn, yes_fn):
                for k in ('1min', '3min'):
                    d = HH.get(k)[0]; got[k] = norm(d, pred_fn(k)); got['b' + k] = norm(d, base_fn(k))
                raise Done
            HH.run = run
            try:
                runpy.run_path(os.path.join(here, arg), run_name='__main__')
            except Done:
                pass
        elif how == 'a08':
            import h8
            def do(N, idea, lines_, rule, cond, yes_if, fn_pred, fn_base, judge, script):
                for k in ('1min', '3min'):
                    d = h8.get(k)['d']; got[k] = norm(d, fn_pred(k)); got['b' + k] = norm(d, fn_base(k))
                raise Done
            h8.do = do
            try:
                runpy.run_path(os.path.join(here, arg), run_name='__main__')
            except Done:
                pass
        elif how == 'a09':
            import h9
            def run(name, fn_preds, fn_base, quiet=False):
                for k in ('1min', '3min'):
                    d = h9.load(k); got[k] = norm(d, fn_preds(d)); got['b' + k] = norm(d, fn_base(d))
                raise Done
            h9.run = run
            try:
                runpy.run_path(os.path.join(here, arg), run_name='__main__')
            except Done:
                pass
        elif how == 'a10':
            import h10 as H, h10x as X
            def go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes_fn=None):
                for k in ('1min', '3min'):
                    d = H.load(k); got[k] = norm(d, gen(d)); got['b' + k] = norm(d, base(d))
                raise Done
            X.go = go
            try:
                runpy.run_path(os.path.join(here, arg), run_name='__main__')
            except Done:
                pass
    finally:
        sys.stdout = sys.__stdout__
    assert set(got) == {'1min', '3min', 'b1min', 'b3min'}, (cid, list(got))
    dump(cid, got)


if __name__ == '__main__':
    main(sys.argv[1])
