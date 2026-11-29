"""sitting 4 diagnostics (not ledger entries)"""
import sys
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent05')
import h5, h5n, ideas3 as I3
ex, latest = I3.ex, I3.latest

def gaps(w):
    d = h5n.load(w)
    ev = d['ev']; ts = d['ts_utc']
    e30 = ex(d, 'ws30r')
    prev = d['w0']
    for j, (i, kind) in enumerate(ev):
        qs = [q for q in e30 if prev <= q['k'] < i]
        s = ' '.join('%s%.0f@%s' % (q['kind'][0], q['val'], ts[q['k']][5:16]) for q in qs)
        print('%s %s | ws30r ext known in gap: %s' % (kind, ts[i][5:16], s))
        prev = i

if __name__ == '__main__':
    gaps(sys.argv[1] if len(sys.argv) > 1 else '1min')

def wrong(w, fn, extra=None):
    """the wrong predictions of a preds fn: row ts, kind, and the line when the fn returns extrema dicts"""
    d = h5n.load(w)
    rs = fn(d)
    bad = {}
    for r in rs:
        k = r['k']; kind = 'over77' if r['kind'] == 'trough' else 'under23'
        j = d['nxt'][k]
        if k < d['w0'] or j < 0 or d['ev'][j][1] == kind:
            continue
        key = (d['ts_utc'][d['ev'][j][0]][5:16], kind)
        bad.setdefault(key, []).append('%s@%s' % (r['line'], d['ts_utc'][k][5:16]) + (extra(d, r) if extra else ''))
    for key, v in sorted(bad.items()):
        print(w, 'next', key[0], 'named', key[1], len(v), ' '.join(v[:12]))
