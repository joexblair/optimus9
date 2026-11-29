"""agent08 chat round 1: re-run days held and the base at level for the voted candidates with each AUTHOR'S own run
function (no writes: cap.py's open() guard is active). python3 -B held_chk.py CID"""
import contextlib, io, json, sys
import cap
cid = sys.argv[1]
f, *args = cap.C[cid]
buf = io.StringIO()
res = {}
with contextlib.redirect_stdout(buf):
    if f is cap.a10:
        cap.into('agent10'); import h10 as H; M = __import__(args[0])
        R = H.evaluate(M.gen, getattr(M, 'base', None) or M.trig)
        for k in cap.T:
            res[k] = {'days_held': R[k]['days_held'], 'base': R['base'][k].get('precision_at_level')}
    elif f is cap.a03:
        cap.into('agent03'); import h3 as H; M = __import__(args[0]); meta, build = M.IDEAS[args[1]]
        out = H.run3(build, ok=meta['ok']) if 'ok' in meta else H.run2(build, quiet=True)
        for k in cap.T:
            r, b = out[k]; res[k] = {'days_held': r['days_held'], 'base': b['base_at_level'], 'order_control': r.get('order_control')}
    elif f is cap.a01:
        cap.into('agent01'); import h, h2
        box = {}
        def fake(*a, **kw):
            box['p'], box['b'] = a[7], a[8]; raise cap.Cap()
        h.run = fake; h2.run = fake
        try:
            exec(compile(cap._open(args[0]).read(), args[0], 'exec'), {'__name__': '__main__'})
        except cap.Cap:
            pass
        R = h2.score(box['p'], box['b'], quiet=True)
        for k in cap.T:
            s, b, bl = R[k]; res[k] = {'days_held': s['days_held'], 'base': bl['rate'] if bl else None}
print(cid, json.dumps(res, default=str))
