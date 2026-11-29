"""Chat round 5 (agent04): fresh capture of every candidate I vote for, from its AUTHOR'S OWN builder, both tables.
One process per builder (the agents' helper module names collide). The working directory is agent04/chat4, so the
database log handler writes ./logs here. builtins.open refuses any write outside agent04/.
No author run / go / do / ledger function runs: each is patched to capture pred_fn and stop.
Output: chat5/preds/<CID>.json = {'1min': [[ts_utc, kind, None], ...], '3min': [...], 'b1min': [...], 'b3min': [...]}
Run: python3 -B capture5.py C1   (C1 C16 C41c C52 C65 C47 C48c C12 C13 T3 T4 T5 T1 T3q A01T5 A01T1 A01T3q), then\npython3 -B capture5.py unions\nT3 = agent10 i52.gen (turn rule, dp 10, ws3r ws5r ws10r, ws60r beyond 23 / 77); T4 = h10y.ex_rows turn on ws3r ws10r\nws15r ws30r + h10x.beyond; T5 = the same on all five lines; T1 = on ws3r; T3q = on ws3r ws15r ws30r.\nA01T* = agent01's own build of the same rule (agent01/r4/get4.my_turn), C80's author.\nC78 = C54 + T3, C79 = C65 + T4, C80 = C54 + T5, C81 = C56 + T1, C82 = C12 + T3q, C89 = C12 + T1."""
import builtins
import io
import json
import os
import runpy
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MINE = os.path.join(ROOT, 'agent04')
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'preds')
_open = builtins.open


def guarded(f, mode='r', *a, **kw):
    if any(c in mode for c in 'wax+') and not os.path.abspath(str(f)).startswith(MINE + '/'):
        raise PermissionError('agent04 capture5: write refused outside agent04/: %s' % f)
    return _open(f, mode, *a, **kw)


builtins.open = guarded
os.makedirs(os.path.join(HERE, 'logs'), exist_ok=True)
os.chdir(HERE)
L4 = ('ws3r', 'ws10r', 'ws15r', 'ws30r')
L5 = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r')


class Done(Exception):
    pass


def kind_of(k):
    if isinstance(k, str):
        return {'over77': 'over77', 'trough': 'over77', 'under23': 'under23', 'peak': 'under23'}[k]
    return {1: 'over77', -1: 'under23'}[int(k)]


def norm(d, P):
    ts = d['ts_utc']
    if isinstance(P, tuple) and len(P) == 2 and hasattr(P[0], 'dtype'):          # (rows, kinds) arrays
        P = list(zip(P[0].tolist(), P[1].tolist()))
    return [[str(ts[int(p[0])]), kind_of(p[1]), None] for p in P]


def dump(cid, got):
    assert set(got) == {'1min', '3min', 'b1min', 'b3min'}, (cid, list(got))
    json.dump(got, _open(os.path.join(OUT, cid + '.json'), 'w'))
    print(cid, {k: len(v) for k, v in got.items()}, file=sys.__stdout__)


def quiet(fn, *a):
    _o = sys.stdout; sys.stdout = io.StringIO()
    try:
        return fn(*a)
    finally:
        sys.stdout = _o


def c1():                                   # agent01 idea95.py, h2.run patched
    A = os.path.join(ROOT, 'agent01'); sys.path[:0] = [A, ROOT]; sys.argv = ['x']
    import h2
    got = {}

    def run(n, idea, lines, er, cond, yes_if, script, pred_fn, base_fn, *a, **kw):
        for k in ('1min', '3min'):
            d = h2.load(k); got[k] = norm(d, pred_fn(d)); got['b' + k] = norm(d, base_fn(d))
        raise Done
    h2.run = run
    try:
        quiet(runpy.run_path, os.path.join(A, 'idea95.py'), None, '__main__')
    except Done:
        pass
    dump('C1', got)


def c52_c65(cid):                           # agent01 r1/new.py NEW2 (C52); agent01 r2/new2.py NEW1 (C65)
    A = os.path.join(ROOT, 'agent01')
    sys.path[:0] = [os.path.join(A, 'r2'), A, os.path.join(A, 'r1'), ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h, h2
    import new as N
    if cid == 'C65':
        import new2 as N2
    sys.stdout = _o
    got = {}
    for k in ('1min', '3min'):
        d = dict(quiet(h2.load, k)); d['k'] = k
        if cid == 'C52':
            P = sorted(set(N.NEW['NEW2'](d))); B = sum((h.allext(d, L) for L in L4), [])
        else:
            P = N2.NEW['NEW1'](d); B = N2.BASE['NEW1'](d)
        got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump(cid, got)


def c16():                                  # agent04 ideas2 i33 (my own)
    sys.path[:0] = [MINE, ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import a04lib as A, ideas2
    sys.stdout = _o
    spec = ideas2.i33(); got = {}
    for k in ('1min', '3min'):
        d, ev = quiet(A.load2, k); P, B = spec['make'](d, k)
        got[k] = norm(d, [(p[0], p[1]) for p in P]); got['b' + k] = norm(d, [(p[0], p[1]) for p in B])
    dump('C16', got)


def c41c():                                 # agent09 idea 100 code, causal thresholds (agent04/chat1/c41_causal.f_c)
    sys.path[:0] = [os.path.join(MINE, 'chat1'), os.path.join(ROOT, 'agent09'), ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h9, idea68
    import c41_causal as Q
    sys.stdout = _o
    got = {}
    for k in ('1min', '3min'):
        d = quiet(h9.load, k); got[k] = norm(d, Q.f_c(d)); got['b' + k] = norm(d, idea68.b(d))
    dump('C41c', got)


def c47():                                  # agent10 i58.py, h10x.go patched
    A = os.path.join(ROOT, 'agent10'); sys.path[:0] = [A, ROOT]; sys.argv = ['x']
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, h10x as X
    sys.stdout = _o
    got = {}

    def go(N, IDEA, LINES, RULE, COND, YES, gen, base, yes_fn=None):
        for k in ('1min', '3min'):
            d = H.load(k); got[k] = norm(d, gen(d)); got['b' + k] = norm(d, base(d))
        raise Done
    X.go = go
    try:
        quiet(runpy.run_path, os.path.join(A, 'i58.py'), None, '__main__')
    except Done:
        pass
    dump('C47', got)


def c48c():                                 # agent10 i95 code, causal threshold (agent04/chat1/c48_causal.gen_c) = C56
    sys.path[:0] = [os.path.join(MINE, 'chat1'), os.path.join(ROOT, 'agent10'), ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, i95
    import c48_causal as Q
    sys.stdout = _o
    got = {}
    for k in ('1min', '3min'):
        d = quiet(H.load, k); got[k] = norm(d, Q.gen_c(d)); got['b' + k] = norm(d, i95.trig(d))
    dump('C56', got)


def c12():                                  # agent03 ideas4 99
    A = os.path.join(ROOT, 'agent03'); sys.path[:0] = [A, ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h3 as H, ideas4
    sys.stdout = _o
    meta, fn = ideas4.IDEAS[99]; got = {}
    for k in ('1min', '3min'):
        d = quiet(H.get, k); P, B = fn(d); got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump('C12', got)


def c13():                                  # agent03 ideas4 90
    A = os.path.join(ROOT, 'agent03'); sys.path[:0] = [A, ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h3 as H, ideas4
    sys.stdout = _o
    meta, fn = ideas4.IDEAS[90]; got = {}
    for k in ('1min', '3min'):
        d = quiet(H.get, k); P, B = fn(d); got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump('C13', got)


def a01turn(cid, lines):                    # agent01 r4/get4.my_turn (C80-C82's author's own build of the turn rule)
    A = os.path.join(ROOT, 'agent01', 'r4'); sys.path[:0] = [A, ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import data as D
    import get4
    sys.stdout = _o
    got = {}
    for k in ('1min', '3min'):
        d = D.load(k); d['_k'] = k
        P = get4.my_turn(d, lines); B = get4.my_turn(d, lines, allx=True)
        got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump(cid, got)


def turn(cid, lines):                       # agent10 turn rule (h10y.ex_rows rule='turn', dp 10) filtered by h10x.beyond
    A = os.path.join(ROOT, 'agent10'); sys.path[:0] = [A, ROOT]
    _o = sys.stdout; sys.stdout = io.StringIO()
    import h10 as H, h10x as X, h10y as Y, i52
    sys.stdout = _o
    got = {}
    for k in ('1min', '3min'):
        d = quiet(H.load, k)
        if cid == 'T3':                     # agent10 i52.gen / i52.base themselves (ws3r ws5r ws10r)
            P, B = i52.gen(d), i52.base(d)
        else:
            i, kk, r, v, l = Y.ex_rows(d, lines, rule='turn')
            m = X.beyond(d, i, kk); P, B = (i[m], kk[m]), (i, kk)
        got[k] = norm(d, P); got['b' + k] = norm(d, B)
    dump(cid, got)


UNIONS = {'C54': ['C1', 'C16', 'C41c'], 'C55': ['C1', 'C41c'], 'NEW1r2': ['C52', 'C41c'],
          'C78': ['C1', 'C16', 'C41c', 'T3'], 'C79': ['C65', 'T4'], 'C80': ['C1', 'C16', 'C41c', 'T5'],
          'C81': ['C56', 'T1'], 'C82': ['C12', 'T3q'], 'C89': ['C12', 'T1'], 'C13T3b': ['C13', 'T3b'],
          'C80a': ['C1', 'C16', 'C41c', 'A01T5'], 'C81a': ['C56', 'A01T1'], 'C82a': ['C12', 'A01T3q']}


def unions():
    for cid, mem in UNIONS.items():
        G = [json.load(_open(os.path.join(OUT, c + '.json'))) for c in mem]
        got = {}
        for k in ('1min', '3min'):
            for pre in ('', 'b'):
                seen = set()
                for g in G:
                    seen |= set((t, kd) for t, kd, _ in g[pre + k])
                got[pre + k] = sorted([t, kd, None] for t, kd in seen)
        dump(cid, got)


if __name__ == '__main__':
    a = sys.argv[1]
    {'C1': c1, 'C16': c16, 'C41c': c41c, 'C47': c47, 'C48c': c48c, 'C12': c12, 'unions': unions,
     'C52': lambda: c52_c65('C52'), 'C65': lambda: c52_c65('C65'),
     'T3': lambda: turn('T3', None), 'T4': lambda: turn('T4', L4),
     'T5': lambda: turn('T5', L5), 'T1': lambda: turn('T1', ('ws3r',)),
     'T3q': lambda: turn('T3q', ('ws3r', 'ws15r', 'ws30r')), 'T3b': lambda: turn('T3b', ('ws3r', 'ws30r')), 'C13': c13,
     'A01T5': lambda: a01turn('A01T5', L5), 'A01T1': lambda: a01turn('A01T1', ('ws3r',)),
     'A01T3q': lambda: a01turn('A01T3q', ('ws3r', 'ws15r', 'ws30r'))}[a]()
