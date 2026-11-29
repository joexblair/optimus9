"""round 1: NEW1 = every prediction of C32 (agent07 idea 95) OR of C41 (agent09 idea 100). Lines ws3r ws10r ws15r
ws30r; no ws60r read. Built from the two authors' dumped predictions (preds/C32.json, preds/C41.json, each made by the
author's own code). Base = every extremum of the predicting lines under both authors' extremum rules (agent07 rise
rule on ws3r / ws10r / ws15r; agent09 stretch rule on ws3r / ws10r), at ws60r's level (helper.level_base).
Read only. Run: python3 new1.py"""
import sys, os, io, json, contextlib
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07')
os.environ['AG7_PROBE'] = '1'
with contextlib.redirect_stdout(io.StringIO()):
    import helper as H, cond3 as C3, cond4 as C4
import score1 as S
A9 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent09'


def a09_base(k):
    import subprocess
    code = ("import sys,io,contextlib,json;sys.dont_write_bytecode=True;sys.path.insert(0,%r);"
            "sys.path.insert(1,'/home/joe/thecodes/docs/fdm3/ws60_oob_agents');\n"
            "with contextlib.redirect_stdout(io.StringIO()):\n import common;common.go=lambda *a,**k:None;import h9,idea68\n"
            "d=h9.load(%r);print(json.dumps([[str(d['ts_utc'][int(t)]),kd] for t,kd in idea68.b(d)]))") % (A9, k)
    out = subprocess.run([sys.executable, '-c', code], cwd=A9, capture_output=True, text=True).stdout
    d, ev, idx, evi, evk = S.get(k)
    return [(idx[t], kd) for t, kd in json.loads(out.strip().splitlines()[-1])]


def preds(k):
    return S.load_preds('C32', k) + S.load_preds('C41', k)


if __name__ == '__main__':
    for k in ('1min', '3min'):
        P = preds(k)
        B = C3.every_ex(C4.L3)(k) + a09_base(k)
        r = H.score(k, P); b = H.score(k, B)
        rate, at, pdr = H.level_base(k, r, b)
        held = H.held_level(r, pdr, strict=False)
        u = S.score(k, P)
        print(k, 'C/P %d/%d ev %d called %d lead_first %s called %s called17 %s clean %d | base all %d/%d, at level %.1f%% | held %d/7'
              % (u['C'], u['P'], u['ev'], u['called_ev'], u['lead_first'], u['called_lead'], u['called17'], u['clean'],
                 b['correct'], b['predictions'], rate, held))
        print('   per day', ' '.join('%s %d/%d' % (dd, *r['per_day'][dd]) for dd in H.DAYS),
              '| base at level per day', ' '.join('%s %s' % (dd, None if pdr[dd] is None else round(pdr[dd], 1)) for dd in H.DAYS))
        print('   at level', at)
