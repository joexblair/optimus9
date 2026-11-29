"""round 1: take a candidate's predictions (row, kind) from its AUTHOR's own code, on both tables, and score them with the
AUTHOR's own scorer (to reproduce the numbers they reported). Read only.

python3 r1_get.py <cid>  -> writes agent09/chat/preds/<cid>.json:
  {'1min': {'ts0', 'n', 'P': [[row, kind], ...], 'author': {...author score fields...}}, '3min': {...}}
One subprocess per candidate (module names clash across agents). Bytecode writing is off. No author ledger / run function
runs: for the scripts that call their run() at import (agent01, agent07) run() is replaced by a catcher that keeps the
prediction builder and stops the script.
"""
import importlib
import json
import os
import runpy
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent09/chat/preds'

SPEC = {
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
    'C23': ('agent05', 'a05', ('ideas4', 96)), 'C24': ('agent05', 'a05', ('ideas3', 73)), 'C25': ('agent05', 'a05', ('ideas3', 74)),
    'C31': ('agent07', 'a07', 'i90.py'), 'C32': ('agent07', 'a07', 'i95.py'), 'C33': ('agent07', 'a07', 'i93.py'),
    'C34': ('agent07', 'a07', 'i55.py'), 'C35': ('agent07', 'a07', 'i46.py'),
    'C26': ('agent06', 'a06', ('ideas2', 26)), 'C27': ('agent06', 'a06', ('ideas3', 70)),
    'C28': ('agent06', 'a06', ('ideas4', 84)), 'C29': ('agent06', 'a06', ('ideas2', 34)),
    'C30': ('agent06', 'a06', ('ideas2', 31)),
    'C36': ('agent08', 'a08', 'i48.py'), 'C37': ('agent08', 'a08', 'i46.py'), 'C38': ('agent08', 'a08', 'i23.py'),
    'C39': ('agent08', 'a08', 'i50.py'), 'C40': ('agent08', 'a08', 'i78.py'),
    'C46': ('agent10', 'a10', 'i48'), 'C47': ('agent10', 'a10', 'i58'), 'C48': ('agent10', 'a10', 'i95'),
    'C49': ('agent10', 'a10', 'i29'), 'C50': ('agent10', 'a10', 'i65'),
}


class Caught(Exception):
    pass


def norm(k):
    if isinstance(k, str):
        return {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}[k]
    return 'over77' if int(k) == 1 else 'under23'


def pick(r):
    """the author's headline fields, whatever they named them."""
    if isinstance(r, tuple):
        r = r[0]
    keys = ('events', 'events_predicted', 'predictions', 'correct', 'precision', 'median_lead_min', 'lead_first',
            'median_lead_first', 'median_lead', 'days_held')
    return {k: r[k] for k in keys if isinstance(r, dict) and k in r and not isinstance(r[k], (list, dict))}


def get(cid):
    folder, kind, arg = SPEC[cid]
    here = os.path.join(ROOT, folder)
    os.chdir(here)
    sys.path.insert(0, here)
    sys.path.insert(1, ROOT)
    out = {}
    if kind == 'a01':
        import h2
        cap = {}

        def catch(*a, **kw):
            cap['pred'] = a[7] if len(a) > 7 else kw['pred_fn']
            raise Caught()
        h2.run = catch
        try:
            runpy.run_path(os.path.join(here, arg), run_name='not_main')
        except Caught:
            pass
        for k in ('1min', '3min'):
            d = h2.load(k)
            P = sorted(set((int(t), norm(q)) for t, q in cap['pred'](d)))
            out[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': P, 'author': pick(h2.evaluate(d, P))}
        return out
    if kind == 'a07':
        import helper as H
        cap = {}

        def catch(*a, **kw):
            cap['pred'] = a[7]
            raise Caught()
        H.run = catch
        try:
            runpy.run_path(os.path.join(here, arg), run_name='not_main')
        except Caught:
            pass
        for k in ('1min', '3min'):
            d, ev = H.get(k)
            P = sorted(set((int(t), norm(q)) for t, q in cap['pred'](k)))
            out[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': P, 'author': pick(H.score(k, P))}
        return out
    if kind == 'a08':
        import h8
        cap = {}

        def catch(*a, **kw):
            cap['pred'] = a[6]
            raise Caught()
        h8.do = catch
        try:
            runpy.run_path(os.path.join(here, arg), run_name='__main__')
        except Caught:
            pass
        for k in ('1min', '3min'):
            g = h8.get(k)
            P = sorted(set((int(t), norm(q)) for t, q in cap['pred'](k)))
            out[k] = {'ts0': int(g['d']['ts_ms'][0]), 'n': int(len(g['d']['ts_ms'])), 'P': P, 'author': pick(h8.score(k, P))}
        return out
    for k in ('1min', '3min'):
        if kind == 'a06':
            import h6b
            mod = importlib.import_module(arg[0])
            d = h6b.load(k)
            meta, f, yes = mod.I[arg[1]]()
            p, b = f(d)
            P = sorted(set((int(q[0]), norm(q[1])) for q in p))
            au = pick(h6b.score(d, p, b))
        elif kind == 'a02':
            import h2
            mod = importlib.import_module(arg[0])
            d = h2.load(k)
            P = mod.IDEAS[arg[1]]()['make'](d)[0]
            P = sorted(set((int(p[0]), norm(p[1])) for p in P))
            au = pick(h2.score(d, P))
        elif kind == 'a03':
            import h3
            mod = importlib.import_module(arg[0])
            d = h3.get(k)
            P = mod.IDEAS[arg[1]][1](d)[0]
            P = sorted(set((int(p[0]), norm(p[1])) for p in P))
            au = pick(h3.score(d, P))
        elif kind == 'a04':
            import a04lib as A
            mod = importlib.import_module(arg[0])
            d, ev = A.load2(k)
            P = getattr(mod, 'i%d' % arg[1])()['make'](d, k)[0]
            P2 = sorted(set((int(p[0]), norm(p[1])) for p in P))
            au = pick(A.score2(d, ev, P, k))
            P = P2
        elif kind == 'a05':
            import h5n
            mod = importlib.import_module(arg[0])
            d = h5n.load(k)
            P = mod.IDEAS[arg[1]]['preds'](d)
            P = sorted(set((int(p[0]), norm(p[1])) for p in P))
            au = pick(h5n.score(d, P))
        elif kind == 'a10':
            import h10
            mod = importlib.import_module(arg)
            d = h10.load(k)
            pi, pk = mod.gen(d)
            au = pick(h10.score(d, pi, pk))
            P = sorted(set((int(a), norm(b)) for a, b in zip(pi, pk)))
        out[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': P, 'author': au}
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    r = get(cid)
    os.makedirs(OUT, exist_ok=True)
    json.dump(r, open(os.path.join(OUT, cid + '.json'), 'w'))
    print(cid, {k: (len(v['P']), v['author']) for k, v in r.items()})
