"""round 6: (1) control row: every fresh r6 part = its r5 dump, (row, kind) set, both tables; (2) score C78 C80 C79
C47 C81 C82 from the r6 parts with the round-5 scorer (agent07/r5/score5.py, which uses agent07/r1/score1.py: a call
lasts until the next 50-crossed ws60r-to-oob). Read only; writes agent07/r6/score6.json, prints markdown."""
import json, os, sys
sys.dont_write_bytecode = True
A7 = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent07'
sys.path.insert(0, A7 + '/r5')
import score5 as S5
S5.R5 = A7 + '/r6/preds'          # read the fresh round-6 parts
P6 = sorted(f[:-5] for f in os.listdir(A7 + '/r6/preds') if f.endswith('.json'))
print('| part | 1min rows r6 / r5 / differ | 3min rows r6 / r5 / differ |')
print('|---|---|---|')
for p in P6:
    a = json.load(open(A7 + '/r6/preds/%s.json' % p)); b = json.load(open(A7 + '/r5/preds/%s.json' % p))
    cells = []
    for k in ('1min', '3min'):
        x = set(map(tuple, a[k])); y = set(map(tuple, b[k]))
        cells.append('%d / %d / %d' % (len(x), len(y), len(x ^ y)))
    print('| %s | %s | %s |' % (p, cells[0], cells[1]))
print()
out = {}
print('| id | table | C/P | events | median lead | lead17 | run17 | gaps with a wrong | base at level | days held | per day C/P (09-28 .. 10-04) |')
print('|---|---|---|---|---|---|---|---|---|---|---|')
for cid in ['C78', 'C80', 'C79', 'C47', 'C81', 'C82']:
    out[cid] = {}
    for k in ('1min', '3min'):
        x = S5.run(cid, k); out[cid][k] = x
        pdd = ' '.join('%d/%d' % tuple(x['per_day'][dd]) for dd in S5.S.DAYS)
        print('| %s | %s | %d/%d | %d / 17 | %s | %.1f | %.1f | %d | %.3f | %d / 7 | %s |' % (
            cid, k, x['C'], x['P'], x['ev'], x['lead'], x['lead17'], x['run17'], x['wgaps'], x['base'], x['held'], pdd))
json.dump(out, open(A7 + '/r6/score6.json', 'w'), default=float, indent=0)
# per event, C78 vs C80
print()
print('| table | events C80 longer / equal / shorter than C78 | the events where they differ (C78 -> C80, min) |')
print('|---|---|---|')
d1 = None
for k in ('1min', '3min'):
    a = out['C78'][k]['per_event']; b = out['C80'][k]['per_event']
    d, ev, idx, evi, evk = S5.S.get(k)
    diff = ['%s %s -> %s' % (d['ts_utc'][evi[j]], a[j], b[j]) for j in range(len(a)) if a[j] != b[j]]
    print('| %s | %d / %d / %d | %s |' % (k, sum(x < y for x, y in zip(a, b)), sum(x == y for x, y in zip(a, b)),
                                         sum(x > y for x, y in zip(a, b)), '; '.join(diff) or '-'))
