"""agent08 chat round 1: capture every candidate's prediction rows from its AUTHOR'S OWN code, with no file written
outside agent08/ (open() is guarded), and score them with the author's own scorer (to check the reported numbers).
python3 -B cap.py CID  ->  agent08/capt/CID.json  {'1min': {'preds': [[row, side], ...], 'author': {...}}, '3min': ...}
side is 'over77' (from a trough) or 'under23' (from a peak). Row indices are the data.py rows (all caches align).
"""
import builtins
import io
import json
import os
import sys

A = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/'
ME = A + 'agent08/'
SCR = '/tmp/claude-1000/'
T = ('1min', '3min')
_open = builtins.open


def _guard(file, mode='r', *a, **kw):
    if isinstance(file, (str, bytes, os.PathLike)) and any(c in mode for c in 'wax+'):
        p = os.path.abspath(os.fsdecode(file))
        if not (p.startswith(ME) or p.startswith(SCR)):
            raise PermissionError('agent08 guard: refused write to ' + p)
    return _open(file, mode, *a, **kw)


builtins.open = _guard
io.open = _guard
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
sys.dont_write_bytecode = True


class Cap(Exception):
    pass


def into(agent):
    sys.path.insert(0, A + agent)
    sys.path.insert(1, A)
    os.chdir(A + agent)


def S(kind):
    if kind in ('over77', 'under23'):
        return kind
    if kind in (1, 'trough', 'T', 't'):
        return 'over77'
    if kind in (-1, 'peak', 'P', 'p'):
        return 'under23'
    raise ValueError(kind)


def pack(P):
    return sorted(set((int(p[0]), S(p[1])) for p in P))


def num(r, ev='events_predicted', lead='median_lead_min'):
    return {'correct': int(r['correct']), 'predictions': int(r['predictions']), 'events_predicted': int(r[ev]),
            'median_lead_min': r[lead]}


# ---------------------------------------------------------------------------------------------------- per author
def a01(script):
    into('agent01')
    import h
    import h2
    cap = {}

    def fake(*a, **kw):
        cap['pred'] = a[7] if len(a) > 7 else kw['pred_fn']
        raise Cap()
    h.run = fake; h2.run = fake
    try:
        exec(compile(_open(script).read(), script, 'exec'), {'__name__': '__main__', '__file__': A + 'agent01/' + script})
    except Cap:
        pass
    out = {}
    for k in T:
        d = h2.load(k)
        P = list(cap['pred'](d))
        out[k] = {'preds': pack(P), 'author': num(h2.evaluate(d, P))}
    return out


def a02(mod, n):
    into('agent02')
    import h2
    M = __import__(mod)
    spec = M.IDEAS[n]()
    out = {}
    for k in T:
        d = h2.load(k)
        p, bp = spec['make'](d)
        r = h2.score(d, p)
        out[k] = {'preds': pack(p), 'author': num(r)}
    return out


def a03(mod, n):
    into('agent03')
    import h3 as H
    M = __import__(mod)
    meta, build = M.IDEAS[n]
    out = {}
    for k in T:
        d = H.get(k)
        p, bp = build(d)
        r = H.score(d, p)
        out[k] = {'preds': pack(p), 'author': num(r)}
    return out


def a04(mod, n):
    into('agent04')
    import a04lib as AL
    M = __import__(mod)
    spec = getattr(M, 'i%d' % n)()
    res = AL.evaluate2(lambda d, k: ([(q[0], q[1]) for q in spec['make'](d, k)[0]],
                                     [(q[0], q[1]) for q in spec['make'](d, k)[1]]), quiet=True)
    out = {}
    for k in T:
        d, ev = AL.load2(k)
        P, B = spec['make'](d, k)
        r = res[k][0]
        out[k] = {'preds': pack(P), 'author': {'correct': int(r['correct']), 'predictions': int(r['predictions']),
                                               'events_predicted': int(r['called']['events']),
                                               'median_lead_min': r['called']['median_lead_min']}}
    return out


def a05(mod, n):
    into('agent05')
    import h5n
    M = __import__(mod)
    I = M.IDEAS[n]
    out = {}
    for k in T:
        d = h5n.load(k)
        P = list(I['preds'](d))
        r = h5n.score(d, P)
        out[k] = {'preds': pack(P), 'author': num(r)}
    return out


def a06(mod, n):
    into('agent06')
    import h6b
    M = __import__(mod)
    meta, f, yes = M.I[n]()
    out = {}
    for k in T:
        d = h6b.load(k)
        p, b = f(d)
        r, bb = h6b.score(d, p, b)
        out[k] = {'preds': pack(p), 'author': num(r), 'window_rule': meta.get('condition', '')[-200:]}
    return out


def a07(script):
    into('agent07')
    import helper as H
    cap = {}

    def fake(*a, **kw):
        cap['pred'] = a[7]
        raise Cap()
    H.run = fake
    try:
        exec(compile(_open(script).read(), script, 'exec'), {'__name__': '__main__', '__file__': A + 'agent07/' + script})
    except Cap:
        pass
    out = {}
    for k in T:
        P = list(cap['pred'](k))
        r = H.score(k, P)
        out[k] = {'preds': pack(P), 'author': {x: r.get(x) for x in ('correct', 'predictions', 'events_predicted',
                                                                       'median_lead_min', 'median_lead_first_min')}}
    return out


def a09(mod):
    into('agent09')
    import h9
    import common
    common.go = lambda *a, **kw: None          # idea47 / idea49 call go() at import; capture f only, write nothing
    M = __import__(mod)
    out = {}
    for k in T:
        d = h9.load(k)
        P = list(M.f(d))
        r = h9.score(d, P)
        out[k] = {'preds': pack(P), 'author': {x: r.get(x) for x in ('correct', 'predictions', 'events_predicted',
                                                                       'median_lead_min')}}
    return out


def a10(mod):
    into('agent10')
    import h10 as H
    M = __import__(mod)
    out = {}
    for k in T:
        d = H.load(k)
        pi, pk = M.gen(d)
        r = H.score(d, pi, pk)
        out[k] = {'preds': pack(zip(list(pi), list(pk))), 'author': num(r)}
    return out


def a08(mod, srcs=None):
    into('agent08')
    import h8
    M = __import__(mod)
    out = {}
    for k in T:
        P = list(M.f(k, srcs) if srcs else M.f(k))
        r = h8.score(k, P)
        out[k] = {'preds': pack(P), 'author': num(r)}
    return out


def a01new(name):
    into('agent01')
    sys.path.insert(0, A + 'agent01/r1')
    import h2
    import new as NW
    out = {}
    for k in T:
        d = h2.load(k)
        P = list(NW.NEW[name](d))
        out[k] = {'preds': pack(P), 'author': num(h2.evaluate(d, P))}
    return out


C = {
    'A01NEW1': (a01new, 'NEW1'), 'A01NEW2': (a01new, 'NEW2'), 'A01NEW_B': (a01new, 'NEW_B'),
    'C1': (a01, 'idea95.py'), 'C2': (a01, 'idea54.py'), 'C3': (a01, 'idea99.py'), 'C4': (a01, 'idea39.py'),
    'C5': (a01, 'idea96.py'),
    'C6': (a02, 'ideas4', 97), 'C7': (a02, 'ideas4', 98), 'C8': (a02, 'ideas3', 61), 'C9': (a02, 'ideas3', 65),
    'C10': (a02, 'ideas4', 100),
    'C11': (a03, 'ideas2', 48), 'C12': (a03, 'ideas4', 99), 'C13': (a03, 'ideas4', 90), 'C14': (a03, 'ideas4', 89),
    'C15': (a03, 'ideas4', 83),
    'C16': (a04, 'ideas2', 33), 'C17': (a04, 'ideas2', 37), 'C18': (a04, 'ideas3', 75), 'C19': (a04, 'ideas3', 73),
    'C20': (a04, 'ideas3', 72),
    'C21': (a05, 'ideas4', 99), 'C22': (a05, 'ideas4', 84), 'C23': (a05, 'ideas4', 96), 'C24': (a05, 'ideas3', 73),
    'C25': (a05, 'ideas3', 74),
    'C26': (a06, 'ideas2', 26), 'C27': (a06, 'ideas3', 70), 'C28': (a06, 'ideas4', 84), 'C29': (a06, 'ideas2', 34),
    'C30': (a06, 'ideas2', 31),
    'C31': (a07, 'i90.py'), 'C32': (a07, 'i95.py'), 'C33': (a07, 'i93.py'), 'C34': (a07, 'i55.py'), 'C35': (a07, 'i46.py'),
    'C41': (a09, 'idea100'), 'C42': (a09, 'idea68'), 'C43': (a09, 'idea85'), 'C44': (a09, 'idea47'), 'C45': (a09, 'idea49'),
    'C36': (a08, 'i23', ['ws3r']), 'C37': (a08, 'i46'), 'C38': (a08, 'i23'), 'C39': (a08, 'i23', ['ws5r']),
    'C40': (a08, 'i78'),
    'C46': (a10, 'i48'), 'C47': (a10, 'i58'), 'C48': (a10, 'i95'), 'C49': (a10, 'i29'), 'C50': (a10, 'i65'),
}

if __name__ == '__main__':
    cid = sys.argv[1]
    f, *args = C[cid]
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        out = f(*args)
    os.makedirs(ME + 'capt', exist_ok=True)
    with _open(ME + 'capt/%s.json' % cid, 'w') as fh:
        json.dump(out, fh, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print(cid, ' | '.join('%s %s/%s ev %s lead %s (n preds %d)' % (
        k, out[k]['author']['correct'], out[k]['author']['predictions'], out[k]['author']['events_predicted'],
        out[k]['author']['median_lead_min'], len(out[k]['preds'])) for k in T))
