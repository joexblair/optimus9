"""chat round 4 (agent02): cut test of the turn-rule fence parts (agent10 h10y.ex_rows rule='turn', h10x.beyond).
For 20 cut rows c per table (evenly spaced in the window), build the part on the table cut after row c and compare its
calls with the full-table calls at rows <= c. yes_if: 0 changed calls at every cut, every part, both tables.
run: python3 -B cut4.py > logs_cut4.txt  (imports agent10's code read-only; open() guarded to agent02/)"""
import builtins, io, os, sys
ME = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent02/'
_open = builtins.open


def _guard(file, mode='r', *a, **kw):
    if isinstance(file, (str, bytes, os.PathLike)) and any(c in mode for c in 'wax+'):
        p = os.path.abspath(os.fsdecode(file))
        if not p.startswith(ME):
            raise PermissionError('agent02 guard: refused write to ' + p)
    return _open(file, mode, *a, **kw)


builtins.open = _guard; io.open = _guard; sys.dont_write_bytecode = True
os.chdir(ME + 'chat4')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent10')
sys.path.insert(1, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents')
so = sys.stdout; sys.stdout = io.StringIO()
import numpy as np  # noqa: E402
import h10 as H, h10x as X, h10y as Y  # noqa: E401,E402
sys.stdout = so
PARTS = {'T5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'), 'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r'),
         'T3': ('ws3r',), 'T3_15_30': ('ws3r', 'ws15r', 'ws30r'), 'T52': X.FAST}
LN = ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r', 'ws60r')


def calls(d, lines):
    i, k, r, v, l = Y.ex_rows(d, lines, rule='turn')
    m = X.beyond(d, i, k)
    return set(zip(i[m].tolist(), k[m].tolist()))


print('| table | part | cuts | calls compared (sum over cuts) | changed calls |')
print('|---|---|---|---|---|')
for k in ('1min', '3min'):
    d = H.load(k)
    w0 = int(np.flatnonzero(d['in_window'])[0]); n = len(d['ws60r'])
    cuts = np.linspace(w0 + 50, n - 2, 20).astype(int)
    for name, lines in PARTS.items():
        full = calls(d, lines)
        tot = bad = 0
        for c in cuts:
            d2 = {'k': k, 'lb': d['lb'], 'step': d['step']}
            for ln in LN:
                d2[ln] = d[ln][:c + 1]
            got = calls(d2, lines)
            ref = {x for x in full if x[0] <= c}
            tot += len(ref); bad += len(got ^ ref)
        print('| %s | %s | %d | %d | %d |' % (k, name, len(cuts), tot, bad))
