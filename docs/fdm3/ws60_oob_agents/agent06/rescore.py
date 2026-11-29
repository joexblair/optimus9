"""re-run ledger ideas 1-25 (ideas.py) on the HIS 1129 rules (50-crossed events, base at level). Not ledger entries."""
import sys, io, json
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06')
import h6b, ideas
ns = [int(a) for a in sys.argv[1:]] or range(1, 26)
out = {}
for n in ns:
    meta, f, yes = ideas.I[n]()
    row = {}
    for k in ('1min', '3min'):
        d = h6b.load(k); p, b = f(d)
        r, bb = h6b.score(d, p, b); row[k] = r
        print('%2d %s' % (n, h6b.line_s(k, r, bb)))
    row['std_yes'] = h6b.std_yes(row['1min'], row['3min'])
    out[n] = row
json.dump(out, open('/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent06/rescore_1_25.json', 'w'))
