"""round 3: fresh re-dump of every part of the 5 voted ids, from the AUTHORS' own code, one subprocess each, cwd
agent07/r3 (any relative log write lands here), bytecode writing off, no author run / main / ledger function called.
Writes agent07/r3/preds/<PART>.json = {'1min': [[ts_utc, kind], ...], '3min': [...]}.
Parts: C1 (agent01 idea95.py), C16 (agent04 ideas2 i33), C12 (agent03 ideas4 99), C47 (agent10 i58),
       A01NEW2 (agent01 r1/new.py NEW2 = C52), C41c (agent04 chat1/c41_causal.f_c), C48c (agent04 chat1/c48_causal.gen_c = C56).
python3 -B dump3.py [PART ...]"""
import json, subprocess, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = ROOT + '/agent07/r3'
PRE = ("import sys, io, contextlib, json, os, builtins\nsys.dont_write_bytecode = True\n_b = io.StringIO()\nROOT = %r\n" % ROOT +
       "_o = builtins.open\n"
       "def _g(f, mode='r', *a, **k):\n"
       "    if any(c in mode for c in 'wax+') and not os.path.abspath(str(f)).startswith(%r):\n"
       "        raise PermissionError('write outside agent07/r3: %%s' %% f)\n"
       "    return _o(f, mode, *a, **k)\n"
       "builtins.open = _g\n" % HERE)
CAP = ("class Got(Exception):\n    pass\nbox = {}\n"
       "def cap(*a, **k):\n    box['fn'] = k['pred_fn'] if 'pred_fn' in k else a[7]\n    raise Got()\n")
SNIP = {
    'C1': "sys.path.insert(0, ROOT + '/agent01'); sys.path.insert(1, ROOT)\nimport h, h2\n" + CAP +
          "h2.run = cap; h.run = cap\np = ROOT + '/agent01/idea95.py'\nns = {'__name__': '__main__', '__file__': p}\n"
          "with contextlib.redirect_stdout(_b):\n    try:\n        exec(compile(open(p).read(), p, 'exec'), ns)\n    except Got:\n        pass\n"
          "PF = box['fn']\nF = lambda k: (h2.load(k), PF(h2.load(k)))",
    'C16': "sys.path.insert(0, ROOT + '/agent04'); sys.path.insert(1, ROOT)\nimport a04lib as A, ideas2 as M\n"
           "spec = M.i33()\nF = lambda k: (A.load2(k)[0], spec['make'](A.load2(k)[0], k)[0])",
    'C12': "sys.path.insert(0, ROOT + '/agent03'); sys.path.insert(1, ROOT)\nimport h3 as H, ideas4 as M\n"
           "meta, build = M.IDEAS[99]\nF = lambda k: (H.get(k), build(H.get(k))[0])",
    'C47': "sys.path.insert(0, ROOT + '/agent10'); sys.path.insert(1, ROOT)\nimport h10, i58 as M\n"
           "F = lambda k: (h10.load(k), list(zip(*M.gen(h10.load(k)))))",
    'A01NEW2': "sys.path.insert(0, ROOT + '/agent01/r1'); sys.path.insert(0, ROOT + '/agent01'); sys.path.insert(2, ROOT)\n"
               "import h2, new\nF = lambda k: (h2.load(k), new.NEW['NEW2'](h2.load(k)))",
    'C41c': "sys.path.insert(0, ROOT + '/agent09'); sys.path.insert(0, ROOT + '/agent04/chat1'); sys.path.insert(2, ROOT)\n"
            "import c41_causal as CC\nF = lambda k: (CC.h9.load(k), CC.f_c(CC.h9.load(k)))",
    # C65 = agent01 r2/new2.py NEW['NEW1'] (C52 OR agent01's own C41c dump), the author's own union
    'C65': "sys.path.insert(0, ROOT + '/agent01/r2'); sys.path.insert(1, ROOT + '/agent01'); sys.path.insert(2, ROOT + '/agent01/r1')\n"
           "sys.path.insert(3, ROOT)\nwith contextlib.redirect_stdout(_b):\n    import new2 as N2\n"
           "def F(k):\n    d = N2.S.dget(k); d['k'] = k\n    return d, N2.NEW['NEW1'](d)",
    'C48c': "sys.path.insert(0, ROOT + '/agent10'); sys.path.insert(0, ROOT + '/agent04/chat1'); sys.path.insert(2, ROOT)\n"
            "import c48_causal as CC\n"
            "def F(k):\n    d = CC.H.load(k); i, kk = CC.gen_c(d)\n    return d, list(zip([int(x) for x in i], list(kk)))",
}
TAIL = ("out = {}\nfor k in ('1min', '3min'):\n    with contextlib.redirect_stdout(_b):\n        d, P = F(k)\n"
        "    ts = d['ts_utc']\n    rows = []\n    for p in P:\n        r, kd = int(p[0]), p[1]\n"
        "        if not isinstance(kd, str):\n            kd = {1: 'over77', -1: 'under23'}[int(kd)]\n"
        "        assert kd in ('over77', 'under23'), kd\n        rows.append([str(ts[r]), kd])\n    out[k] = rows\n"
        "print('@@JSON@@' + json.dumps(out))\n")


def dump(part):
    code = PRE + SNIP[part] + "\n" + TAIL
    r = subprocess.run([sys.executable, '-B', '-c', code], cwd=HERE, capture_output=True, text=True)
    if '@@JSON@@' not in r.stdout:
        raise SystemExit(part + ' failed\n' + r.stderr[-3000:])
    out = json.loads(r.stdout.split('@@JSON@@', 1)[1])
    json.dump(out, open(HERE + '/preds/%s.json' % part, 'w'))
    return {k: len(v) for k, v in out.items()}


if __name__ == '__main__':
    for c in (sys.argv[1:] or list(SNIP)):
        print(c, dump(c), flush=True)
