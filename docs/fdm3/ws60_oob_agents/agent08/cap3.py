"""agent08 chat round 3: a FRESH capture of every member of the 5 ids I vote for (and the ids they are compared with),
from the authors' own builders, through cap.py / cap2.py (same open() guard: nothing is written outside agent08/ or
the scratch dir). Writes agent08/capt3/ID.json, so the round-2 captures in capt/ stay as the control rows.
python3 -B cap3.py ID
"""
import contextlib
import io
import json
import sys

sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent08')
import cap  # noqa: E402  (installs the open() guard)
import cap2  # noqa: E402
from cap import ME, T, _open  # noqa: E402

C = dict(cap.C)
C.update(cap2.C)

if __name__ == '__main__':
    cid = sys.argv[1]
    f, *args = C[cid]
    with contextlib.redirect_stdout(io.StringIO()):
        out = f(*args)
    with _open(ME + 'capt3/%s.json' % cid, 'w') as fh:
        json.dump(out, fh, default=lambda o: o.item() if hasattr(o, 'item') else str(o))
    print(cid, ' | '.join('%s n preds %d author %s' % (k, len(out[k]['preds']), out[k].get('author')) for k in T))
