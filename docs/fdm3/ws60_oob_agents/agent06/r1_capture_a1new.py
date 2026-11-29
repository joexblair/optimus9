"""Chat round 1: capture agent01's NEW1 / NEW2 (agent01/r1/new.py NEW dict) without running its main. Writes r1/preds_a01new.json."""
import json
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent01/r1')
import new  # noqa: E402
import h2  # noqa: E402
from r1_capture import to_ts  # noqa: E402
out = {}
for cid, key in (('A1-NEW1', 'NEW1'), ('A1-NEW2', 'NEW2'), ('A1-NEW_B', 'NEW_B')):
    out[cid] = {k: to_ts(h2.load(k), new.NEW[key](h2.load(k))) for k in ('1min', '3min')}
json.dump(out, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/r1/preds_a01new.json', 'w'))
