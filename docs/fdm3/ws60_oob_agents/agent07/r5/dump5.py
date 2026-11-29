"""round 5: fresh re-dump of every part of the ids I vote for (and their rivals), from the AUTHORS' own code, one
subprocess each, cwd agent07/r5, bytecode writing off, open() guard refusing any write outside agent07/r5. The part
snippets are round 4's (agent07/r4/dump4.py SNIP); round 5 adds the turn-rule fence part on two more line sets:
  T1   agent10 h10y.ex_rows(d, ('ws3r',), rule='turn', dp) filtered by h10x.beyond          (C81 / C89's added part)
  T3a  agent10 h10y.ex_rows(d, ('ws3r','ws15r','ws30r'), rule='turn', dp) filtered by beyond (C82's added part)
and a dp-keyed form of every turn part, T<lines>@<dp> (dp in 5, 7.5, 10, 12.5, 15, 20) for the dp test.
Writes agent07/r5/preds/<PART>.json = {'1min': [[ts_utc, kind], ...], '3min': [...]}.
python3 -B dump5.py [PART ...]"""
import json, subprocess, sys
sys.dont_write_bytecode = True
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07/r4')
import dump4 as D4
ROOT = D4.ROOT
HERE = ROOT + '/agent07/r5'
PRE = D4.PRE.replace(D4.HERE, HERE).replace('agent07/r4:', 'agent07/r5:')
assert HERE in PRE and D4.HERE + "'" not in PRE
LS = {'T1': ('ws3r',), 'T3a': ('ws3r', 'ws15r', 'ws30r'), 'T52': ('ws3r', 'ws5r', 'ws10r'),
      'T4': ('ws3r', 'ws10r', 'ws15r', 'ws30r'), 'T5': ('ws3r', 'ws5r', 'ws10r', 'ws15r', 'ws30r'),
      'T3b': ('ws3r', 'ws30r')}
TURN = ("sys.path.insert(0, ROOT + '/agent10'); sys.path.insert(1, ROOT)\nimport h10, h10x as X, h10y as Y\n"
        "def F(k):\n    d = h10.load(k); i, kk, r, v, l = Y.ex_rows(d, %r, rule='turn', dp=%r)\n"
        "    m = X.beyond(d, i, kk)\n    return d, list(zip(i[m].tolist(), kk[m].tolist()))")
SNIP = dict(D4.SNIP)
SNIP['T1'] = TURN % (LS['T1'], 10.0)
SNIP['T3a'] = TURN % (LS['T3a'], 10.0)
BTURN = ("sys.path.insert(0, ROOT + '/agent10'); sys.path.insert(1, ROOT)\nimport h10, h10y as Y\n"
         "def F(k):\n    d = h10.load(k); i, kk, r, v, l = Y.ex_rows(d, %r, rule='turn', dp=10.0)\n"
         "    return d, list(zip(i.tolist(), kk.tolist()))")
SNIP['T3b'] = TURN % (LS['T3b'], 10.0)              # the 6th slot's part (C13's lines)
for t in LS:                        # base rows: every turn-rule extremum of the part's lines, no condition
    SNIP['B' + t] = BTURN % (LS.get(t, ('ws3r', 'ws30r')),)
DPS = (5.0, 7.5, 10.0, 12.5, 15.0, 20.0)
for t in LS:
    for dp in DPS:
        SNIP['%s@%g' % (t, dp)] = TURN % (LS[t], dp)


def dump(part):
    code = PRE + SNIP[part] + "\n" + D4.TAIL
    r = subprocess.run([sys.executable, '-B', '-c', code], cwd=HERE, capture_output=True, text=True)
    if '@@JSON@@' not in r.stdout:
        raise SystemExit(part + ' failed\n' + r.stderr[-3000:])
    out = json.loads(r.stdout.split('@@JSON@@', 1)[1])
    json.dump(out, open(HERE + '/preds/%s.json' % part, 'w'))
    return {k: len(v) for k, v in out.items()}


if __name__ == '__main__':
    names = sys.argv[1:] or [p for p in SNIP if '@' not in p]
    if names == ['DP']:
        names = [p for p in SNIP if '@' in p]
    for c in names:
        print(c, dump(c), flush=True)
