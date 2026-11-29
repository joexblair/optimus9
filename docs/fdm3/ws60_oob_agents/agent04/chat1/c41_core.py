"""Chat round 1 (agent04): C41 without its two seam-step blocks (agent09 idea89.mk(idea80.mk(35)) only), to see whether
the 792-min call of 2026-09-29 08:00:00 rests on the in-sample seam reads. Writes preds/C41core.json. Run from anywhere."""
import io, json, os, sys
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'agent09')); sys.dont_write_bytecode = True
_o = sys.stdout; sys.stdout = io.StringIO()
import h9, idea68, idea80, idea89
sys.stdout = _o
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from capture import norm
f = idea89.mk(idea80.mk(35))
got = {}
for k in ('1min', '3min'):
    d = h9.load(k); got[k] = norm(d, f(d)); got['b' + k] = norm(d, idea68.b(d))
    P = f(d)
    print(k, 'first rows in the 2026-09-28 16:26 .. 2026-09-29 08:00 gap:', [(d['ts_utc'][t], kd) for t, kd in sorted(P) if '2026-09-28 16:27' <= d['ts_utc'][t] < '2026-09-29 08:00'][:12])
json.dump(got, open(os.path.join(ROOT, 'agent04', 'chat1', 'preds', 'C41core.json'), 'w'))
