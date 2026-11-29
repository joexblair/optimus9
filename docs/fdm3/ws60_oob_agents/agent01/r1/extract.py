"""round 1: pull a candidate's predictions (row, kind) from its AUTHOR's own code, both tables, read only.

python3 extract.py <cid>  -> prints one JSON line after the marker '@@JSON@@':
  {'1min': {'ts0': first ts_ms, 'n': rows, 'P': [[row, 'over77'|'under23'], ...]}, '3min': {...}}
Run in a subprocess per candidate (module names clash across agents). Bytecode writing is off so nothing is written in
another agent's folder; no author run / ledger function is called, only the prediction builders.
"""
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'

# cid -> (agent folder, getter kind, arg)
SPEC = {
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
    'C23': ('agent05', 'a05', ('ideas4', 96)),
    'C46': ('agent10', 'a10', 'i48'), 'C47': ('agent10', 'a10', 'i58'), 'C48': ('agent10', 'a10', 'i95'),
    'C49': ('agent10', 'a10', 'i29'), 'C50': ('agent10', 'a10', 'i65'),
}


def norm(k):
    if isinstance(k, str):
        return {'over77': 'over77', 'under23': 'under23', 'trough': 'over77', 'peak': 'under23'}[k]
    return 'over77' if int(k) == 1 else 'under23'


def get(cid):
    folder, kind, arg = SPEC[cid]
    here = os.path.join(ROOT, folder)
    os.chdir(here)
    sys.path.insert(0, here)
    sys.path.insert(1, ROOT)
    out = {}
    for k in ('1min', '3min'):
        if kind == 'a02':
            import importlib
            import h2
            mod = importlib.import_module(arg[0])
            d = h2.load(k)
            P = mod.IDEAS[arg[1]]()['make'](d)[0]
            P = [(int(p[0]), norm(p[1])) for p in P]
        elif kind == 'a03':
            import importlib
            import h3
            mod = importlib.import_module(arg[0])
            d = h3.get(k)
            P = mod.IDEAS[arg[1]][1](d)[0]
            P = [(int(p[0]), norm(p[1])) for p in P]
        elif kind == 'a04':
            import importlib
            import a04lib as A
            mod = importlib.import_module(arg[0])
            d, ev = A.load2(k)
            P = getattr(mod, 'i%d' % arg[1])()['make'](d, k)[0]
            P = [(int(p[0]), norm(p[1])) for p in P]
        elif kind == 'a05':
            import importlib
            import h5n
            mod = importlib.import_module(arg[0])
            d = h5n.load(k)
            P = mod.IDEAS[arg[1]]['preds'](d)
            P = [(int(p[0]), norm(p[1])) for p in P]
        elif kind == 'a10':
            import importlib
            import h10
            mod = importlib.import_module(arg)
            d = h10.load(k)
            pi, pk = mod.gen(d)
            P = [(int(a), norm(b)) for a, b in zip(pi, pk)]
        out[k] = {'ts0': int(d['ts_ms'][0]), 'n': int(len(d['ts_ms'])), 'P': sorted(set(P))}
    return out


if __name__ == '__main__':
    r = get(sys.argv[1])
    print('@@JSON@@' + json.dumps(r))
