"""round 3 (copy of r2/get2.py, writes r3/preds): build one candidate's (known row, kind) list from its AUTHOR's own code, both tables, read only.

python3 -B get2.py <src>   -> writes agent01/r2/preds/<src>.json = {'1min': [[ts_utc, kind], ...], '3min': [...]}
Run one subprocess per src (module names clash across agents). cwd stays agent01/r2 (the DB log handler writes ./logs,
so nothing lands in another agent's folder), bytecode writing is off, and no author ledger / run / go function runs.

src: C11 C12 C13 (agent03 IDEAS), C16 (agent04 ideas2.i33), C46 C47 C48 (agent10 gen), C32 (agent07 i95.py, AG7_PROBE),
     C41 (agent09 idea100.f), C41c (agent04 chat1/c41_causal.f_c), C53 (agent03: C11 + chat1_seam.filt(intent)),
     C56 (agent04 chat1/c48_causal.gen_c), C59 (agent08 c48_causal.py gen_c, taken from its source text),
     C63 C64 (agent10 xc_variants V3 / V4)
"""
import ast
import contextlib
import importlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent01/r3/preds'
A = lambda ag: os.path.join(ROOT, ag)


def kind_of(k):
    if isinstance(k, str):
        return {'over77': 'over77', 'trough': 'over77', 'under23': 'under23', 'peak': 'under23'}[k]
    return {1: 'over77', -1: 'under23'}[int(k)]


def norm(d, P):
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):
        P = list(zip(P[0].tolist(), P[1].tolist()))
    return sorted({(str(d['ts_utc'][int(p[0])]), kind_of(p[1])) for p in P})


def path(*ags):
    for ag in reversed(ags):
        sys.path.insert(0, A(ag))
    sys.path.insert(len(ags), ROOT)


def build(src):
    out = {}
    q = io.StringIO()
    with contextlib.redirect_stdout(q):
        if src in ('C11', 'C12', 'C13', 'C14', 'C53'):
            path('agent03')
            import h3 as H
            mod, n = {'C11': ('ideas2', 48), 'C12': ('ideas4', 99), 'C13': ('ideas4', 90), 'C14': ('ideas4', 89), 'C53': ('ideas2', 48)}[src]
            M = importlib.import_module(mod)
            fn = M.IDEAS[n][1]
            if src == 'C53':
                import chat1_seam as Q
            for k in ('1min', '3min'):
                d = H.get(k)
                P = [(int(p[0]), kind_of(p[1])) for p in fn(d)[0]]
                if src == 'C53':
                    P = Q.filt(d, sorted(set(P)), Q.intent(d))
                out[k] = norm(d, P)
        elif src == 'C16':
            path('agent04')
            import a04lib as AL
            M = importlib.import_module('ideas2')
            spec = M.i33()
            for k in ('1min', '3min'):
                d, ev = AL.load2(k)
                out[k] = norm(d, [(p[0], p[1]) for p in spec['make'](d, k)[0]])
        elif src in ('C46', 'C47', 'C48'):
            path('agent10')
            import h10
            M = importlib.import_module({'C46': 'i48', 'C47': 'i58', 'C48': 'i95'}[src])
            for k in ('1min', '3min'):
                d = h10.load(k)
                out[k] = norm(d, M.gen(d))
        elif src == 'C32':
            os.environ['AG7_PROBE'] = '1'
            path('agent07')
            import helper as H7
            p = A('agent07') + '/i95.py'
            exec(compile(open(p).read(), p, 'exec'), {'__name__': '__main__', '__file__': p})
            for k in ('1min', '3min'):
                d = H7.get(k)[0]
                out[k] = norm(d, H7.LAST[k])
        elif src == 'C41':
            path('agent09')
            import common, h9

            class Got(Exception):
                pass
            box = {}

            def cap(*a, **kw):
                box['f'] = kw.get('fn_preds', a[1] if len(a) > 1 else None)
                raise Got()
            common.go = cap
            p = A('agent09') + '/idea100.py'
            try:
                exec(compile(open(p).read(), p, 'exec'), {'__name__': '__main__', '__file__': p})
            except Got:
                pass
            for k in ('1min', '3min'):
                d = h9.load(k)
                out[k] = norm(d, box['f'](d))
        elif src == 'C41c':
            path('agent04/chat1', 'agent09')
            import c41_causal as CC
            import h9
            for k in ('1min', '3min'):
                d = h9.load(k)
                out[k] = norm(d, CC.f_c(d))
        elif src == 'C56':
            path('agent04/chat1', 'agent10')
            import c48_causal as CC
            import h10
            for k in ('1min', '3min'):
                d = h10.load(k)
                out[k] = norm(d, CC.gen_c(d))
        elif src == 'C59':
            path('agent10')
            import numpy as np
            import data as D
            import h10 as H, h10x as X, h10y as Y, i95
            p = A('agent08') + '/c48_causal.py'
            tree = ast.parse(open(p).read())
            fn = [x for x in tree.body if isinstance(x, ast.FunctionDef) and x.name == 'gen_c'][0]
            ns = {'np': np, 'D': D, 'H': H, 'X': X, 'Y': Y, 'i95': i95}
            exec(compile(ast.Module(body=[fn], type_ignores=[]), p, 'exec'), ns)
            for k in ('1min', '3min'):
                d = H.load(k)
                out[k] = norm(d, ns['gen_c'](d))
        elif src == 'B41':      # C41's base, agent09 idea68.b: every ws3r and ws10r stretch trough / peak
            path('agent09')
            import h9, idea68
            for k in ('1min', '3min'):
                d = h9.load(k)
                out[k] = norm(d, idea68.b(d))
        elif src == 'B32':      # C32's base, agent07: every rise-rule extremum of ws3r / ws10r / ws15r
            os.environ['AG7_PROBE'] = '1'
            path('agent07')
            import helper as H7, cond3 as C3, cond4 as C4
            for k in ('1min', '3min'):
                d = H7.get(k)[0]
                out[k] = norm(d, C3.every_ex(C4.L3)(k))
        elif src in ('C63', 'C64'):
            sys.path.insert(0, A('agent10'))
            import xc_variants as XV
            import h2
            for k in ('1min', '3min'):
                d = h2.load(k)
                out[k] = norm(d, XV.V[{'C63': 'V3', 'C64': 'V4'}[src]](d))
        else:
            raise SystemExit('unknown src ' + src)
    json.dump(out, open(os.path.join(OUT, src + '.json'), 'w'))
    print(src, {k: len(v) for k, v in out.items()})


if __name__ == '__main__':
    os.chdir(ROOT + '/agent01/r3')
    build(sys.argv[1])
