"""round 1: dump one candidate's predictions, made by its AUTHOR's own code, to agent07/r1/preds/<CID>.json.
Run: python3 dump.py CID   (one subprocess per candidate: every author folder has its own h.py / ideas4.py ...)
Nothing is written outside agent07/r1/: the ledger writers are replaced by a capture before the author script runs,
and bytecode writing is off (sys.dont_write_bytecode). Each prediction is stored as [ts_utc of the known row, kind]
(plus the author's horizon row's ts_utc when the author gives one), so the rows map onto D.load whatever the loader."""
import contextlib
import io
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
OUT = ROOT + '/agent07/r1/preds'

#  id: (agent, how, module or script, n)
C = {
    'C1': ('agent01', 'a01', 'idea95.py', None), 'C2': ('agent01', 'a01', 'idea54.py', None),
    'C3': ('agent01', 'a01', 'idea99.py', None), 'C4': ('agent01', 'a01', 'idea39.py', None),
    'C5': ('agent01', 'a01', 'idea96.py', None),
    'C6': ('agent02', 'a02', 'ideas4', 97), 'C7': ('agent02', 'a02', 'ideas4', 98), 'C8': ('agent02', 'a02', 'ideas3', 61),
    'C9': ('agent02', 'a02', 'ideas3', 65), 'C10': ('agent02', 'a02', 'ideas4', 100),
    'C11': ('agent03', 'a03', 'ideas2', 48), 'C12': ('agent03', 'a03', 'ideas4', 99), 'C13': ('agent03', 'a03', 'ideas4', 90),
    'C14': ('agent03', 'a03', 'ideas4', 89), 'C15': ('agent03', 'a03', 'ideas4', 83),
    'C16': ('agent04', 'a04', 'ideas2', 33), 'C17': ('agent04', 'a04', 'ideas2', 37), 'C18': ('agent04', 'a04', 'ideas3', 75),
    'C19': ('agent04', 'a04', 'ideas3', 73), 'C20': ('agent04', 'a04', 'ideas3', 72),
    'C21': ('agent05', 'a05', 'ideas4', 99), 'C22': ('agent05', 'a05', 'ideas4', 84), 'C23': ('agent05', 'a05', 'ideas4', 96),
    'C24': ('agent05', 'a05', 'ideas3', 73), 'C25': ('agent05', 'a05', 'ideas3', 74),
    'C26': ('agent06', 'a06', 'ideas2', 26), 'C27': ('agent06', 'a06', 'ideas3', 70), 'C28': ('agent06', 'a06', 'ideas4', 84),
    'C29': ('agent06', 'a06', 'ideas2', 34), 'C30': ('agent06', 'a06', 'ideas2', 31),
    'C31': ('agent07', 'a07', 'i90.py', None), 'C32': ('agent07', 'a07', 'i95.py', None), 'C33': ('agent07', 'a07', 'i93.py', None),
    'C34': ('agent07', 'a07', 'i55.py', None), 'C35': ('agent07', 'a07', 'i46.py', None),
    'C36': ('agent08', 'a08', 'i48.py', None), 'C37': ('agent08', 'a08', 'i46.py', None), 'C38': ('agent08', 'a08', 'i23.py', None),
    'C39': ('agent08', 'a08', 'i50.py', None), 'C40': ('agent08', 'a08', 'i78.py', None),
    'C41': ('agent09', 'a09', 'idea100.py', None), 'C42': ('agent09', 'a09', 'idea68.py', None),
    'C43': ('agent09', 'a09', 'idea85.py', None), 'C44': ('agent09', 'a09', 'idea47.py', None),
    'C45': ('agent09', 'a09', 'idea49.py', None),
    'C46': ('agent10', 'a10', 'i48', None), 'C47': ('agent10', 'a10', 'i58', None), 'C48': ('agent10', 'a10', 'i95', None),
    'C49': ('agent10', 'a10', 'i29', None), 'C50': ('agent10', 'a10', 'i65', None),
}


class Got(Exception):
    pass


def capture(pos, kw):
    box = {}

    def f(*a, **k):
        box['fn'] = k[kw] if kw in k else a[pos]
        raise Got()
    return f, box


def run_script(path, patch):
    """exec an author script as __main__ with its writer patched to capture the prediction function."""
    ns = {'__name__': '__main__', '__file__': path}
    try:
        exec(compile(open(path).read(), path, 'exec'), ns)
    except Got:
        pass


def main(cid):
    ag, how, mod, n = C[cid]
    here = os.path.join(ROOT, ag)
    sys.path.insert(0, here); sys.path.insert(1, ROOT)
    os.chdir(here)
    fn = None
    if how == 'a01':
        import h, h2, h3
        f, box = capture(7, 'pred_fn'); h2.run = f; h.run = f
        run_script(os.path.join(here, mod), None)
        P = box['fn']
        fn = lambda k: (h2.load(k), P(h2.load(k)))
    elif how == 'a02':
        import h2, importlib
        M = importlib.import_module(mod)
        make = M.IDEAS[n]()['make']
        fn = lambda k: (h2.load(k), make(h2.load(k))[0])
    elif how == 'a03':
        import h3 as H, importlib
        M = importlib.import_module(mod)
        meta, build = M.IDEAS[n]
        fn = lambda k: (H.get(k), build(H.get(k))[0])
    elif how == 'a04':
        import a04lib as A, importlib
        M = importlib.import_module(mod)
        spec = getattr(M, 'i%d' % n)()
        fn = lambda k: (A.load2(k)[0], spec['make'](A.load2(k)[0], k)[0])
    elif how == 'a05':
        import h5n, importlib
        M = importlib.import_module(mod)
        fn = lambda k: (h5n.load(k), M.IDEAS[n]['preds'](h5n.load(k)))
    elif how == 'a06':
        import h6b, importlib
        M = importlib.import_module(mod)
        meta, f, yes = M.I[n]()
        fn = lambda k: (h6b.load(k), f(h6b.load(k))[0])
    elif how == 'a07':
        os.environ['AG7_PROBE'] = '1'
        import helper as H7
        run_script(os.path.join(here, mod), None)
        fn = lambda k: (H7.get(k)[0], H7.LAST[k])
    elif how == 'a08':
        import h8
        f, box = capture(6, 'fn_pred'); h8.do = f
        run_script(os.path.join(here, mod), None)
        P = box['fn']
        fn = lambda k: (h8.get(k)['d'], P(k))
    elif how == 'a09':
        import common, h9
        f, box = capture(1, 'fn_preds'); common.go = f
        run_script(os.path.join(here, mod), None)
        P = box['fn']
        fn = lambda k: (h9.load(k), P(h9.load(k)))
    elif how == 'a10':
        import h10, importlib
        M = importlib.import_module(mod)
        fn = lambda k: (h10.load(k), list(zip(*M.gen(h10.load(k)))))
    out = {}
    for k in ('1min', '3min'):
        d, PP = fn(k)
        ts = d['ts_utc']
        rows = []
        for p in PP:
            r = int(p[0]); kind = p[1]
            if not isinstance(kind, str):
                kind = {1: 'over77', -1: 'under23'}[int(kind)] if how in ('a06', 'a10') else (_ for _ in ()).throw(SystemExit('kind %r' % (kind,)))
            if kind not in ('over77', 'under23'):
                raise SystemExit('kind %r' % (kind,))
            hz = None
            if len(p) > 2 and p[2] is not None:
                try:
                    hz = str(ts[int(p[2])])
                except Exception:
                    hz = None
            rows.append([str(ts[r]), str(kind)] + ([hz] if hz else []))
        out[k] = rows
    json.dump(out, open(os.path.join(OUT, cid + '.json'), 'w'))
    return {k: len(v) for k, v in out.items()}


if __name__ == '__main__':
    cid = sys.argv[1]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        r = main(cid)
    print(cid, r)
