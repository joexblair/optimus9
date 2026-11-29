"""Chat round 3 (agent04): are the round-2 copies of "C52 OR C41c" one rule, row by row? And C56 = C59?
Each author's own dumps of the two members (or of the union) are read (read only), unioned here, and compared with C65 as
rebuilt from agent01's own r2/new2.py (chat3/preds/C65.json). Rows = in-window (row, kind) pairs with a next event.
Run: python3 -B same3.py"""
import datetime as dt
import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'chat1'))
import score as S  # noqa: E402


def J(*p):
    return json.load(open(os.path.join(ROOT, *p)))


def ts_of(x):
    if isinstance(x, (int, float)):
        return dt.datetime.fromtimestamp(x / 1000, dt.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
    return str(x)


def L(lst):
    return [[ts_of(p[0]), p[1], None] for p in lst]


def R8(lst, k):
    """agent08 dumps hold row indices into D.load(k)"""
    d = S.get(k)[0]
    return [[str(d['ts_utc'][int(p[0])]), p[1], None] for p in lst]


def U8(f, k):
    v = J('agent08', 'capt', f)[k]
    return v['preds'] if isinstance(v, dict) else v


def a09(cid, k):
    r = J('agent09', 'chat', 'r2_full', '%s_%s_full.json' % (cid, k))
    return [[p[2], p[1], None] for p in r['P']]


SRC = {   # id -> (where, function k -> list of [ts, kind, None])
    'C65': ('agent04 chat3/preds/C65.json (agent01 r2/new2.py NEW1, rebuilt)', lambda k: J('agent04', 'chat3', 'preds', 'C65.json')[k]),
    'C66': ('agent02 chat2/preds C52.json + C41c.json', lambda k: L(J('agent02', 'chat2', 'preds', 'C52.json')[k] + J('agent02', 'chat2', 'preds', 'C41c.json')[k])),
    'C67': ('agent03 chat2/auth_C52.json + auth_C41c.json', lambda k: L(J('agent03', 'chat2', 'auth_C52.json')[k] + J('agent03', 'chat2', 'auth_C41c.json')[k])),
    'C68': ('agent04 chat2/preds/C61c.json', lambda k: J('agent04', 'chat2', 'preds', 'C61c.json')[k]),
    'C70': ('agent06 r2/preds_a01.json C52 + preds_a04.json C41c', lambda k: L(J('agent06', 'r2', 'preds_a01.json')['C52'][k] + J('agent06', 'r2', 'preds_a04.json')['C41c'][k])),
    'C72': ('agent07 r2/preds A01NEW2.json + C41c.json', lambda k: L(J('agent07', 'r2', 'preds', 'A01NEW2.json')[k] + J('agent07', 'r2', 'preds', 'C41c.json')[k])),
    'C73': ('agent08 capt/A01NEW2.json + capt/C41c.json', lambda k: R8(U8('A01NEW2.json', k) + U8('C41c.json', k), k)),
    'C74': ('agent09 chat/r2_full C52 + C41c (cut = full)', lambda k: a09('C52', k) + a09('C41c', k)),
    'C76': ('agent10 xc/U61c.json', None),
}


def a10(k):
    r = J('agent10', 'xc', 'U61c.json')[k]
    d = S.get(k)[0]
    return [[str(d['ts_utc'][int(i)]), kk, None] for i, kk in zip(r['rows'], r['kinds'])]


def rows(k, P):
    return set((r, kind) for r, kind, ok, j in S.resolve(k, P))


def main():
    print('| id | dump (read only) | 1min rows | 3min rows | only dump / only C65 | identical to C65 |')
    print('|---|---|---|---|---|---|')
    ref = {k: rows(k, SRC['C65'][1](k)) for k in ('1min', '3min')}
    for cid, (where, f) in SRC.items():
        try:
            R = {k: rows(k, (f or a10)(k)) for k in ('1min', '3min')}
        except Exception as e:                 # a dump that is not there is reported, not guessed
            print('| %s | %s | - | - | %s | not read |' % (cid, where, type(e).__name__)); continue
        diff = ' ; '.join('%d / %d' % (len(R[k] - ref[k]), len(ref[k] - R[k])) for k in ('1min', '3min'))
        same = all(R[k] == ref[k] for k in R)
        print('| %s | %s | %d | %d | %s | %s |' % (cid, where, len(R['1min']), len(R['3min']), diff, 'yes' if same else 'no'))
    print()
    print('| pair | dump | 1min rows | 3min rows | identical to my C56 |')
    print('|---|---|---|---|---|')
    mine = J('agent04', 'chat3', 'preds', 'C56.json')
    a8 = J('agent08', 'capt', 'C48c.json')
    for name, G in (('C59', {k: R8(a8[k]['preds'], k) for k in ('1min', '3min')}),):
        R = {k: rows(k, G[k]) for k in G}; M = {k: rows(k, mine[k]) for k in G}
        print('| C56 / %s | agent08 capt/C48c.json (its own C59 dump) | %d | %d | %s |' % (
            name, len(R['1min']), len(R['3min']), 'yes' if R == M else 'no'))


if __name__ == '__main__':
    main()
