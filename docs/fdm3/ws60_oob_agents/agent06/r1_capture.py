"""Chat round 1: capture each candidate's predictions from its AUTHOR'S OWN CODE, without running the author's runner.

The author's runner (h2.run, h3.run, helper.run, h8.do, C.go, X.go ...) is replaced by a stub that only keeps the
prediction function, so nothing is written in another agent's folder (no ledger, no pending file; bytecode off).
Output: agent06/r1/preds_<agent>.json = {cid: {'1min': [[ts_utc, kind], ...], '3min': [...]}}
Run: python3 r1_capture.py agent01   (one agent per process: the agents share module names such as h2 / h3)
"""
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent06/r1'
TABLES = ('1min', '3min')


class Cap(Exception):
    pass


def norm(kind):
    if kind in ('over77', 'under23'):
        return kind
    return {1: 'over77', -1: 'under23'}[int(kind)]


def to_ts(d, preds):
    return sorted({(str(d['ts_utc'][int(p[0])]), norm(p[1])) for p in preds})


def exec_capture(path, holder, name='capt'):
    src = open(path).read()
    g = {'__name__': name, '__file__': path}
    try:
        exec(compile(src, path, 'exec'), g)
    except Cap:
        pass
    assert 'pred' in holder, path
    return holder.pop('pred')


def main(agent):
    A = ROOT + '/' + agent
    sys.path.insert(0, A)
    sys.path.insert(1, ROOT)
    os.chdir(A)
    res = {}
    if agent == 'agent01':
        import h2
        import h3
        cap = {}

        def fake(n, idea, lines, ext, cond, yes_if, script, pred_fn, base_fn, *a, **k):
            cap['pred'] = pred_fn
            raise Cap
        h2.run = fake
        h2.diag = lambda *a, **k: None
        h3.by_kind = lambda *a, **k: None
        for cid, f in (('C1', 'idea95.py'), ('C2', 'idea54.py'), ('C3', 'idea99.py'), ('C4', 'idea39.py'),
                       ('C5', 'idea96.py')):
            pf = exec_capture(A + '/' + f, cap)
            res[cid] = {k: to_ts(h2.load(k), pf(h2.load(k))) for k in TABLES}
    elif agent == 'agent02':
        import h2
        import ideas3
        import ideas4
        for cid, mk in (('C6', lambda: ideas4.IDEAS[97]()['make']), ('C7', lambda: ideas4.IDEAS[98]()['make']),
                        ('C8', lambda: ideas3.IDEAS[61]()['make']), ('C9', lambda: ideas3.IDEAS[65]()['make']),
                        ('C10', lambda: ideas4.IDEAS[100]()['make'])):
            m = mk()
            res[cid] = {k: to_ts(h2.load(k), m(h2.load(k))[0]) for k in TABLES}
    elif agent == 'agent03':
        import h3
        import ideas2
        import ideas4
        for cid, mod, n in (('C11', ideas2, 48), ('C12', ideas4, 99), ('C13', ideas4, 90), ('C14', ideas4, 89),
                            ('C15', ideas4, 83)):
            meta, build = mod.IDEAS[n]
            assert meta.get('ok', 'next') == 'next', (cid, meta.get('ok'))
            res[cid] = {k: to_ts(h3.get(k), build(h3.get(k))[0]) for k in TABLES}
    elif agent == 'agent04':
        import a04lib as AL
        import ideas2 as I2
        import ideas3 as I3
        for cid, fn in (('C16', I2.i33), ('C17', I2.i37), ('C18', I3.i75), ('C19', I3.i73), ('C20', I3.i72)):
            mk = fn()['make']
            res[cid] = {}
            for k in TABLES:
                d = AL.load2(k)[0]
                res[cid][k] = to_ts(d, [(p[0], p[1]) for p in mk(d, k)[0]])
    elif agent == 'agent05':
        import h5n
        import ideas3
        import ideas4
        for cid, mod, n in (('C21', ideas4, 99), ('C22', ideas4, 84), ('C23', ideas4, 96), ('C24', ideas3, 73),
                            ('C25', ideas3, 74)):
            fn = mod.IDEAS[n]['preds']
            res[cid] = {k: to_ts(h5n.load(k), fn(h5n.load(k))) for k in TABLES}
    elif agent == 'agent07':
        import helper as H
        import cond3
        cap = {}

        def fake(n, idea, lines, ext, cond, yes_if, script, pred_fn, base_fn, yes_fn):
            cap['pred'] = pred_fn
            raise Cap
        H.run = fake
        cond3.show = lambda *a, **k: None
        for cid, f in (('C31', 'i90.py'), ('C32', 'i95.py'), ('C33', 'i93.py'), ('C34', 'i55.py'), ('C35', 'i46.py')):
            pf = exec_capture(A + '/' + f, cap)
            res[cid] = {k: to_ts(H.get(k)[0], pf(k)) for k in TABLES}
    elif agent == 'agent08':
        import h8
        cap = {}

        def fake(N, idea, lines_, rule, cond, yes_if, fn_pred, fn_base, judge, script):
            cap['pred'] = fn_pred
            raise Cap
        h8.do = fake
        for cid, f in (('C36', 'i48.py'), ('C37', 'i46.py'), ('C38', 'i23.py'), ('C39', 'i50.py'), ('C40', 'i78.py')):
            pf = exec_capture(A + '/' + f, cap, name='__main__')
            res[cid] = {k: to_ts(h8.get(k)['d'], pf(k)) for k in TABLES}
    elif agent == 'agent09':
        import common as C
        import h9
        cap = {}

        def fake(entry, fn_preds, fn_base, yes_fn=None):
            cap['pred'] = fn_preds
            raise Cap
        C.go = fake
        for cid, f in (('C41', 'idea100.py'), ('C42', 'idea68.py'), ('C43', 'idea85.py'), ('C44', 'idea47.py'),
                       ('C45', 'idea49.py')):
            pf = exec_capture(A + '/' + f, cap, name='__main__')
            res[cid] = {k: to_ts(h9.load(k), pf(h9.load(k))) for k in TABLES}
    elif agent == 'agent10':
        import h10
        import importlib
        for cid, m in (('C46', 'i48'), ('C47', 'i58'), ('C48', 'i95'), ('C49', 'i29'), ('C50', 'i65')):
            mod = importlib.import_module(m)
            res[cid] = {}
            for k in TABLES:
                d = h10.load(k)
                pi, pk = mod.gen(d)
                res[cid][k] = to_ts(d, zip(pi, pk))
    elif agent == 'agent06':
        import h6
        import ideas2
        import ideas3
        import ideas4
        res = mine(h6, ideas2, ideas3, ideas4)
    os.makedirs(OUT, exist_ok=True)
    json.dump(res, open(OUT + '/preds_%s.json' % agent, 'w'))
    for cid in res:
        print(agent, cid, ' '.join('%s %d' % (k, len(res[cid][k])) for k in TABLES))


def mine(h6, i2, i3, i4):
    import h6b
    res = {}
    for cid, mod, n in (('C26', i2, 26), ('C27', i3, 70), ('C28', i4, 84), ('C29', i2, 34), ('C30', i2, 31)):
        f = mod.I[n]()[1]
        res[cid] = {k: to_ts(h6b.load(k), f(h6b.load(k))[0]) for k in TABLES}
    return res


if __name__ == '__main__':
    main(sys.argv[1])
