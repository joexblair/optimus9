"""round 2, causal check (an invariant, not a rule text): run a candidate's AUTHOR builder on the table cut at row c
(every row after c removed), and compare its predictions at rows <= c with the full run's predictions at rows <= c.
A prediction at row T may use only rows at or before T (house rule 2), so the two lists must be identical at every cut.

How the cut is applied (in one subprocess per builder; between cuts every module loaded from the agents' folders is
dropped from sys.modules, so no author cache survives a cut):
  - data.load(k) returns the cut table (data._CACHE is replaced);
  - numpy.load of any agent's cache_1min.npz / cache_3min.npz returns the same cut table (the agents' loaders read
    those caches), so every author reads the same rows; the full run reads the uncut DB table the same way, and its
    predictions are checked against the r1 / r2 dumps (control row);
  - agent04's a04lib pickle goes to agent07/r2/tmp/<cut>/.
Cuts: CUTS below, the same timestamps on both tables (the last row at or before each).
Read only (DB read through data.py); writes agent07/r2/causal/<builder>.json.  python3 causal_cut.py BUILDER ..."""
import json, os, subprocess, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = ROOT + '/agent07/r2'
CUTS = ['2026-09-28 05:37:00', '2026-09-28 19:13:00', '2026-09-29 06:41:00', '2026-09-29 13:19:00',
        '2026-09-29 23:58:00', '2026-09-30 11:23:00', '2026-09-30 20:47:00', '2026-10-01 03:07:00',
        '2026-10-01 17:49:00', '2026-10-02 06:11:00', '2026-10-02 13:31:00', '2026-10-03 07:17:00',
        '2026-10-03 19:29:00', '2026-10-04 12:43:00', '2026-10-04 20:05:00']
A01 = "sys.path.insert(0, ROOT + '/agent01/r1'); sys.path.insert(0, ROOT + '/agent01')\n"
B = {
    'C1': A01 + "import h2, score as A1S\nF = lambda k: (h2.load(k), A1S.MINE['C1'](h2.load(k)))",
    'A01NEW1': A01 + "import h2, new\nF = lambda k: (h2.load(k), new.NEW['NEW1'](h2.load(k)))",
    'A01NEW2': A01 + "import h2, new\nF = lambda k: (h2.load(k), new.NEW['NEW2'](h2.load(k)))",
    'C16': "sys.path.insert(0, ROOT + '/agent04')\nimport a04lib as A, ideas2 as I2\nA.SCR = TMP + '/'\n"
           "mk = I2.i33()['make']\nF = lambda k: (A.load2(k)[0], mk(A.load2(k)[0], k)[0])",
    'C41': "sys.path.insert(0, ROOT + '/agent04/chat1')\nimport c41_causal as CC\n"
           "F = lambda k: (CC.h9.load(k), CC.f_w(CC.h9.load(k)))",
    'C41c': "sys.path.insert(0, ROOT + '/agent04/chat1')\nimport c41_causal as CC\n"
            "F = lambda k: (CC.h9.load(k), CC.f_c(CC.h9.load(k)))",
    'C11': "sys.path.insert(0, ROOT + '/agent03')\nimport h3 as H, ideas2\nmeta, build = ideas2.IDEAS[48]\n"
           "F = lambda k: (H.get(k), [(int(x[0]), x[1]) for x in build(H.get(k))[0]])",
    'A03NEW1': "sys.path.insert(0, ROOT + '/agent03')\nimport h3 as H, ideas2, chat1_seam as Q\nmeta, build = ideas2.IDEAS[48]\n"
               "def F(k):\n    d = H.get(k); pr = [(int(x[0]), x[1]) for x in build(d)[0]]\n    return d, Q.filt(d, pr, Q.intent(d))",
    'C12': "sys.path.insert(0, ROOT + '/agent03')\nimport h3 as H, ideas4\nmeta, build = ideas4.IDEAS[99]\n"
           "F = lambda k: (H.get(k), [(int(x[0]), x[1]) for x in build(H.get(k))[0]])",
    'C13': "sys.path.insert(0, ROOT + '/agent03')\nimport h3 as H, ideas4\nmeta, build = ideas4.IDEAS[90]\n"
           "F = lambda k: (H.get(k), [(int(x[0]), x[1]) for x in build(H.get(k))[0]])",
    'C14': "sys.path.insert(0, ROOT + '/agent03')\nimport h3 as H, ideas4\nmeta, build = ideas4.IDEAS[89]\n"
           "F = lambda k: (H.get(k), [(int(x[0]), x[1]) for x in build(H.get(k))[0]])",
    'C46': "sys.path.insert(0, ROOT + '/agent10')\nimport h10, i48 as M\nF = lambda k: (h10.load(k), list(zip(*M.gen(h10.load(k)))))",
    'C47': "sys.path.insert(0, ROOT + '/agent10')\nimport h10, i58 as M\nF = lambda k: (h10.load(k), list(zip(*M.gen(h10.load(k)))))",
    'C48': "sys.path.insert(0, ROOT + '/agent10')\nimport h10, i95 as M\nF = lambda k: (h10.load(k), list(zip(*M.gen(h10.load(k)))))",
    'C48c': "sys.path.insert(0, ROOT + '/agent04/chat1')\nimport c48_causal as CC\n"
            "def F(k):\n    d = CC.H.load(k); i, kk = CC.gen_c(d)\n    return d, list(zip([int(x) for x in i], list(kk)))",
}
RUNNER = r'''
import sys, io, contextlib, json, os, importlib
sys.dont_write_bytecode = True
ROOT, HERE, BODY, CUTS = %r, %r, %r, %r
sys.path.insert(0, ROOT)
import numpy as np
with contextlib.redirect_stdout(io.StringIO()):
    import data as D
    FULL = {k: dict(D.load(k)) for k in ('1min', '3min')}
_orig_np_load = np.load
CUR = {}
class Z(dict):
    @property
    def files(self):
        return list(self.keys())
def fake_load(p, *a, **kw):
    s = str(p)
    for k in ('1min', '3min'):
        if s.endswith('cache_%%s.npz' %% k):
            return Z(CUR[k])
    return _orig_np_load(p, *a, **kw)
np.load = fake_load
def cut_table(k, c):
    d = FULL[k]
    if c is None:
        return dict(d)
    n = int(np.searchsorted(d['ts_utc'], c, side='right'))
    return {x: v[:n] for x, v in d.items()}
def purge():
    for m in list(sys.modules):
        f = getattr(sys.modules[m], '__file__', None) or ''
        if f.startswith(ROOT + '/agent'):
            del sys.modules[m]
base_path = list(sys.path)
res = {}
for c in [None] + CUTS:
    purge(); sys.path[:] = base_path
    for k in ('1min', '3min'):
        CUR[k] = cut_table(k, c)
        D._CACHE[k] = CUR[k]
    TMP = HERE + '/tmp/' + (c or 'full').replace(' ', '_').replace(':', '')
    os.makedirs(TMP, exist_ok=True)
    ns = {'ROOT': ROOT, 'TMP': TMP, 'sys': sys}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(BODY, ns)
        out = {}
        for k in ('1min', '3min'):
            d, P = ns['F'](k)
            ts = d['ts_utc']
            rows = []
            for p in P:
                kd = p[1]
                if not isinstance(kd, str):
                    kd = {1: 'over77', -1: 'under23'}[int(kd)]
                rows.append([str(ts[int(p[0])]), kd])
            out[k] = sorted(set(map(tuple, rows)))
    res[c or 'full'] = out
print('@@JSON@@' + json.dumps(res))
'''


def run(b):
    os.makedirs(HERE + '/causal', exist_ok=True)
    code = RUNNER % (ROOT, HERE, B[b], CUTS)
    r = subprocess.run([sys.executable, '-B', '-c', code], cwd=HERE, capture_output=True, text=True)
    if '@@JSON@@' not in r.stdout:
        raise SystemExit(b + ' failed\n' + r.stderr[-3000:])
    res = json.loads(r.stdout.split('@@JSON@@', 1)[1])
    rep = {}
    for k in ('1min', '3min'):
        full = [tuple(x) for x in res['full'][k]]
        diffs = []
        for c in CUTS:
            cut = set(tuple(x) for x in res[c][k])
            fpre = set(x for x in full if x[0] <= c)
            only_full = sorted(fpre - cut); only_cut = sorted(x for x in cut - fpre if x[0] <= c)
            if only_full or only_cut:
                diffs.append({'cut': c, 'full_only': only_full, 'cut_only': only_cut})
        rep[k] = {'n_full': len(full), 'cuts': len(CUTS), 'cuts_differ': len(diffs), 'diffs': diffs}
    json.dump({'res': res, 'rep': rep}, open(HERE + '/causal/%s.json' % b, 'w'))
    return rep


if __name__ == '__main__':
    for b in sys.argv[1:] or list(B):
        rep = run(b)
        print(b, ' | '.join('%s full %d, cuts differing %d/%d %s' % (k, r['n_full'], r['cuts_differ'], r['cuts'],
              [(x['cut'], len(x['full_only']), len(x['cut_only'])) for x in r['diffs']][:4]) for k, r in rep.items()), flush=True)
