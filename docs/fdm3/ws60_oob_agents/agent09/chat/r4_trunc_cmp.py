"""round 4 (copy of r2_trunc_cmp.py): truncation test. For each candidate, table and cut c: A = the full-table calls at rows <= c, B = the calls
built with every row after c removed. lost = A - B (calls that need a row after c), extra = B - A (calls that a row
after c removes). A causal rule has lost = extra = 0 at every cut. Prints a markdown table; writes r4_trunc.json."""
import json, os, sys
sys.dont_write_bytecode = True
cuts = json.load(open('r4_cuts.json'))
res = {}
print('| id | table | cuts | cuts with a difference | calls lost | calls extra | lead-setting calls lost (of E cuts) | first cut with a difference |')
print('|---|---|---|---|---|---|---|---|')
for key, cs in cuts.items():
    c, k = key.split('|')
    full = json.load(open('r4_full/%s_%s_full.json' % (c, k)))['P']
    allc = sorted(set(cs['E']) | set(cs['G']) | set(cs['S']))
    nd = lost = extra = elost = 0; firstd = None; ex = []
    for s in allc:
        B = set((t, q) for t, q, _ in json.load(open('r4_trunc/%s_%s_%s.json' % (c, k, s.replace(' ', 'T').replace(':', ''))))['P'])
        A = set((t, q) for t, q, ts in full if ts <= s)
        l, e = A - B, B - A
        if s in cs['E']:
            tq = [(t, q) for t, q, ts in full if ts == s]
            elost += any(x in l for x in tq)
        if l or e:
            nd += 1; lost += len(l); extra += len(e); firstd = firstd or s
            if len(ex) < 3: ex.append((s, len(l), len(e)))
    res[key] = {'cuts': len(allc), 'diff': nd, 'lost': lost, 'extra': extra, 'E_lost': elost, 'E': len(cs['E']), 'first': firstd, 'ex': ex}
    print('| %s | %s | %d | %d | %d | %d | %d of %d | %s |' % (c, k, len(allc), nd, lost, extra, elost, len(cs['E']), firstd or '-'))
json.dump(res, open('r4_trunc.json', 'w'), indent=1)
