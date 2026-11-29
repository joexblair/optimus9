"""round 2: dump the round-1 new candidates (C51-C64) from their AUTHORS' own code, one subprocess each, to
agent07/r2/preds/<CID>.json = {'1min': [[ts_utc, kind], ...], '3min': [...]}.
Read only: cwd is agent07/r2 (so any relative log write lands here), bytecode writing is off, and no author run / main /
ledger function is called. agent08's c48_causal.py writes a file at import, so its gen_c is taken from its source with
ast and run in a namespace of agent10's modules (the same imports that script makes).
Unions of round-1 candidates use the r1 dumps (agent07/r1/preds, each from its author's code) plus the parts dumped here.
python3 dump2.py CID ..."""
import json, os, subprocess, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = ROOT + '/agent07/r2'
PRE = ("import sys, io, contextlib, json, os\nsys.dont_write_bytecode = True\n"
       "_b = io.StringIO()\n")
SNIP = {
    # agent01 r1/new.py NEW1 / NEW2
    'A01NEW1': ('agent01', "sys.path.insert(0, ROOT + '/agent01/r1'); sys.path.insert(0, ROOT + '/agent01')\n"
                "import h2, new\nF = lambda k: (h2.load(k), new.NEW['NEW1'](h2.load(k)))"),
    'A01NEW2': ('agent01', "sys.path.insert(0, ROOT + '/agent01/r1'); sys.path.insert(0, ROOT + '/agent01')\n"
                "import h2, new\nF = lambda k: (h2.load(k), new.NEW['NEW2'](h2.load(k)))"),
    # agent10 xc_variants V3 / V4
    'A10V3': ('agent10', "sys.path.insert(0, ROOT + '/agent10')\nimport xc_variants as XV\n"
              "F = lambda k: (XV.h2.load(k), XV.V['V3'](XV.h2.load(k)))"),
    'A10V4': ('agent10', "sys.path.insert(0, ROOT + '/agent10')\nimport xc_variants as XV\n"
              "F = lambda k: (XV.h2.load(k), XV.V['V4'](XV.h2.load(k)))"),
    # agent03 NEW1 = C11 (ideas2 48) through chat1_seam.filt with intent()
    'A03NEW1': ('agent03', "sys.path.insert(0, ROOT); sys.path.insert(0, ROOT + '/agent03')\n"
                "import h3 as H, ideas2, chat1_seam as Q\nmeta, build = ideas2.IDEAS[48]\n"
                "def F(k):\n    d = H.get(k); pr = [(int(x[0]), x[1]) for x in build(d)[0]]\n"
                "    return d, Q.filt(d, pr, Q.intent(d))"),
    # agent04 C41c (c41_causal.f_c on agent09's code)
    'C41c': ('agent09', "sys.path.insert(0, ROOT + '/agent04/chat1')\nimport c41_causal as CC\n"
             "F = lambda k: (CC.h9.load(k), CC.f_c(CC.h9.load(k)))"),
    # agent04 C48c (c48_causal.gen_c on agent10's code)
    'C48c_a04': ('agent10', "sys.path.insert(0, ROOT + '/agent04/chat1')\nimport c48_causal as CC\n"
                 "def F(k):\n    d = CC.H.load(k); i, kk = CC.gen_c(d)\n    return d, list(zip([int(x) for x in i], list(kk)))"),
    # agent08 C48c: gen_c from agent08/c48_causal.py's source, in a namespace of agent10's modules
    'C48c_a08': ('agent10', "sys.path.insert(0, ROOT); sys.path.insert(0, ROOT + '/agent10')\n"
                 "import ast, numpy as np, h10 as H, h10x as X, h10y as Y, i95, data as D\n"
                 "src = open(ROOT + '/agent08/c48_causal.py').read(); tree = ast.parse(src)\n"
                 "fd = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'gen_c'][0]\n"
                 "ns = dict(np=np, H=H, X=X, Y=Y, i95=i95, D=D)\n"
                 "exec(compile(ast.Module(body=[fd], type_ignores=[]), 'agent08/c48_causal.py:gen_c', 'exec'), ns)\n"
                 "def F(k):\n    d = H.load(k); i, kk = ns['gen_c'](d)\n    return d, list(zip([int(x) for x in i], list(kk)))"),
}
TAIL = ("out = {}\nfor k in ('1min', '3min'):\n    with contextlib.redirect_stdout(_b):\n        d, P = F(k)\n"
        "    ts = d['ts_utc']\n    rows = []\n    for p in P:\n        r, kd = int(p[0]), p[1]\n"
        "        if not isinstance(kd, str):\n            kd = {1: 'over77', -1: 'under23'}[int(kd)]\n"
        "        assert kd in ('over77', 'under23'), kd\n        rows.append([str(ts[r]), kd])\n    out[k] = rows\n"
        "print('@@JSON@@' + json.dumps(out))\n")


def dump(cid):
    ag, body = SNIP[cid]
    code = PRE + "ROOT = %r\n" % ROOT + body + "\n" + TAIL
    r = subprocess.run([sys.executable, '-B', '-c', code], cwd=HERE, capture_output=True, text=True)
    if '@@JSON@@' not in r.stdout:
        raise SystemExit(cid + ' failed\n' + r.stderr[-3000:])
    out = json.loads(r.stdout.split('@@JSON@@', 1)[1])
    json.dump(out, open(HERE + '/preds/%s.json' % cid, 'w'))
    return {k: len(v) for k, v in out.items()}


if __name__ == '__main__':
    for c in (sys.argv[1:] or list(SNIP)):
        print(c, dump(c))
