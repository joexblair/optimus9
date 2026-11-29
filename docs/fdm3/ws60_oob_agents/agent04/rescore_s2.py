"""Rescore the sitting-1 rules (ledger 1-25) with S2 scoring on the 50-crossed events. Writes rescore_s2.jsonl.
The ledger entries 1-25 keep their own results (scored on the every-cross list); this file is for ranking only."""
import json
import sys
import a04lib as A
import ideas as I

out = []
ns = [int(a) for a in sys.argv[1:]] or range(1, 26)
for n in ns:
    spec = getattr(I, 'i%d' % n)()
    res = A.evaluate2(spec['make'], quiet=True)
    row = {'n': n}
    s = []
    for k in ('1min', '3min'):
        r, b = res[k]
        row[k] = {kk: r[kk] for kk in ('correct', 'predictions', 'precision', 'level_base', 'events_predicted',
                                       'median_lead_min', 'called', 'days_held')}
        row[k]['base'] = [b['correct'], b['predictions']]
        s.append('%d/%d=%.3f lvl %.3f called %d lead %s held %d' % (r['correct'], r['predictions'], r['precision'] or 0,
                 r['level_base'] or 0, r['called']['events'], r['called']['median_lead_min'], r['days_held']))
    out.append(row)
    print(n, ' | '.join(s))
if not sys.argv[1:]:
    open(A.HERE + '/rescore_s2.jsonl', 'w').write(''.join(json.dumps(x) + '\n' for x in out))
