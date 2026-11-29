"""Chat round 1: per event, the S1 lead ceiling and each named candidate's stable lead (minutes). Run: python3 r1_events.py C1 C11 ..."""
import sys
import r1_score as S
P = S.load_all()
ids = sys.argv[1:]
for k in ('1min', '3min'):
    t = S.table(k)
    sc = {c: S.score(k, P[c][k]) for c in ids}
    print('| %s | # | event ts_utc | kind | prev kind | ceil | %s |' % (k, ' | '.join(ids)))
    print('|---|---|---|---|---|---|%s' % ('---|' * len(ids)))
    for j, e in enumerate(t['ev']):
        pk = t['ek'][j - 1] if j else '-'
        cells = []
        for c in ids:
            s = sc[c]
            v = s['_stab'].get(j)
            w = s['_lead1'].get(j)
            cells.append('-' if w is None else ('%d' % v if v is not None and v == w else '%s (1st %d)' % ('x' if v is None else int(v), w)))
        print('| | %d | %s | %s | %s | %d | %s |' % (j, e['ts_utc'], e['kind'], pk, t['ceil'][j], ' | '.join(cells)))
