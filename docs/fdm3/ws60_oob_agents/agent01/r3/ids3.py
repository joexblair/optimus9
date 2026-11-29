"""round 3: the C52 OR C41c copies (C65 .. C76) - is every author's dump the same (row, kind) set as mine?

Mine: C52 (agent01 r1/new.py NEW['NEW2']) OR C41c (agent04 chat1/c41_causal.f_c, extracted fresh to r3/preds/C41c.json).
Theirs: the dumps the other authors wrote in their own folders (read only, nothing of theirs is run).
python3 -B ids3.py
"""
import contextlib
import io
import json
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
sys.path.insert(0, ROOT + '/agent01/r3')
with contextlib.redirect_stdout(io.StringIO()):
    import score3 as S

DUMPS = {
    'agent02 NEW1a (its armed-only sensitivity row, not C66)': ROOT + '/agent02/chat2/preds/NEW1a.json',
    'C67 agent03 chat3/auth_C65.json': ROOT + '/agent03/chat3/auth_C65.json',
    'C68 agent04 chat2/preds/C61c.json': ROOT + '/agent04/chat2/preds/C61c.json',
    'C76 agent10 xc/U61c.json': ROOT + '/agent10/xc/U61c.json',
    'C74 agent09 chat/r3_full/C65_<table>_full.json': ROOT + '/agent09/chat/r3_full/C65_%s_full.json',
}


def theirs(path, k, d):
    x = json.load(open(path % k))['P'] if '%s' in path else json.load(open(path))[k]
    ts = {int(t): i for i, t in enumerate(d['ts_ms'])}
    ix = {str(s): i for i, s in enumerate(d['ts_utc'])}
    if isinstance(x, dict):
        return {(int(r), kk) for r, kk in zip(x['rows'], x['kinds'])}
    out = set()
    for p in x:
        t, kk = (p[2], p[1]) if len(p) >= 3 and isinstance(p[2], str) else (p[0], p[1])
        out.add((ts[int(t)] if isinstance(t, (int, float)) else ix[t], kk))
    return out


print('| copy | table | mine | theirs | only mine | only theirs |')
print('|---|---|---|---|---|---|')
for name, path in DUMPS.items():
    for k in ('1min', '3min'):
        d = S.dget(k)
        m = set(S.preds('C65', k))
        t = theirs(path, k, d)
        om = sorted(str(d['ts_utc'][r]) + ' ' + kk for r, kk in m - t)
        ot = sorted(str(d['ts_utc'][r]) + ' ' + kk for r, kk in t - m)
        print('| %s | %s | %d | %d | %s | %s |' % (name, k, len(m), len(t), ', '.join(om) or 'none', ', '.join(ot) or 'none'))
