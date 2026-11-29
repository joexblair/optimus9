"""agent08 chat round 6: fresh capture (cap5.py with output in capt6/) of every part of the ids I re-run this round, from the authors' own builders,
through cap.py / cap2.py (same open() guard: nothing is written outside agent08/ or the scratch dir).
New parts here (agent10's turn rule, agent10/h10.extrema rule='turn', the part agent05 adds in C78 / C79):
  A10i52        agent10 i52.gen: turn-rule (dp 10) trough / peak of ws3r ws5r ws10r, known while ws60r < 23 / > 77
  T4            the same rule on ws3r ws10r ws15r ws30r (h10y.ex_rows(..., rule='turn') & h10x.beyond)  (C79's part)
  TL:<lines>[:dp]  the same rule on any line list, any dp
  BT:<lines>    every turn-rule extremum of those lines, no condition (base rows)
python3 -B cap6.py ID  ->  agent08/capt6/ID.json
"""
import contextlib
import io
import json
import sys

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import cap  # noqa: E402  (installs the open() guard)
import cap2  # noqa: E402
from cap import ME, T, _open, into, pack  # noqa: E402

C = dict(cap.C)
C.update(cap2.C)


def turn(lines=None, dp=10.0, cond=True):
    into('agent10')
    import h10 as H
    import h10x as X
    import h10y as Y
    import i52
    out = {}
    for k in T:
        d = H.load(k)
        if lines is None and dp == 10.0 and cond:
            i, kk = i52.gen(d)
        else:
            i, kk, r, v, l = Y.ex_rows(d, tuple(lines or X.FAST), rule='turn', dp=dp)
            if cond:
                m = X.beyond(d, i, kk)
                i, kk = i[m], kk[m]
        out[k] = {'preds': pack(zip(i.tolist(), kk.tolist())), 'author': None}
    return out


def build(cid):
    if cid == 'A10i52':
        return turn()
    if cid == 'T4':
        return turn(['ws3r', 'ws10r', 'ws15r', 'ws30r'])
    if cid.startswith('TL:'):
        p = cid.split(':')
        return turn(p[1].split(','), float(p[2]) if len(p) > 2 else 10.0)
    if cid.startswith('BT:'):
        return turn(cid[3:].split(','), cond=False)
    f, *args = C[cid]
    return f(*args)


def b_a03(n):
    """agent03's own base rows (bp) for its idea n (ideas4), from its builder."""
    into('agent03')
    import h3 as H
    import ideas4
    meta, build = ideas4.IDEAS[n]
    out = {}
    for k in T:
        d = H.get(k)
        p, bp = build(d)
        out[k] = {'preds': pack(bp), 'author': None}
    return out


C['B_C12'] = (b_a03, 99)


if __name__ == '__main__':
    cid = sys.argv[1]
    with contextlib.redirect_stdout(io.StringIO()):
        out = build(cid)
    fn = cid.replace(':', '_').replace(',', '-')
    with _open(ME + 'capt6/%s.json' % fn, 'w') as fh:
        json.dump(out, fh, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print(cid, ' | '.join('%s n preds %d author %s' % (k, len(out[k]['preds']), out[k].get('author')) for k in T))
