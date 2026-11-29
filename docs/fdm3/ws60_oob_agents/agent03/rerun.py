"""agent03: re-run ledger ideas on the HIS 1129 rules (events '50-crossed', base at ws60r's own level per kind).
python3 rerun.py [N ...]   -> writes agent03/rerun_50crossed.jsonl (one line per idea, replaced on each run).
These are re-runs of existing ledger ideas, not new ideas, so they do not go in ledger.jsonl.
The result field is the idea's ORIGINAL yes_if, tested literally on the new rules."""
import sys, json
sys.path.insert(0, '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03')
import h3 as H
import ideas as I

OUT = '/home/joe/thecodes/docs/fdm3/ws60_oob_agents/agent03/rerun_50crossed.jsonl'

ns = [int(a) for a in sys.argv[1:]] or sorted(I.IDEAS)
rows = {}
try:
    for l in open(OUT):
        e = json.loads(l); rows[e['rerun_of']] = e
except FileNotFoundError:
    pass
for n in ns:
    meta, build = I.IDEAS[n]
    out = H.run2(build, quiet=True)
    yes = meta['yes_fn'](out)
    e = {'rerun_of': n, 'events_rule': '50-crossed', 'idea': meta['idea'], 'lines': meta['lines'],
         'extremum_rule': meta['extremum_rule'], 'condition': meta['condition'], 'yes_if': meta['yes_if']}
    e['base'] = {}
    for k in out:
        r, b = out[k]
        e['base'][k] = dict(H.slim(b), base_at_level=b['base_at_level'], base_at_level_per_day=b['base_at_level_per_day'],
                            at_level=b['at_level'], at_level_by_kind=b['at_level_by_kind'],
                            D_base_at_level_mixed_kinds=b['D_base_at_level_mixed_kinds'], rule=meta.get('base_text', ''))
        e[k] = dict(H.slim(r), days_held=r['days_held'])
    e['result_on_original_yes_if'] = 'yes' if yes else 'no'
    e['script'] = 'agent03/rerun.py %d (idea code in agent03/ideas.py %d)' % (n, n)
    rows[n] = e
    s = []
    for k in ('1min', '3min'):
        r, b = out[k]
        s.append('%s %d/%d=%s bL %s ev %d/%d lead %s held %d' % (k[0], r['correct'], r['predictions'], r['precision'],
                 b['base_at_level'], r['events_predicted'], r['events'], r['median_lead_min'], r['days_held']))
    print(n, ' | '.join(s), '|', e['result_on_original_yes_if'])
with open(OUT, 'w') as f:
    for n in sorted(rows):
        f.write(json.dumps(rows[n]) + '\n')
