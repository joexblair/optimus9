"""round 1 (agent05): pull a candidate's predictions (row, kind) from its AUTHOR's own builder, both tables.

python3 r1_extract.py <cid>   -> prints '@@JSON@@' + {'1min': {'ts0', 'n', 'P': [[row, kind], ...]}, '3min': {...}}

ROOT (env A05_ROOT) is the agents' tree to import from. The default is my scratch COPY of the tree, so nothing an author's
code writes (ledgers, pending files, caches) can land in another agent's folder. Bytecode writing is off. No author
ledger function is called: for agents whose idea scripts call their run function at import (01, 07, 08, 09), that run
function is replaced by one that captures the prediction builder and stops the script.
"""
import json
import os
import runpy
import sys

sys.dont_write_bytecode = True
ROOT = os.environ.get('A05_ROOT',
                      '/tmp/claude-1000/-home-joe-thecodes/639244ab-b0b1-46e4-b79b-e9ff6085ef3c/scratchpad/a05/tree')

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


class Got(Exception):
    def __init__(self, fn):
        self.fn = fn


def norm(k):
    if isinstance(k, str):
        return {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}[k]
    return 'over77' if int(k) == 1 else 'under23'


def capture(script, mod, attr, pos):
    """replace mod.attr by a function that raises Got(args[pos]); run the script; return the captured builder."""
    def stop(*a, **k):
        raise Got(a[pos])
    setattr(mod, attr, stop)
    sys.argv = [script]
    try:
        runpy.run_path(script, run_name='__main__')
    except Got as g:
        return g.fn
    raise RuntimeError('builder not captured for %s' % script)


def get(cid):
    folder, kind, arg = SPEC[cid]
    here = os.path.join(ROOT, folder)
    os.chdir(here)
    sys.path.insert(0, here)
    sys.path.insert(1, ROOT)
    import importlib
    out = {}
    fn = None
    if kind == 'a01':
        import h2
        fn = capture(arg, h2, 'run', 7)
    elif kind == 'a07':
        import helper as H
        fn = capture(arg, H, 'run', 7)
    elif kind == 'a08':
        import h8
        fn = capture(arg, h8, 'do', 6)
    elif kind == 'a09':
        import common as C
        fn = capture(arg, C, 'go', 1)
    for k in ('1min', '3min'):
        if kind == 'a01':
            import h2
            d = h2.load(k)
            P = fn(d)
        elif kind == 'a02':
            import h2
            mod = importlib.import_module(arg[0])
            d = h2.load(k)
            P = mod.IDEAS[arg[1]]()['make'](d)[0]
        elif kind == 'a03':
            import h3
            mod = importlib.import_module(arg[0])
            d = h3.get(k)
            P = mod.IDEAS[arg[1]][1](d)[0]
        elif kind == 'a04':
            import a04lib as A
            mod = importlib.import_module(arg[0])
            d, _ = A.load2(k)
            P = getattr(mod, 'i%d' % arg[1])()['make'](d, k)[0]
        elif kind == 'a05':
            import h5n
            mod = importlib.import_module(arg[0])
            d = h5n.load(k)
            P = mod.IDEAS[arg[1]]['preds'](d)
        elif kind == 'a06':
            import h6b
            mod = importlib.import_module(arg[0])
            meta, f, yes = mod.I[arg[1]]()
            d = h6b.load(k)
            P = f(d)[0]
        elif kind == 'a07':
            import helper as H
            d, _ = H.get(k)
            P = fn(k)
        elif kind == 'a08':
            import h8
            d = h8.get(k)['d']
            P = fn(k)
        elif kind == 'a09':
            import h9
            d = h9.load(k)
            P = fn(d)
        elif kind == 'a10':
            import h10
            mod = importlib.import_module(arg)
            d = h10.load(k)
            pi, pk = mod.gen(d)
            P = list(zip(pi, pk))
        P = [(int(p[0]), norm(p[1])) for p in P]
        out[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': sorted(set(P))}
    return out


if __name__ == '__main__':
    cid = sys.argv[1]
    import io
    o = sys.stdout
    sys.stdout = io.StringIO()
    try:
        r = get(cid)
    finally:
        sys.stdout = o
    print('@@JSON@@' + json.dumps(r))
