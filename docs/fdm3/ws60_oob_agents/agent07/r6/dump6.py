"""round 6: fresh re-dump of every part of the ids I vote for (C78 C79 C47 C81 C82) and of C80 (the slot-1 rival),
from the AUTHORS' own code, one subprocess each, cwd agent07/r6, bytecode writing off, open() guard refusing any write
outside agent07/r6. The part snippets are round 5's (agent07/r5/dump5.py SNIP, which holds round 4's). Writes
agent07/r6/preds/<PART>.json = {'1min': [[ts_utc, kind], ...], '3min': [...]}.
python3 -B dump6.py [PART ...]"""
import json, subprocess, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r5')
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r4')
import dump4 as D4
import dump5 as D5
ROOT = D4.ROOT
HERE = ROOT + '/agent07/r6'
PRE = D4.PRE.replace(D4.HERE, HERE).replace('agent07/r4:', 'agent07/r6:')
assert HERE in PRE and D4.HERE + "'" not in PRE
PARTS = ['C1', 'C16', 'C41c', 'T52', 'T5', 'C65', 'T4', 'C47', 'C48c', 'T1', 'C12', 'T3a',
         'BT52', 'BT5', 'BT4', 'BT1', 'BT3a']


def dump(part):
    code = PRE + D5.SNIP[part] + "\n" + D4.TAIL
    r = subprocess.run([sys.executable, '-B', '-c', code], cwd=HERE, capture_output=True, text=True)
    if '@@JSON@@' not in r.stdout:
        raise SystemExit(part + ' failed\n' + r.stderr[-3000:])
    out = json.loads(r.stdout.split('@@JSON@@', 1)[1])
    json.dump(out, open(HERE + '/preds/%s.json' % part, 'w'))
    return {k: len(v) for k, v in out.items()}


if __name__ == '__main__':
    for c in (sys.argv[1:] or PARTS):
        print(c, dump(c), flush=True)
