"""round 1: per-event called leads for a set of candidates, and their unions (read only)."""
import sys, json, itertools
import score1 as S
def per_event(ids):
    for k in ('1min', '3min'):
        d, ev, idx, evi, evk = S.get(k)
        print('\n', k, 'event | kind | prev kind | ' + ' | '.join(ids))
        R = {c: S.score(k, S.load_preds(c, k)) for c in ids}
        for j, e in enumerate(ev):
            pk = ev[j-1]['kind'] if j else '-'
            cells = []
            for c in ids:
                r = R[c]
                v = r['per_event_called'].get(j)
                cells.append('-' if v is None else '%d' % v)
            print('%s | %s | %s | %s' % (e['ts_utc'], e['kind'], pk, ' | '.join(cells)))
def union(ids, k):
    P = []
    for c in ids:
        P += S.load_preds(c, k)
    return S.score(k, P)
if __name__ == '__main__':
    ids = sys.argv[1].split(',')
    per_event(ids)
    if len(sys.argv) > 2:
        for combo in sys.argv[2:]:
            cs = combo.split('+')
            for k in ('1min', '3min'):
                r = union(cs, k)
                print('UNION', combo, k, '%d/%d ev %d called %d lead %s called17 %s clean %d dirty %d' % (r['C'], r['P'], r['ev'], r['called_ev'], r['called_lead'], r['called17'], r['clean'], r['dirty']))
