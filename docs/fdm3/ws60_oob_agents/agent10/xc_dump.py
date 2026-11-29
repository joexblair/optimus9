"""round 1 cross-check, step 1: dump every candidate's predictions, from its author's own code, to agent10/xc/<CID>.json.

python3 -B xc_dump.py C1        (one candidate per process, so the agents' same-named helper modules never mix)

- It runs the author's own prediction function on the author's own loaded table (both tables).
- It never runs an author's ledger writer: the run-like function the script calls (h2.run, helper.run, h8.do,
  common.go) is replaced by one that only hands back the prediction function.
- A write guard blocks every file write outside agent10/ and the scratchpad (the house rule: read only, write only in
  my own folder).
- Output per table: rows (the row index where each prediction is KNOWN), kinds ('over77' / 'under23'), ends (agent06's
  window end row when the author's prediction carries one, else null), and the table's first ts_ms + length so the
  scorer can check the rows line up with data.py's load.
"""
import builtins
import io
import json
import os
import runpy
import sys

ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
MY = ROOT + '/agent10'
SCR = '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad'
sys.dont_write_bytecode = True

_open = builtins.open


def _ok_path(p):
    p = os.path.abspath(str(p))
    return p.startswith(MY + '/') or p.startswith(SCR + '/') or p == '/dev/null'


def guarded(file, mode='r', *a, **k):
    if isinstance(file, (str, bytes, os.PathLike)) and any(c in mode for c in 'wax+') and not _ok_path(file):
        raise PermissionError('xc guard: write blocked: %s' % file)
    return _open(file, mode, *a, **k)


builtins.open = guarded
io.open = guarded
_rm = os.remove


def _guard_rm(p, *a, **k):
    if not _ok_path(p):
        raise PermissionError('xc guard: remove blocked: %s' % p)
    return _rm(p, *a, **k)


os.remove = _guard_rm
os.unlink = _guard_rm


class Capture(Exception):
    def __init__(self, fn):
        self.fn = fn


SPEC = {
    'C1': ('agent01', 'a01', 'idea95.py'), 'C2': ('agent01', 'a01', 'idea54.py'), 'C3': ('agent01', 'a01', 'idea99.py'),
    'C4': ('agent01', 'a01', 'idea39.py'), 'C5': ('agent01', 'a01', 'idea96.py'),
    'C6': ('agent02', 'a02', ('ideas4', 97)), 'C7': ('agent02', 'a02', ('ideas4', 98)),
    'C8': ('agent02', 'a02', ('ideas3', 61)), 'C9': ('agent02', 'a02', ('ideas3', 65)),
    'C10': ('agent02', 'a02', ('ideas4', 100)),
    'C11': ('agent03', 'a03', ('ideas2', 48)), 'C12': ('agent03', 'a03', ('ideas4', 99)),
    'C13': ('agent03', 'a03', ('ideas4', 90)), 'C14': ('agent03', 'a03', ('ideas4', 89)),
    'C15': ('agent03', 'a03', ('ideas4', 83)),
    'C16': ('agent04', 'a04', ('ideas2', 'i33')), 'C17': ('agent04', 'a04', ('ideas2', 'i37')),
    'C18': ('agent04', 'a04', ('ideas3', 'i75')), 'C19': ('agent04', 'a04', ('ideas3', 'i73')),
    'C20': ('agent04', 'a04', ('ideas3', 'i72')),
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
    'C41': ('agent09', 'a09', 'idea100.py'), 'C42': ('agent09', 'a09', 'idea68.py'),
    'C43': ('agent09', 'a09', 'idea85.py'), 'C44': ('agent09', 'a09', 'idea47.py'),
    'C45': ('agent09', 'a09', 'idea49.py'),
    'C46': ('agent10', 'a10', 'i48'), 'C47': ('agent10', 'a10', 'i58'), 'C48': ('agent10', 'a10', 'i95'),
    'C49': ('agent10', 'a10', 'i29'), 'C50': ('agent10', 'a10', 'i65'),
}


def kind_name(k):
    if k in ('over77', 'under23'):
        return k
    if k in (1, 'trough', 'T'):
        return 'over77'
    if k in (-1, 'peak', 'P'):
        return 'under23'
    raise ValueError('unknown kind %r' % (k,))


def capture_script(path, patch):
    """run the author's script as __main__ with its run-like function patched to raise Capture(pred_fn)."""
    patch()
    old = sys.argv
    sys.argv = [path]
    so = sys.stdout
    sys.stdout = io.StringIO()
    try:
        runpy.run_path(path, run_name='__main__')
    except Capture as c:
        return c.fn
    finally:
        sys.stdout = so
        sys.argv = old
    raise RuntimeError('the script did not reach its run function: %s' % path)


def dump(cid):
    ag, how, arg = SPEC[cid]
    folder = ROOT + '/' + ag
    sys.path.insert(0, folder)
    sys.path.insert(1, ROOT)
    os.chdir(MY)                     # cwd = my own folder, so a log handler that writes to ./logs writes here
    out = {}
    if how == 'a01':
        import h2

        def p():
            def run(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, *a, **k):
                raise Capture(pred_fn)
            h2.run = run
        fn = capture_script(folder + '/' + arg, p)
        get = lambda k: (h2.load(k), fn(h2.load(k)))
    elif how == 'a02':
        import h2
        mod = __import__(arg[0])
        mk = mod.IDEAS[arg[1]]()['make']
        get = lambda k: (h2.load(k), mk(h2.load(k))[0])
    elif how == 'a03':
        import h3
        mod = __import__(arg[0])
        meta, fn = mod.IDEAS[arg[1]]
        get = lambda k: (h3.get(k), fn(h3.get(k))[0])
    elif how == 'a04':
        import a04lib as A
        mod = __import__(arg[0])
        spec = getattr(mod, arg[1])()

        def get(k):
            d, ev = A.load2(k)
            return d, spec['make'](d, k)[0]
    elif how == 'a05':
        import h5n
        mod = __import__(arg[0])
        I = mod.IDEAS[arg[1]]
        get = lambda k: (h5n.load(k), I['preds'](h5n.load(k)))
    elif how == 'a06':
        import h6b
        mod = __import__(arg[0])
        meta, f, yes = mod.I[arg[1]]()
        get = lambda k: (h6b.load(k), f(h6b.load(k))[0])
    elif how == 'a07':
        import helper

        def p():
            def run(n, idea, lines, extremum_rule, condition, yes_if, script, pred_fn, *a, **k):
                raise Capture(pred_fn)
            helper.run = run
        fn = capture_script(folder + '/' + arg, p)
        get = lambda k: (helper.get(k)[0], fn(k))
    elif how == 'a08':
        import h8

        def p():
            def do(N, idea, lines_, rule, cond, yes_if, fn_pred, *a, **k):
                raise Capture(fn_pred)
            h8.do = do
        fn = capture_script(folder + '/' + arg, p)
        get = lambda k: (h8.get(k)['d'], fn(k))
    elif how == 'a09':
        import common
        import h9

        def p():
            def go(entry, fn_preds, *a, **k):
                raise Capture(fn_preds)
            common.go = go
        fn = capture_script(folder + '/' + arg, p)
        get = lambda k: (h9.load(k), fn(h9.load(k)))
    elif how == 'a10':
        import h10
        mod = __import__(arg)
        get = lambda k: (h10.load(k), list(zip(*mod.gen(h10.load(k)))))
    else:
        raise ValueError(how)
    for k in ('1min', '3min'):
        so = sys.stdout
        sys.stdout = io.StringIO()
        try:
            d, P = get(k)
        finally:
            sys.stdout = so
        rows, kinds, ends = [], [], []
        for x in P:
            rows.append(int(x[0]))
            kinds.append(kind_name(x[1] if not hasattr(x[1], 'item') else x[1].item()))
            ends.append(None if len(x) < 3 or x[2] is None else int(x[2]))
        out[k] = {'rows': rows, 'kinds': kinds, 'ends': ends if any(e is not None for e in ends) else None,
                  'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms']))}
    os.makedirs(MY + '/xc', exist_ok=True)
    with open(MY + '/xc/%s.json' % cid, 'w') as f:
        json.dump(out, f)
    print(cid, ag, arg, ' '.join('%s %d preds' % (k, len(out[k]['rows'])) for k in out))


if __name__ == '__main__':
    dump(sys.argv[1])
