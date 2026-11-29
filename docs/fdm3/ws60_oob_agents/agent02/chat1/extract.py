"""chat round 1 (agent02): pull a candidate's predictions out of its AUTHOR'S OWN code, without running the author's
ledger/report paths (nothing is written outside agent02/). Dumps agent02/chat1/preds/<CID>.json:
{"1min": [[ts_utc, kind], ...], "3min": [...]} with kind 'over77' / 'under23'.
run: python3 extract.py <CID>   (one process per author, so the authors' same-named helper modules never collide)"""
import json
import os
import runpy
import sys

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent02/chat1/preds'

SPEC = {
    'C1': ('agent01', 'idea95.py'), 'C2': ('agent01', 'idea54.py'), 'C3': ('agent01', 'idea99.py'),
    'C4': ('agent01', 'idea39.py'), 'C5': ('agent01', 'idea96.py'),
    'C6': ('agent02', 97), 'C7': ('agent02', 98), 'C8': ('agent02', 61), 'C9': ('agent02', 65), 'C10': ('agent02', 100),
    'C11': ('agent03', ('ideas2', 48)), 'C12': ('agent03', ('ideas4', 99)), 'C13': ('agent03', ('ideas4', 90)),
    'C14': ('agent03', ('ideas4', 89)), 'C15': ('agent03', ('ideas4', 83)),
    'C16': ('agent04', ('ideas2', 'i33')), 'C17': ('agent04', ('ideas2', 'i37')), 'C18': ('agent04', ('ideas3', 'i75')),
    'C19': ('agent04', ('ideas3', 'i73')), 'C20': ('agent04', ('ideas3', 'i72')),
    'C46': ('agent10', 'i48'), 'C47': ('agent10', 'i58'), 'C48': ('agent10', 'i95'), 'C49': ('agent10', 'i29'),
    'C50': ('agent10', 'i65'),
}


def norm(d, P):
    out = []
    for t, k in P:
        if k in (1, -1):
            k = 'over77' if k == 1 else 'under23'
        out.append([str(d['ts_utc'][int(t)]), str(k)])
    return out


def main(cid):
    who, what = SPEC[cid]
    here = ROOT + '/' + who
    os.chdir(here)
    sys.path.insert(0, here)
    res = {}
    if who == 'agent01':
        import h, h2, h3  # noqa: E401
        cap = {}
        h2.run = lambda *a, **kw: cap.setdefault('pred', a[8]) and {}
        h.run = lambda *a, **kw: cap.setdefault('pred', a[7]) and {}
        h3.by_kind = lambda *a, **kw: None
        h2.diag = lambda *a, **kw: None
        g = runpy.run_path(here + '/' + what, run_name='agent02_extract')
        pred = g.get('pred') or cap['pred']
        for k in ('1min', '3min'):
            d = h2.load(k)
            res[k] = norm(d, pred(d))
    elif who == 'agent02':
        import h2, ideas3, ideas4  # noqa: E401
        f = ideas4.IDEAS.get(what) or ideas3.IDEAS[what]
        mk = f()['make']
        for k in ('1min', '3min'):
            d = h2.load(k)
            p, _ = mk(d)
            res[k] = norm(d, p)
    elif who == 'agent03':
        import importlib
        import h3 as H
        mod, n = what
        M = importlib.import_module(mod)
        build = M.IDEAS[n][1]
        for k in ('1min', '3min'):
            d = H.get(k)
            p, _ = build(d)
            res[k] = norm(d, p)
    elif who == 'agent04':
        import importlib
        import a04lib as A
        mod, fn = what
        M = importlib.import_module(mod)
        spec = getattr(M, fn)()
        for k in ('1min', '3min'):
            d, _ = A.load2(k)
            P, _ = spec['make'](d, k)
            res[k] = norm(d, [(p[0], p[1]) for p in P])
    elif who == 'agent10':
        import importlib
        import h10 as H
        M = importlib.import_module(what)
        for k in ('1min', '3min'):
            d = H.load(k)
            pi, pk = M.gen(d)
            res[k] = norm(d, zip(list(pi), [int(x) for x in pk]))
    json.dump(res, open('%s/%s.json' % (OUT, cid), 'w'))
    print(cid, who, what, {k: len(v) for k, v in res.items()})


if __name__ == '__main__':
    main(sys.argv[1])
